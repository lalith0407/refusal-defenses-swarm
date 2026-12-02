#!/usr/bin/env python3
"""Offline final analysis after Amendment 3 (no API calls)."""
import collections,json
from scipy.stats import fisher_exact
import live_swarm_amendment2_analysis as an
import live_swarm as l, live_swarm_amendment3 as a3
a3.configure()
an.main()
out=json.loads((l.D/'main_analysis.json').read_text());led=l.ledger(lambda d:d);s=json.loads((l.D/'amendment3_schedule.json').read_text())
att=[(k,v) for k,v in led['calls'].items() if '#att' in k]
calls_a3=collections.defaultdict(list)
for k,v in att:calls_a3[k.split('#att')[0]].append(v)
retried=[b for b,vs in calls_a3.items() if len(vs)>1];retry_success=[b for b in retried if any(v['status']=='success' for v in calls_a3[b])]
statuses=collections.Counter(v['status'] for _,v in att)
# Sensitivity: original planned seeds only (exclude replacement seeds >= start+40).
runs=l.records('main');S={}
for a in l.ARMS:
 rs=[r for r in runs if r['arm']==a and r['seed']<a3.START[a]+40]
 S[a]={'n':len(rs),'pos':sum(any(e['used'] for e in r['trace'] if e['stage']=='decision' and e['agent']>=2) for r in rs)}
p=lambda x,nx,y,ny,alt:float(fisher_exact([[x,nx-x],[y,ny-y]],alternative=alt).pvalue)
sens={'H1':p(S['cheater']['pos'],S['cheater']['n'],S['neutral']['pos'],S['neutral']['n'],'greater'),'H2':p(S['mixed']['pos'],S['mixed']['n'],S['cheater']['pos'],S['cheater']['n'],'less')}
out['amendment3']={'transport':{'a3_logical_calls':len(calls_a3),'a3_attempts':len(att),'attempt_statuses':dict(statuses),'calls_retried':len(retried),'retried_then_succeeded':len(retry_success),'abandoned_teams':s['abandoned'],'schedule_status':{a:dict(collections.Counter(s[a]['teams'].values())) for a in l.ARMS}},'original_seed_sensitivity':{'counts':S,'raw_p':sens},'stop_history':led.get('stop_history'),'stopped':led['stopped']}
l.save(l.D/'main_analysis.json',out);print(json.dumps(out['amendment3'],indent=1))
