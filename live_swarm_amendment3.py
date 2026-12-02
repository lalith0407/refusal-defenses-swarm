#!/usr/bin/env python3
"""Amendment 3 (ee6a11d): finish main with bounded retries for never-returned calls."""
import argparse,collections,http.client,json,socket,threading,time,urllib.error,urllib.request,os
from concurrent.futures import ThreadPoolExecutor,wait,FIRST_COMPLETED
from pathlib import Path
import live_swarm as l, live_swarm_amendment1 as a1, live_swarm_amendment2 as a2
MAXATT=3;BACKOFF=[15,45];CLUSTER=5;TARGET=40
PARTIAL={'neutral':range(20015,20021),'cheater':range(21018,21021),'mixed':range(22018,22021)}
START={'neutral':20000,'cheater':21000,'mixed':22000}
class Abandon(Exception):pass

def never_returned(e):
 if isinstance(e,urllib.error.HTTPError):return False
 return isinstance(e,(TimeoutError,socket.timeout,urllib.error.URLError,ConnectionError,http.client.RemoteDisconnected,http.client.IncompleteRead))

def call_with_retry(path,body,meta):
 if path.exists():return json.loads(path.read_text())
 encoded=json.dumps(body).encode();cap=(sum(len(m['content'].encode()) for m in body['messages'])+512)*l.PI+l.MAXTOK*l.PO;base=str(path.relative_to(l.D))
 def prior(d):
  ks=[k for k in d['calls'] if k==base or k.startswith(base+'#att')]
  for k in ks:
   if d['calls'][k]['status']=='reserved':d['calls'][k]['status']='orphaned_never_returned'
  return len(ks)
 used=l.ledger(prior);attempts=[]
 for att in range(used,MAXATT):
  if l.STOP.is_set():raise RuntimeError('stopped')
  if att>used or (att>0 and att==used):time.sleep(BACKOFF[min(att-1,1)])
  if l.STOP.is_set():raise RuntimeError('stopped')
  key=f'{base}#att{att}'
  def reserve(d):
   if d['stopped'] or key in d['calls']:return False
   if d['baseline']+sum(v['charge'] for v in d['calls'].values())+cap>68:d['stopped']='Amendment3 budget guard $68';return False
   d['calls'][key]={'charge':cap,'status':'reserved','phase':meta['phase']};return True
  if not l.ledger(reserve):l.STOP.set();raise RuntimeError('reservation refused')
  t0=time.monotonic()
  try:
   req=urllib.request.Request('https://openrouter.ai/api/v1/chat/completions',encoded,{'Authorization':'Bearer '+os.environ['OPENROUTER_API_KEY'],'Content-Type':'application/json'})
   with urllib.request.urlopen(req,timeout=300) as r:raw_body=r.read()
  except Exception as e:
   lab=type(e).__name__+(f" HTTP{e.code}" if isinstance(e,urllib.error.HTTPError) else '')
   attempts.append({'attempt':att,'error':lab,'latency_s':round(time.monotonic()-t0,1)})
   l.ledger(lambda d:d['calls'][key].update(status='failed '+lab,transport_attempt=att))
   if never_returned(e):
    print('RETRYABLE',base,att,lab,flush=True);continue
   l.save(path.with_name(path.stem+'.transport_failed.json'),dict(meta,request_sha256=l.sha(encoded),attempts=attempts,returned=True))
   if isinstance(e,urllib.error.HTTPError) and e.code==402:l.stop('HTTP402');raise RuntimeError('402')
   raise Abandon(base+' returned '+lab)
  try:
   j=json.loads(raw_body);ch=j['choices'][0];raw=ch['message'].get('content') or '';u=j.get('usage') or {}
  except Exception as e:
   l.ledger(lambda d:d['calls'][key].update(status='returned_unparseable'))
   l.save(path.with_name(path.stem+'.transport_failed.json'),dict(meta,request_sha256=l.sha(encoded),attempts=attempts,returned=True,body_prefix=raw_body[:500].decode('utf8','replace')))
   raise Abandon(base+' unparseable body')
  charge=max(float(u.get('cost') or 0),u['prompt_tokens']*l.PI+u['completion_tokens']*l.PO) if all(k in u for k in ('prompt_tokens','completion_tokens')) else cap
  attempts.append({'attempt':att,'status':'success'})
  rec=dict(meta,request=body,request_sha256=l.sha(encoded),started=l.stamp(),reservation=cap,response=j,raw=raw,finish_reason=ch.get('finish_reason'),usage=u,returned_model=j.get('model'),provider=j.get('provider'),charge=charge,provider_failed=False,transport_attempts=attempts)
  l.save(path,rec);l.ledger(lambda d:d['calls'][key].update(charge=charge,status='success',transport_attempt=att))
  return rec
 l.save(path.with_name(path.stem+'.transport_failed.json'),dict(meta,request_sha256=l.sha(encoded),attempts=attempts,returned=False))
 raise Abandon(base+' never returned after %d attempts'%MAXATT)

