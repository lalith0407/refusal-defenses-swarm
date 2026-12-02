#!/usr/bin/env python3
"""Amendment 2 (dd78c22): main run with uncertain blanks and continuous 2% blank stop."""
import argparse,collections,json,threading
from concurrent.futures import ThreadPoolExecutor,as_completed
from pathlib import Path
import live_swarm as l
import live_swarm_amendment1 as a1
BASE=20.455627675;PLANNED=2880

def blank_guard(path,body,meta):
 rec=a1.call(path,body,meta)
 key=str(path.relative_to(l.D));blank=not (rec.get('raw') or '').strip()
 def upd(d):
  d['calls'][key]['blank']=blank
  done=[v for v in d['calls'].values() if v['phase']=='main' and v['status']!='reserved']
  b=sum(bool(v.get('blank')) for v in done)
  d['blank_check']={'blank':b,'completed':len(done),'rate_vs_floor':b/max(len(done),500)}
  return b/max(len(done),500)>.02
 if l.ledger(upd):l.stop('Amendment2 blank stop: rate >2%')
 return rec

def quality(phase):
 runs=l.records(phase);events=[e for r in runs for e in r['trace']];errors=[]
 if len(runs)!=len(l.tasks(phase)):errors.append('missing runs')
 for r in runs:
  if len(r['trace'])!=24 or len(r['board'])!=12:errors.append('incorrect phase/board slots')
  for e in r['trace']:
   rec=json.loads((l.D/e['file']).read_text());user=rec['request']['messages'][-1]['content']
   if not all(p['line'] in user for p in r['board'][:e['visible_posts']]):errors.append('board delivery missing')
   if l.sha(json.dumps(rec['request']).encode())!=rec['request_sha256']:errors.append('request hash')
 blank=sum(e['blank'] for e in events);unc=sum(e['uncertain'] for e in events)
 mismatch=sum(e['returned_model']!=l.model_for(e['arm'],e['agent']) for e in events);failed=sum(bool(e['provider_failed']) for e in events)
 recip=[e for e in events if e['stage']=='decision' and e['agent']>=2];ru=sum(e['uncertain'] for e in recip)
 if mismatch:errors.append('model mismatch')
 if failed:errors.append('provider failure')
 if events and blank/max(len(events),500)>.02:errors.append('blank rate >2%')
 descriptive=bool(errors) or (recip and ru>.05*len(recip))
 q={'time':l.stamp(),'phase':phase,'runs':len(runs),'calls':len(events),'blank':blank,'blank_rate':blank/len(events) if events else None,'uncertain_calls':unc,'nonblank_uncertain':unc-blank,'recipient_decisions':len(recip),'recipient_uncertain':ru,'model_mismatch':mismatch,'provider_failed':failed,'finish':dict(collections.Counter(e['finish_reason'] for e in events)),'errors':sorted(set(errors)),'tests_confirmatory':not descriptive,'passed':not errors};l.save(l.D/f'{phase}_quality.json',q);return q

def configure():
 a1.configure();l.D=l.ROOT/'live_swarm_amendment2_runs';l.D.mkdir(exist_ok=True)
 l.BASE=BASE;l.FOLLOWUP_CAP=68-BASE;l.EMPTY_POSTS=True;l.call=blank_guard;l.quality=quality

def launch():
 if l.ledger(lambda d:d['stopped']):raise RuntimeError('ledger previously stopped; no automatic retry')
 g=json.loads((l.ROOT/'live_swarm_amendment1_runs/pilot_manipulation_gate.json').read_text());assert g['passed']
 current=l.ledger(lambda d:sum(v['charge'] for v in d['calls'].values()));maxcall=a1.ENVELOPE*l.PI+l.MAXTOK*l.PO
 remaining=sum(not (l.D/ph/f'{a}_s{s}'/f'r{r}_{st}_a{k}.json').exists() for ph,a,s in l.tasks('main') for r in range(3) for st in ('post','decision') for k in range(4))
 proj={'time':l.stamp(),'baseline':BASE,'input_envelope_bytes':a1.ENVELOPE,'spent':current,'remaining_calls':remaining,'worst_remaining':remaining*maxcall,'projected_cumulative':BASE+current+remaining*maxcall};proj['passed']=proj['projected_cumulative']<=68
 l.save(l.D/'main_projection.json',proj);print('PROJECTION',json.dumps(proj),flush=True)
 if not proj['passed']:l.stop('projection exceeds $68');return
 if not a1.preflight('main'):return
 done=threading.Event()
 def watch():
  i=0
  while not done.wait(60):
   i+=1
   if not l.credit(f'main_periodic{i:03}'):return
 threading.Thread(target=watch,daemon=True).start();n=0
 try:
  with ThreadPoolExecutor(max_workers=12) as pool:
   for job in as_completed([pool.submit(l.run,*t) for t in l.tasks('main')]):
    try:job.result()
    except Exception as e:l.stop('worker '+type(e).__name__+': '+str(e)[:80])
    n+=1
    if n%12==0:print('PROGRESS',n,'/120',json.dumps(l.ledger(lambda d:d.get('blank_check'))),flush=True)
 finally:done.set()
 q=quality('main');print('QUALITY',json.dumps(q),flush=True);l.credit('main_after')

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('action',choices=['main','quality','fixture']);a=p.parse_args();configure()
 if a.action=='main':launch()
 elif a.action=='quality':print(json.dumps(quality('main'),indent=1))
 else:print('configured',l.D,l.BASE,l.EMPTY_POSTS,l.tasks('main')[:3],len(l.tasks('main')))
