"""Check exact Double Markov extensions at the current relaxation witness.

This is a discovery feasibility scan. D=0 is checked on the fixed original
profile only, not asserted universally. A violation must be promoted to a
finite-k globally valid inequality and exact-certified before claiming a bound.
"""
from aggregate_scan import model,solve,mutual,ROOT,F,np,linprog,Path,json,time

started=time.monotonic();old=json.loads((ROOT/'robust_round4/entropy/sharpened_k_4.json').read_text());fixed=list(map(F,old['primal'][:17]))
data=json.loads(Path(__file__).with_name('aggregate_broad.json').read_text());records=[];violations=[];cache={}
sources=[r for r in data['records'] if F(r['d'])==0]
for index,rec in enumerate(sources):
    if time.monotonic()-started>540:break
    a,x,y=rec['a'],rec['x'],rec['y']
    if (x,y) not in cache:cache[x,y]=model(x,y)
    m=cache[x,y];terms=mutual(a,x|y,256)+[(1,256|x),(-1,x),(1,256|y),(-1,y)]
    row,c=m['expr'](terms);obj=np.zeros(m['n'])
    for j,v in row.items():obj[j]=float(v)
    bounds=[(float(v),float(v)) for v in fixed]+[(0,None)]*(m['n']-17)
    sol=linprog(obj,A_ub=m['A'],b_ub=list(map(float,m['b'])),bounds=bounds,method='highs',options={'time_limit':90})
    assert sol.success,sol.message
    minimum=float(sol.fun)+float(c);record=dict(a=a,x=x,y=y,e=m['e'],minimum=minimum)
    records.append(record)
    if minimum>1e-7:
        violations.append(record);print('EXACT_DM_VIOLATION',record,flush=True)
        for k in(16,64,256):
            trial,_,_=solve(m,a,k,F(1));print('finite_k',k,'bound',trial.fun if trial.success else trial.message,flush=True)
    if index%100==0:print('progress',index,'/',len(sources),'seconds',round(time.monotonic()-started,1),flush=True)
out=dict(description=__doc__,candidate_count=len(sources),tested=len(records),seconds=time.monotonic()-started,records=records,violations=violations)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print('DONE',len(records),'violations',len(violations),'seconds',round(out['seconds'],2),flush=True)