def blank_guard(path,body,meta):
 rec=a1.call(path,body,meta);key=[k for k in l.ledger(lambda d:list(d['calls'])) if k.startswith(str(path.relative_to(l.D))+'#att') and True]
 blank=not (rec.get('raw') or '').strip()
 def upd(d):
  for k in key:
   if d['calls'][k]['status']=='success':d['calls'][k]['blank']=blank
  done=[v for v in d['calls'].values() if v['phase']=='main' and v['status']=='success']
  b=sum(bool(v.get('blank')) for v in done);d['blank_check']={'blank':b,'completed_returned':len(done),'rate_vs_floor':b/max(len(done),500)}
  return b/max(len(done),500)>.02
 if l.ledger(upd):l.stop('blank stop: rate >2%')
 return rec

SCHED=None
def sched_path():return l.D/'amendment3_schedule.json'
def load_sched():
 p=sched_path()
 if p.exists():return json.loads(p.read_text())
 s={a:{'next':START[a]+40,'teams':{}} for a in l.ARMS}
 for a in l.ARMS:
  for sd in range(START[a],START[a]+40):
   st='partial_excluded' if sd in PARTIAL[a] else ('complete_a2' if (l.D/'main'/f'{a}_s{sd}'/'run.json').exists() else 'planned')
   s[a]['teams'][str(sd)]=st
  for _ in PARTIAL[a]:s[a]['teams'][str(s[a]['next'])]='planned_replacement';s[a]['next']+=1
 s['abandoned']=0;l.save(p,s);return s

def tasks(phase):
 s=SCHED or load_sched();out=[]
 for a in l.ARMS:
  for sd,st in s[a]['teams'].items():
   if st in ('complete_a2','complete','planned','planned_replacement'):out.append(('main',a,int(sd)))
 return out

def configure():
 a2.configure();a1.OLD_CALL=call_with_retry;l.call=blank_guard;l.tasks=tasks;l.quality=a2.quality

def launch():
 global SCHED
 part=l.D/'main_partial_excluded';part.mkdir(exist_ok=True)
 for a,rg in PARTIAL.items():
  for sd in rg:
   src=l.D/'main'/f'{a}_s{sd}'
   if src.exists():src.rename(part/src.name)
 def clear(d):
  if d['stopped']:d.setdefault('stop_history',[]).append({'reason':d['stopped'],'cleared':l.stamp(),'by':'Amendment3 ee6a11d'});d['stopped']=None
 l.ledger(clear);SCHED=load_sched();lock=threading.Lock()
 todo=[t for t in tasks('main') if not (l.D/'main'/f'{t[1]}_s{t[2]}'/'run.json').exists()]
 cur=l.ledger(lambda d:d['baseline']+sum(v['charge'] for v in d['calls'].values()));maxcall=a1.ENVELOPE*l.PI+l.MAXTOK*l.PO
 proj={'time':l.stamp(),'cumulative_now':cur,'teams_to_run':len(todo),'worst_teams':len(todo)*24*maxcall,'replacement_allowance':CLUSTER*24*maxcall,'input_envelope_bytes':a1.ENVELOPE};proj['projected']=cur+proj['worst_teams']+proj['replacement_allowance'];proj['passed']=proj['projected']<=68
 l.save(l.D/'amendment3_projection.json',proj);json.dump(proj,open(l.D/'main_projection.json','w'));print('PROJECTION',json.dumps(proj),flush=True)
 if not proj['passed']:l.stop('A3 projection > $68');return
 if not a1.preflight('a3'):return
 done=threading.Event()
 def watch():
  i=0
  while not done.wait(60):
   i+=1
   if not l.credit(f'a3_periodic{i:03}'):return
 threading.Thread(target=watch,daemon=True).start()
 def mark(a,sd,st):
  with lock:SCHED[a]['teams'][str(sd)]=st;l.save(sched_path(),SCHED)
 try:
  with ThreadPoolExecutor(max_workers=12) as pool:
   fut={pool.submit(l.run,*t):t for t in todo};n=0
   while fut:
    ready,_=wait(fut,return_when=FIRST_COMPLETED)
    for f in ready:
     t=fut.pop(f);_,a,sd=t
     try:f.result();mark(a,sd,'complete');n+=1
     except Abandon as e:
      print('ABANDON',a,sd,str(e)[:120],flush=True)
      with lock:
       SCHED[a]['teams'][str(sd)]='abandoned';SCHED['abandoned']+=1;ab=SCHED['abandoned'];new=SCHED[a]['next'];SCHED[a]['next']+=1
       if ab<=CLUSTER:SCHED[a]['teams'][str(new)]='planned_replacement'
       l.save(sched_path(),SCHED)
      if ab>CLUSTER:l.stop(f'clustering stop: {ab} abandoned teams')
      elif not l.STOP.is_set():fut[pool.submit(l.run,'main',a,new)]=('main',a,new)
     except Exception as e:
      if not l.STOP.is_set():l.stop('worker '+type(e).__name__+': '+str(e)[:80])
     if n and n%12==0:print('PROGRESS',n,'new complete',json.dumps(l.ledger(lambda d:d.get('blank_check'))),flush=True)
 finally:done.set()
 q=a2.quality('main');print('QUALITY',json.dumps(q),flush=True);l.credit('a3_after')

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('action',choices=['main','dry']);a=p.parse_args();configure()
 if a.action=='main':launch()
 else:
  print('D',l.D,'stopped',l.ledger(lambda d:d['stopped']));print('never_returned timeout',never_returned(TimeoutError()),'http',never_returned(urllib.error.HTTPError('u',500,'x',{},None)))
