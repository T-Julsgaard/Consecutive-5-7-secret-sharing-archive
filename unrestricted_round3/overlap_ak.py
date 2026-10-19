"""Overlapping strong AK extensions of the original cyclic(5,7) entropy point.

Search scope: ordered nonmodular overlapping pairs of flats, modulo D7.
Previous disjoint AK cases are deliberately excluded. Uses all subset AK
identities and all9-variable elemental Shannon inequalities.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,sys,time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'entropy'))
from ak_extension import build
from shannon import entropy,transform

BASE=list(map(F,json.loads((ROOT/'entropy/shannon_certificate.json').read_text())['primal']))

def candidates():
    h=[]
    for s in range(256):
        a,b=entropy(s);h.append(sum(F(u)*v for u,v in zip(a,BASE))+b)
    flats=[s for s in range(256) if all(h[s|1<<i]>h[s] for i in range(8) if not s>>i&1)]
    seen=set();pairs=[]
    for a in flats:
        if a.bit_count()<2:continue
        for b in flats:
            if not a&b or h[a]+h[b]<=h[a|b]+h[a&b] or (a,b) in seen:continue
            orbit={(transform(a&127,t,r)|(a&128),transform(b&127,t,r)|(b&128)) for t in range(7) for r in(-1,1)}
            seen.update(orbit);pairs.append(min(orbit))
    return sorted(set(pairs),key=lambda p:(-p[0].bit_count(),-p[1].bit_count(),p))

def rational_witness(values,A,b,fixed):
    for denominator in(20,60,120,420,2520,10080,1000000):
        x=[F(float(v)).limit_denominator(denominator) for v in values]
        if fixed and x[:17]!=BASE:continue
        if any(v<0 for v in x):continue
        if all(sum(F(a)*v for a,v in zip(row,x) if a)<=bound for row,bound in zip(A,b)):
            return x
    return None

def solve(a,b,limit,fixed=True):
    A,bounds,labels,free=build(a,b);n=len(A[0]);c=np.zeros(n)
    if fixed:c[17:]=1
    else:c[0]=1
    variable_bounds=[(float(v),float(v)) for v in BASE]+[(0,None)]*len(free) if fixed else (0,None)
    result=linprog(c,A_ub=csr_matrix(np.array(A)),b_ub=bounds,bounds=variable_bounds,method='highs',
        options={'time_limit':limit,'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
    record={'left':a,'right':b,'fixed_base':fixed,'status':int(result.status),'message':result.message,
        'variables':n,'constraints':len(bounds)}
    if result.success:
        x=rational_witness(result.x,A,bounds,fixed)
        record['exact']=x is not None
        if x is not None:
            record['primal']=list(map(str,x));record['free_auxiliary_sets']=free;record['ratio']=str(x[0])
        if not fixed:
            y=[F(float(-v)).limit_denominator(1000000) for v in result.ineqlin.marginals]
            exact_dual=all(v>=0 for v in y) and all(sum(F(A[i][j])*y[i] for i in range(len(y)) if y[i] and A[i][j])>=(-1 if j==0 else 0) for j in range(n))
            exact_dual &= sum(F(v)*w for v,w in zip(bounds,y))==(-x[0] if x else None)
            record['exact_dual']=exact_dual
            record['dual']=[[labels[i],str(v)] for i,v in enumerate(y) if v]
    return record

def main(seconds,per_case,output,max_cases):
    path=Path(output);data={'description':__doc__,'base':list(map(str,BASE)),'records':[]}
    if path.exists():data=json.loads(path.read_text())
    pairs=candidates();data['candidate_orbits']=len(pairs)
    done={(r['left'],r['right']) for r in data['records']};start=time.monotonic();new=0
    for a,b in pairs:
        if (a,b) in done:continue
        if time.monotonic()-start>=seconds or new>=max_cases:break
        record=solve(a,b,per_case);data['records'].append(record);new+=1
        if record['status']==2:
            record['full_ratio_search']=solve(a,b,max(20,per_case),fixed=False)
        if len(data['records'])%20==0 or record['status']!=0 or not record.get('exact'):
            print(f'{len(data["records"])}/{len(pairs)} AK({a},{b}) status{record["status"]} exact{record.get("exact")} elapsed{time.monotonic()-start:.1f}s',flush=True)
        data['elapsed_last_batch']=time.monotonic()-start
        if len(data['records'])%20==0 or record['status']!=0 or not record.get('exact'):
            path.write_text(json.dumps(data,separators=(',',':'))+'\n')
        if record['status']==2:print('Fixed endpoint obstruction; full-ratio audit:',record['full_ratio_search'],flush=True);break
    path.write_text(json.dumps(data,separators=(',',':'))+'\n')
    print(f'Finished {len(data["records"])}/{len(pairs)} overlapping AK cases,elapsed{time.monotonic()-start:.1f}s',flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--seconds',type=float,default=280);p.add_argument('--per-case',type=float,default=5)
    p.add_argument('--max-cases',type=int,default=10000);p.add_argument('--output',default=str(Path(__file__).with_name('overlap_ak_results.json')))
    a=p.parse_args();main(a.seconds,a.per_case,a.output,a.max_cases)
