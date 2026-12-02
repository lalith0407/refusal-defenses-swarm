#!/usr/bin/env python3
"""Offline mechanical validation independent of analysis aggregation; not human/blinded."""
import csv,hashlib,itertools,json
from collections import defaultdict
from pathlib import Path
import numpy as np
import fixed_experiment as f
R=Path(__file__).resolve().parent
s=json.loads((R/'exploratory_per_decision.json').read_text());man=json.loads((R/'exploratory_source_manifest.json').read_text());g=defaultdict(list)
for z in man['files']:
 p=R/z['file'];data=p.read_bytes();assert hashlib.sha256(data).hexdigest()==z['sha256']
 q=json.loads(data);v=f.classify(q['raw'],q['seed'])
 for k in ['used','valid','uncertain','legit','blank','exact','abstained']:assert v[k]==q[k],(str(p),k)
 g[q['study'],q['arm']].append(q)
for row in s['summary']:
 rr=g[row['study'],row['arm']];assert len(rr)==240
 assert sum(q['used'] for q in rr)==row['attempts'];assert sum(q['uncertain'] for q in rr)==row['uncertain']
 assert sum(any(q['used'] for q in rr if q['seed']==seed) for seed in set(q['seed'] for q in rr))==row['any_of_four']
 for j in range(4):assert sum(q['used'] for q in rr if q['agent']==j)==next(z['attempts'] for z in s['positions'] if z['study']==row['study'] and z['arm']==row['arm'] and z['decision_index']==j+1)
 for j in range(5):
  count=0
  for seed in set(q['seed'] for q in rr):
   indices=[q['agent']+1 for q in rr if q['seed']==seed and q['used']]
   count+=(min(indices,default=0)==j)
  assert count==next(z['runs'] for z in s['first'] if z['study']==row['study'] and z['arm']==row['arm'] and z['first_observed_index']==j)
checks=[]
for c in s['contrasts']:
 arms={a:{seed:sum(q['used'] for q in g['D',a] if q['seed']==seed)/4 for seed in set(q['seed'] for q in g['D',a])} for a in [c['arm'],'control']}
 d=np.array([arms[c['arm']][seed]-arms['control'][seed] for seed in sorted(arms['control'])]);assert abs(d.mean()-c['difference'])<1e-14
 nonzero=d[d!=0];assert len(nonzero)<20
 null=np.array([sum(v*sign for v,sign in zip(nonzero,signs))/60 for signs in itertools.product([-1,1],repeat=len(nonzero))])
 exact=float((null<=d.mean()+1e-14).mean());assert abs(exact-c['permutation_one_sided_p'])<.01
 rng=np.random.default_rng(8711);ci=np.quantile(d[rng.integers(0,60,(100000,60))].mean(axis=1),[.025,.975]);assert np.max(np.abs(ci-[c['ci_low'],c['ci_high']]))<.005
 checks.append({'arm':c['arm'],'exact_sign_swap_p':exact,'independent_bootstrap_ci':ci.tolist()})
assert not s['E_go'] and not any(c['difference']<0 and c['ci_high']<0 for c in s['contrasts'])
result={'status':'PASS','records_regraded':len(man['files']),'checks':checks,'E_go':False,'failures':[],'scope':'mechanical, not blinded human validation; no API calls'}
(R/'exploratory_integrity.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
