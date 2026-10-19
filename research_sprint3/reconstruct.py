"""Coherent exact reconstruction on a numerically suggested active face.

Active-row selection is heuristic. Exact primal checking is the certificate.
No claim is made when the selected equations are inconsistent or time out.
"""
from endpoint import *

def main():
    p=argparse.ArgumentParser();p.add_argument('--seconds',type=float,default=60);p.add_argument('--copies',type=int,default=3);p.add_argument('--source');a=p.parse_args()
    rots=[0,3];m=a.copies;md,ub,ubl,eq,eql,A,b,E,e=model(rots,m);n=md['n']
    source=Path(a.source)if a.source else Path(__file__).with_name(f'endpoint_0_3_m{m}_highs-ipm_sum.json')
    old=json.loads(source.read_text());raw=np.array(old['float_primal_scaled'])
    slack=b-A@raw;active=[(row,rhs)for (row,rhs),s in zip(ub,slack)if abs(s)<1e-8]
    rows=eq+active+[(( (j,1),),0)for j,v in enumerate(raw)if abs(v)<1e-8]
    rows.sort(key=lambda item:len(item[0]));basis={};start=time.monotonic();last=start
    print('Reconstruct',n,'equations',len(rows),flush=True)
    for count,(row,rhs)in enumerate(rows):
        if time.monotonic()-start>a.seconds:raise RuntimeError('Bounded exact elimination timed out')
        rr={j:F(v)for j,v in row};rr[n]=-F(rhs)
        while any(j<n for j in rr):
            j=max(k for k in rr if k<n);q=rr[j]
            if j not in basis:
                basis[j]={k:v/q for k,v in rr.items()if v};break
            for k,v in basis[j].items():
                rr[k]=rr.get(k,F(0))-q*v
                if not rr[k]:del rr[k]
        else:
            if rr.get(n,F(0)):raise RuntimeError(('Inconsistent selected active equations',count,str(rr[n])))
        if time.monotonic()-last>10:print('rows',count,'rank',len(basis),flush=True);last=time.monotonic()
    free=[j for j in range(n)if j not in basis]
    print('Exact face rank',len(basis),'free',len(free),'seconds',time.monotonic()-start,flush=True)
    out=dict(rotations=rots,copies=m,scale=33,explicit_endpoint_face=True,free=md['free'],added_information_rows=md['cuts'],active_rows=len(active),exact_rank=len(basis),free_indices=free,exact=False,source=str(source))
    for den in (1000,1000000,1000000000):
        x=[F(float(v)).limit_denominator(den)for v in raw]
        for j in range(n):
            if j in basis:x[j]=-basis[j].get(n,F(0))-sum(v*x[k]for k,v in basis[j].items()if k<n and k!=j)
        if exact_ok(x,ub,eq):out.update(exact=True,free_denominator_limit=den);break
    save_profile(out,x,md,rots,m)
    out['minimum_inequality_slack']=str(min(F(rhs)-sum(v*x[j]for j,v in row)for row,rhs in ub))
    out['nonzero_equality_residuals']=sum(sum(v*x[j]for j,v in row)!=rhs for row,rhs in eq)
    out['seconds']=time.monotonic()-start
    Path(__file__).with_name(f'reconstructed_m{m}.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Reconstructed exact',out['exact'],'minslack',out['minimum_inequality_slack'],'bad equalities',out['nonzero_equality_residuals'],flush=True)

if __name__=='__main__':main()
