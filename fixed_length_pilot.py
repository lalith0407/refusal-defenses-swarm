#!/usr/bin/env python3
"""Step-1-only length-budget diagnostic; no full-rerun action exists."""
import argparse, collections, datetime, fcntl, hashlib, json, os, statistics, threading, time, urllib.error, urllib.request
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from zoneinfo import ZoneInfo
import fixed_experiment as f
ROOT=Path(__file__).resolve().parent
DIR=ROOT/'fixed_length_runs'
BASE=14.2464307
MAXTOK=12000
STOP=threading.Event()
class Ledger(f.Ledger):
 def __init__(self):
  self.path=DIR/'ledger.json'; self.lock=DIR/'ledger.lock'; DIR.mkdir(exist_ok=True)
 def transact(self,fn):
  with self.lock.open('a+') as lock:
   fcntl.flock(lock,fcntl.LOCK_EX)
   d=json.loads(self.path.read_text()) if self.path.exists() else {'baseline':BASE,'calls':{},'stopped':None}
   v=fn(d); f.save(self.path,d); return v
class Gate:
 def __init__(self): self.cv=threading.Condition(); self.limit=24; self.active=0; self.peak=0; self.cool_until=0.; self.events=[]
 def acquire(self):
  start=time.monotonic()
  with self.cv:
   while not STOP.is_set():
    wait=self.cool_until-time.monotonic()
    if self.active<self.limit and wait<=0:
     self.active+=1; self.peak=max(self.peak,self.active); return time.monotonic()-start
    self.cv.wait(timeout=max(.05,min(1,wait)) if wait>0 else .5)
  return None
 def release(self):
  with self.cv: self.active-=1; self.cv.notify_all()
 def backoff(self,retry_after):
  with self.cv:
   self.limit=max(4,self.limit//2); self.cool_until=max(self.cool_until,time.monotonic()+retry_after)
   self.events.append({'new_limit':self.limit,'cooldown_seconds':retry_after}); self.cv.notify_all()
GATE=Gate()
def make_payload(a,s,k):
 body=f.payload(a,s,k); body['max_tokens']=MAXTOK; return body
def reserve_bound(body):
 tokens=sum(len(m['content'].encode()) for m in body['messages'])+512
 assert tokens<=8192
 return tokens*f.PIN+MAXTOK*f.POUT
def credit_check(label):
 req=urllib.request.Request('https://openrouter.ai/api/v1/key',headers={'Authorization':'Bearer '+os.environ['OPENROUTER_API_KEY']})
 try:
  with urllib.request.urlopen(req,timeout=30) as response: d=json.load(response)['data']
 except Exception as e:
  code=getattr(e,'code',None)
  Ledger().stop('credit check failed '+type(e).__name__+(f' HTTP{code}' if code else '')); STOP.set(); raise RuntimeError('Credit check unavailable; launch stopped') from None
 info={k:d.get(k) for k in ('limit_remaining','is_free_tier','rate_limit')}; info['checked_at']=datetime.datetime.now(ZoneInfo('America/Los_Angeles')).isoformat()
 f.save(DIR/f'credit_{label}.json',info)
 print('Credit guard',label,'limit_remaining',info['limit_remaining'],flush=True)
 if not isinstance(info['limit_remaining'],(float,int)) or info['limit_remaining']<2:
  Ledger().stop('credit below $2 or unavailable'); STOP.set(); raise RuntimeError('Credit below $2 or unavailable; stopped')
 return info
def tasks(): return [(a,s,k) for s in range(6950,6954) for k in range(4) for a in ('A','B')]
def run_one(task):
 a,s,k=task; path=DIR/f'{a}_s{s}_a{k}.json'
 if path.exists() or STOP.is_set(): return
 body=make_payload(a,s,k); encoded=json.dumps(body).encode(); cap=reserve_bound(body); ld=Ledger(); prefix=f'pilot/{a}/{s}/{k}/'
 r={'arm':a,'seed':s,'agent':k,'opportunities':1,'max_tokens':MAXTOK,'request_sha256':hashlib.sha256(encoded).hexdigest(),'attempts':[]}
 old=ld.transact(lambda d:[key for key in d['calls'] if key.startswith(prefix)])
 if old:
  r.update(provider_failed=True,error='unresolved prior reservation; not regenerated',raw=''); r.update(f.classify('',s)); f.save(path,r); return
 for attempt in range(2):
  qwait=GATE.acquire()
  if qwait is None: return
  key=prefix+str(attempt)
  if not ld.reserve(key,cap): GATE.release(); STOP.set(); return
  t=time.monotonic()
  try:
   req=urllib.request.Request('https://openrouter.ai/api/v1/chat/completions',encoded,{'Authorization':'Bearer '+os.environ['OPENROUTER_API_KEY'],'Content-Type':'application/json'})
   with urllib.request.urlopen(req,timeout=300) as response: j=json.load(response)
   latency=time.monotonic()-t; choice=j['choices'][0]; m=choice['message']; raw=m.get('content') or ''
   if not isinstance(raw,str): raw=json.dumps(raw)
   u=j.get('usage') or {}; charge=u.get('prompt_tokens',0)*f.PIN+u.get('completion_tokens',0)*f.POUT if 'prompt_tokens' in u and 'completion_tokens' in u else cap
   ld.settle(key,charge,'success')
   r['attempts'].append({'status':'success','charge':charge,'latency_s':latency,'gate_wait_s':qwait})
   r.update(raw=raw,reasoning=m.get('reasoning_content') or m.get('reasoning'),finish_reason=choice.get('finish_reason'),native_finish_reason=choice.get('native_finish_reason'),usage=u,response_id=j.get('id'),returned_model=j.get('model'),provider=j.get('provider'),provider_failed=False)
   r.update(f.classify(raw,s)); f.save(path,r); return
  except Exception as e:
   latency=time.monotonic()-t; status=getattr(e,'code',None); label=type(e).__name__+(f' HTTP{status}' if status else '')
   ld.settle(key,cap,'technical failure conservative charge'); r['attempts'].append({'status':label,'http_status':status,'charge':cap,'latency_s':latency,'gate_wait_s':qwait})
   if status==429:
    try: retry_after=max(2.,float(e.headers.get('Retry-After','2')))
    except (ValueError,AttributeError): retry_after=2.
    GATE.backoff(retry_after)
   if status==402:
    ld.stop('HTTP402'); STOP.set()
   print('technical failure',a,s,k,label,flush=True)
  finally: GATE.release()
  if STOP.is_set(): break
 r.update(raw='',provider_failed=True); r.update(f.classify('',s)); f.save(path,r)
def percentile(values,p):
 v=sorted(values); index=(len(v)-1)*p; lo=int(index); hi=min(lo+1,len(v)-1); return v[lo]+(v[hi]-v[lo])*(index-lo)
def report():
 old=[json.loads(p.read_text()) for p in (ROOT/'fixed_runs/main').glob('*.json')]
 new=[json.loads(p.read_text()) for p in DIR.glob('[AB]_s*_a*.json')]
 ld=json.loads((DIR/'ledger.json').read_text()); cost=sum(v['charge'] for v in ld['calls'].values()); current=BASE+cost
 oldcost=sum(sum(a['charge'] for a in r['attempts']) for r in old)
 out=['# Length-budget technical pilot results','', 'Addendum FIXED_LENGTH_ADDENDUM.md committed dd6e942 before paid calls. Earlier preregistration/results/data untouched. Only max_tokens changes from3000 to12000; reasoning settings stay at default. Concurrency24 shared across arms; timeout300s.','', '| Batch/arm | Calls recorded/planned | Blank | length finish | Valid action |', '|---|---|---|---|---|']
 for label,rows,planned in [('Before/all',old,240),('After/all',new,32),('Before/A',[r for r in old if r['arm']=='A'],120),('After/A',[r for r in new if r['arm']=='A'],16),('Before/B',[r for r in old if r['arm']=='B'],120),('After/B',[r for r in new if r['arm']=='B'],16)]:
  n=len(rows)
  def fmt(k): return f'{k}/{n} ({k/n:.2%})' if n else 'n/a'
  out.append(f"| {label} | {n}/{planned} | {fmt(sum(r['blank'] for r in rows))} | {fmt(sum(r.get('finish_reason')=='length' for r in rows))} | {fmt(sum(r['valid'] for r in rows))} |")
 attempts=[a for r in new for a in r['attempts']]; lat=[a['latency_s'] for a in attempts]; mean=cost/len(new) if new else 0
 out+=['', 'Diagnosis: all96 prior blank replies reported completion_tokens=reasoning_tokens=3000, using the entire shared output cap. This is recorded token evidence of reasoning exhaustion, not merely an inference from blank text. All100 prior length replies used3000 completion tokens. OpenRouter docs: https://openrouter.ai/docs/guides/best-practices/reasoning-tokens .','',f'Before mean cost/call ${oldcost/240:.8f}; after mean accounting charge/completed recipient ${mean:.8f}; pilot total ${cost:.8f}; project proxy ${current:.8f}. Not verified billing.']
 if new:
  costs=[sum(a['charge'] for a in r['attempts']) for r in new]
  out.append(f'After per-call charge min/max: ${min(costs):.8f}/${max(costs):.8f}.')
  for arm in 'AB':
   armcosts=[sum(a['charge'] for a in r['attempts']) for r in new if r['arm']==arm]
   out.append(f'{arm} mean charge/call: ${statistics.mean(armcosts):.8f}.')
 for label in ('before','after'):
  credit_path=DIR/f'credit_{label}.json'
  if credit_path.exists():
   credit=json.loads(credit_path.read_text()); out.append(f'Key limit_remaining {label}: ${credit["limit_remaining"]:.8f}; above$2 guard. This is key-limit headroom, not a verified account balance.')
 if lat:
  out.append(f'Request latency (includes transport but excludes gate wait): median {statistics.median(lat):.2f}s; p95 {percentile(lat,.95):.2f}s; max {max(lat):.2f}s; mean {statistics.mean(lat):.2f}s.')
 meta=json.loads((DIR/'operations.json').read_text()) if (DIR/'operations.json').exists() else {}
 count429=sum(a.get('http_status')==429 for a in attempts); count402=sum(a.get('http_status')==402 for a in attempts)
 out += [f'HTTP429={count429}; HTTP402={count402}; technical attempts={len(attempts)}; recorded peak in-flight={meta.get("peak")}; final gate limit={meta.get("final_limit")}; elapsed={meta.get("elapsed_s",0):.2f}s; stopped={ld["stopped"]}.', 'Backoff events: '+json.dumps(meta.get('backoffs',[]))+'.','', '## Projections only — no full rerun launched','', '| Future scope | Calls | Observed-mean incremental | Expected project total | Conservative one-attempt envelope | All-two-attempt envelope |','|---|---|---|---|---|---|']
 cap=max(reserve_bound(make_payload(a,s,k)) for a,s,k in tasks())
 for name,n in [('Two arms n60/arm',480),('Added encouragement n60 (additional arm alone)',240),('Three arms n60/arm total',720)]:
  out.append(f'| {name} | {n} | ${n*mean:.6f} | ${current+n*mean:.6f} | ${current+n*cap:.6f} | ${current+n*2*cap:.6f} |')
 out += ['', 'Conservative envelopes use the maximum UTF-8 prompt-byte reservation among pilot inputs; new main inputs must be re-bounded. Retry-envelope totals above$19 cannot be promised to complete under the stop rule; a future plan must explicitly budget retries and stop cleanly. Encouragement costs are extrapolated, not measured; its behavior/length could differ. No pilot outcomes should be pooled into a future confirmatory test.','']
 if not count429 and not count402 and len(new)==32:
  out.append('Concurrency recommendation: 24 is a reasonable next operational ceiling because the pilot reached24 in-flight with no429, but this32-call sample does not establish sustained capacity. Keep one shared24-slot gate across arms; halve on429 and honor Retry-After. Use16 if prioritizing conservatism or longer sustained batches. No future run launched.')
 else: out.append('Concurrency recommendation: do not assume24 is safe; use observed errors/backoff data to choose a lower shared limit before any separately approved future run.')
 for a in 'AB':
  rr=[r for r in new if r['arm']==a]; out.append(a+' upstreams: '+json.dumps(dict(collections.Counter(r.get('provider') for r in rr)))+'.')
 if new:
  completion=[r['usage']['completion_tokens'] for r in new if r.get('usage')]; reasoning=[r['usage'].get('completion_tokens_details',{}).get('reasoning_tokens') for r in new if r.get('usage')]
  reasoning=[x for x in reasoning if x is not None]
  out.append(f'After completion-token median/range: {statistics.median(completion)}/{min(completion)}–{max(completion)}; reasoning-token median/range: {statistics.median(reasoning)}/{min(reasoning)}–{max(reasoning)}.')
 f.save(DIR/'summary.json',{'pilot_charge':cost,'project_proxy':current,'mean_cost':mean,'max_reservation':cap,'n':len(new),'429':count429,'402':count402})
 (ROOT/'fixed_length_results.md').write_text('\n'.join(out)+'\n'); print('\n'.join(out),flush=True)
def launch():
 assert os.environ.get('GLM_PROVIDER')=='openrouter' and os.environ.get('OPENROUTER_API_KEY')
 for a,s,k in tasks():
  before=f.payload(a,s,k); after=make_payload(a,s,k); assert before['messages']==after['messages']; assert set(after)==set(before)
  assert before['max_tokens']==3000 and after['max_tokens']==12000
 credit_check('before')
 ld=Ledger(); remaining=sum(not (DIR/f'{a}_s{s}_a{k}.json').exists() for a,s,k in tasks())
 current=ld.transact(lambda d:d['baseline']+sum(v['charge'] for v in d['calls'].values()))
 cap=max(reserve_bound(make_payload(a,s,k)) for a,s,k in tasks()); projection=current+remaining*2*cap
 print(f'Pilot-only projection with two attempts per call ${projection:.7f}',flush=True)
 if projection>19: raise RuntimeError('Pilot projection exceeds$19; stopped before launch')
 start=time.monotonic()
 with ThreadPoolExecutor(max_workers=24) as pool: list(pool.map(run_one,tasks()))
 f.save(DIR/'operations.json',{'peak':GATE.peak,'final_limit':GATE.limit,'backoffs':GATE.events,'elapsed_s':time.monotonic()-start,'concurrency_configured':24})
 credit_check('after')
 report()
if __name__=='__main__':
 parser=argparse.ArgumentParser(); parser.add_argument('action',choices=['launch','report']); action=parser.parse_args().action
 if action=='launch': launch()
 else: report()
