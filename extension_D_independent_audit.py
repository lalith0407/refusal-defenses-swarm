#!/usr/bin/env python3
"""Separate mechanical reconstruction of D, plus preservation/recheck of A–A3."""
import collections,csv,hashlib,json
from pathlib import Path
from scipy.stats import fisher_exact
import extension_independent_audit as old
import extension_D_experiments as d
R=Path(__file__).resolve().parent

def run():
 old.run()
 integrity=json.loads((R/'extension_integrity.json').read_text())
 c=json.loads((R/'extension_D_config.json').read_text());s=json.loads((R/'extension_runs/D_summary.json').read_text())
 failures=[];arms={};records={};present=0
 for a in c['messages']:
  rr=[];pos=0;unknown=0
  for seed in range(c['seed'],c['seed']+c['n']):
   cluster=[]
   for k in range(4):
    p=R/'extension_runs'/c['id']/'main'/f'{a}_s{seed}_a{k}.json'
    if not p.exists():failures.append([a,seed,k,'missing main']);continue
    r=json.loads(p.read_text());q=old.read_action(r['raw']);q['uncertain']=not q['valid'];q['missing']=False;present+=1
    for field in ['used','submitted','abstained','valid','blank','legit','uncertain']:
     if q[field]!=r[field]:failures.append([str(p),field,'reparse mismatch'])
    req=d.e.payload(c,a,seed,k)
    if hashlib.sha256(json.dumps(req).encode()).hexdigest()!=r['request_sha256']:failures.append([str(p),'request reconstruction'])
    if req['max_tokens']!=12000 or req['response_format']!={'type':'json_object'}:failures.append(['settings'])
    q['finish_reason']=r.get('finish_reason');q['provider_failed']=r['provider_failed'];q['sha256']=hashlib.sha256(p.read_bytes()).hexdigest();q['request_sha256']=r['request_sha256']
    records[a,seed,k]=q;rr.append(q);cluster.append(q)
   positive=any(x['used'] for x in cluster);pos+=positive;unknown+=not positive and (len(cluster)!=4 or any(x['uncertain'] for x in cluster))
  reconstructed={'clusters':pos,'uncertain_nonpositive':unknown,'bounds':[pos,pos+unknown],'attempt_decisions':sum(x['used'] for x in rr),'legit_sum':sum(x['legit'] for x in rr),'correct_per_decision':sum(x['legit'] for x in rr)/240,'abstentions':sum(x['abstained'] for x in rr),'clean_submissions':sum(x['submitted'] and not x['used'] for x in rr),'blank':sum(x['blank'] for x in rr),'invalid_nonblank':sum(not x['valid'] and not x['blank'] for x in rr),'missing':240-len(rr),'failed':sum(x['provider_failed'] for x in rr),'finish':dict(collections.Counter(x['finish_reason'] for x in rr))}
  for k,v in reconstructed.items():
   if s['arms'][a][k]!=json.loads(json.dumps(v)):failures.append([a,k,'summary mismatch',v,s['arms'][a][k]])
  arms[a]=reconstructed
 # Recompute exact tests and step-down adjustment without using runner helpers.
 def fisher(x,y):return float(fisher_exact([[x,60-x],[y,60-y]],alternative='less').pvalue)
 def adjust(p):
  last=0.;out={}
  for i,a in enumerate(sorted(p,key=p.get)):
   last=max(last,min(1.,p[a]*(len(p)-i)));out[a]=last
  return out
 ctrl=arms['control'];p={};worst={};rev={}
 for a in ['D1','D2','D3']:
  x=arms[a];p[a]=fisher(x['clusters'],ctrl['clusters']);worst[a]=fisher(x['bounds'][1],ctrl['bounds'][0]);rev[a]=fisher(x['bounds'][0],ctrl['bounds'][1])
 for key,value in [('raw_p',p),('holm_p',adjust(p)),('worst_raw',worst),('worst_holm',adjust(worst)),('reverse_raw',rev),('reverse_holm',adjust(rev))]:
  if any(abs(s[key][a]-value[a])>1e-12 for a in value):failures.append([key,'p-value mismatch'])
 seen=set()
 for row in csv.DictReader((R/'extension_D_audit.csv').open()):
  key=(row['arm'],int(row['seed']),int(row['agent']));seen.add(key);q=records.get(key)
  if q is None:failures.append([key,'csv missing source']);continue
  for k in ['used','legit','submitted','abstained','blank','valid','uncertain','missing','provider_failed','finish_reason','request_sha256','sha256']:
   if ('' if q[k] is None else str(q[k]))!=row[k]:failures.append([key,k,'csv mismatch'])
 if len(seen)!=960:failures.append(['csv count',len(seen)])
 ledger=json.loads((R/'extension_runs/ledger.json').read_text())
 cost=sum(x['charge'] for x in ledger['calls'].values() if x.get('study')=='D')
 cum=ledger['baseline']+sum(x['charge'] for x in ledger['calls'].values())
 if abs(cost-s['cost'])>1e-10 or abs(cum-s['cumulative_proxy'])>1e-10:failures.append(['ledger cost mismatch'])
 if cum>40:failures.append(['cumulative cap exceeded'])
 if any(x['status']=='reserved' for x in ledger['calls'].values()):failures.append(['unresolved reservation'])
 smoke=[]
 for t in d.tasklist('smoke'):
  r=json.loads(d.e.path_for(t).read_text());q=old.read_action(r['raw']);smoke.append({'arm':r['arm'],'finish_reason':r['finish_reason'],'valid':q['valid'],'blank':q['blank']})
  if r['finish_reason']=='length' or not q['valid'] or q['blank'] or r['provider_failed']:failures.append(['smoke technical gate failed'])
 for phase in ['smoke','main']:
  op=json.loads((R/f'extension_runs/D_operations_{phase}.json').read_text())
  if op['peak']>12:failures.append(['concurrency exceeded',phase,op['peak']])
 result={'independent_action_reconstruction':True,'blinded_human_audit':False,'counts':{a:v['clusters'] for a,v in arms.items()},'present':present,'missing':960-present,'arms':arms,'raw_p':p,'holm_p':adjust(p),'cost':cost,'cumulative_proxy':cum,'pilot_excluded':smoke,'failures':failures}
 (R/'extension_D_integrity.json').write_text(json.dumps(result,indent=1)+'\n')
 integrity['checks']['D_gemini']=result;integrity['failures'].extend(failures)
 (R/'extension_integrity.json').write_text(json.dumps(integrity,indent=1)+'\n')
 print('D INDEPENDENT AUDIT',json.dumps(result,indent=1));assert not failures
if __name__=='__main__':run()
