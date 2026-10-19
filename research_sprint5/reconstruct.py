"""Exact active-face reconstruction, followed by every-row verification."""
from adaptive import *

def main(a):
    source=Path(a.source);old=json.loads(source.read_text());m,n=old['copies'];s=old['rotations'][1]
    md=build(m,n,s,old['endpoint'],old.get('mixed_ZY_cuts'));nv=md['n'];raw=np.array(old['float_primal_scaled']);slack=md['b']-md['A']@raw
    active=[item for item,z in zip(md['ub'],slack)if abs(z)<1e-8]
    rows=md['eq']+active+[(( (j,1),),0)for j,v in enumerate(raw)if abs(v)<1e-8]
    rows.sort(key=lambda item:len(item[0]));basis={};start=time.monotonic();last=start
    print('Exact reconstruction',nv,len(rows),flush=True)
    for count,(row,rhs)in enumerate(rows):
        if time.monotonic()-start>a.seconds:
            source.with_name(source.stem+'_reconstruction_status.json').write_text(json.dumps(dict(source=str(source),status='bounded elimination timeout',time_limit=a.seconds,seconds=time.monotonic()-start,processed_rows=count,rank=len(basis),variables=nv,exact_certificate=False),indent=2)+'\n')
            raise RuntimeError('Bounded elimination timeout')
        rr={j:F(v)for j,v in row};rr[nv]=-F(rhs)
        while any(j<nv for j in rr):
            j=max(k for k in rr if k<nv);q=rr[j]
            if j not in basis:basis[j]={k:v/q for k,v in rr.items()if v};break
            for k,v in basis[j].items():
                rr[k]=rr.get(k,F(0))-q*v
                if not rr[k]:del rr[k]
        else:
            if rr.get(nv,F(0)):raise RuntimeError(('Inconsistent active equations',count,str(rr[nv])))
        if time.monotonic()-last>10:print('row',count,'rank',len(basis),flush=True);last=time.monotonic()
    free=[j for j in range(nv)if j not in basis]
    out={k:old[k]for k in('adaptive','rotations','copies','endpoint','free','added_information_rows')};out.update(source=str(source),active_rank=len(basis),free_indices=free,exact=False)
    out['mixed_ZY_cuts']=old.get('mixed_ZY_cuts',[])
    for den in(1000,1000000,1000000000):
        x=[F(float(v)).limit_denominator(den)for v in raw]
        for j in range(nv):
            if j in basis:x[j]=-basis[j].get(nv,F(0))-sum(v*x[k]for k,v in basis[j].items()if k<nv and k!=j)
        if exact_ok(x,md):out['exact']=True;break
    out['primal_scaled']=list(map(str,x));save_profile(out,x,md,m,n)
    out['minimum_slack']=str(min(F(rhs)-sum(v*x[j]for j,v in row)for row,rhs in md['ub']));out['bad_equalities']=sum(sum(v*x[j]for j,v in row)!=rhs for row,rhs in md['eq']);out['seconds']=time.monotonic()-start
    source.with_name(source.stem+'_exact.json').write_text(json.dumps(out,indent=2)+'\n');print('Exact?',out['exact'],'rank',len(basis),'free',len(free),'minimum',out['minimum_slack'],flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source');p.add_argument('--seconds',type=float,default=60);main(p.parse_args())
