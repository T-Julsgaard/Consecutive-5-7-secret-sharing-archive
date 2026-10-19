"""Bounded parameter scan for the conditional sharpened extension inequality."""
from aggregate_scan import model,solve,F,Path,json,time

started=time.monotonic();m=model(23,54);records=[]
for k in [2,3,4,5,6,8,12,16]:
    for lam in map(F,['1/8','1/4','1/2','3/4','1','5/4','3/2','2','3','4','8']):
        sol,_,_=solve(m,86,k,lam)
        assert sol.success
        records.append(dict(k=k,lambda_=str(lam),bound=float(sol.fun)))
        if sol.fun>50/33+1e-8:print('IMPROVEMENT',records[-1],flush=True)
out=dict(description=__doc__,records=records,seconds=time.monotonic()-started,best=max(records,key=lambda d:d['bound']))
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print('BEST',out['best'],'seconds',round(out['seconds'],2))
