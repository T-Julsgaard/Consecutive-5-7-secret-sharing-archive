"""Bounded exhaustive mixed-family atomic ZY screen of an exact profile.

Float screening only selects substitutions; exact fractions verify violations.
This separates one witness, never all endpoint points.
"""
import os
os.environ['OMP_NUM_THREADS']='1';os.environ['OPENBLAS_NUM_THREADS']='1'
import argparse,json,time,sys
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations,permutations
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'.deps'))
import numpy as np

def terms(p,q,r,s,z):
    row={}
    def mi(a,b,c=0,w=1):
        for coef,t in((1,a|c|z),(1,b|c|z),(-1,c|z),(-1,a|b|c|z)):row[t]=row.get(t,0)+w*coef
    mi(p,q,r,2);mi(p,q,s);mi(r,s);mi(p,q,w=-1);mi(p,r,q);mi(q,r,p)
    return tuple(sorted((t,c)for t,c in row.items()if c))

def main(a):
    data=json.loads(Path(a.source).read_text());m,n=data['copies'];profile={(t,k,l):F(v)for t,k,l,v in data['profile']};nl=8+m+n
    full=1<<nl;h=np.empty(full)
    def hv(mask):return profile[mask&255,((mask>>8)&((1<<m)-1)).bit_count(),(mask>>(8+m)).bit_count()]
    for t in range(full):h[t]=float(hv(t))
    V=list(range(8,8+m));W=list(range(8+m,nl));tested=0;found={};start=time.monotonic();complete=True
    # Canonical distinct-atom sets under separate source permutations.
    for nv in range(1,min(m,3)+1):
        for nw in range(1,min(n,4-nv)+1):
            no=4-nv-nw
            for orig in combinations(range(8),no):
                ids=orig+tuple(V[:nv])+tuple(W[:nw]);remain=[i for i in range(8)if i not in orig]
                z0=[sum(1<<i for j,i in enumerate(remain)if z>>j&1)for z in range(1<<len(remain))]
                zs=np.array([z|sum(1<<v for v in V[nv:nv+k])|sum(1<<v for v in W[nw:nw+l])for z in z0 for k in range(m-nv+1)for l in range(n-nw+1)],dtype=np.int64)
                seen=set()
                for order in permutations(ids):
                    row=terms(*(1<<i for i in order),0)
                    if row in seen:continue
                    seen.add(row);slack=np.zeros(len(zs))
                    for mask,coef in row:slack+=coef*h[zs|mask]
                    tested+=len(zs)
                    if slack.min()<-1e-8:
                        ix=int(np.argmin(slack));z=int(zs[ix]);rr=terms(*(1<<i for i in order),z);value=sum(coef*hv(mask)for mask,coef in rr)
                        if value<0:found[rr]=dict(atoms=list(order),conditioner=z,slack=str(value))
                    if time.monotonic()-start>a.seconds:complete=False;break
                if not complete:break
            if not complete:break
        if not complete:break
    cuts=sorted(found.values(),key=lambda c:F(c['slack']))
    out=dict(source=a.source,scope='Distinct atomic four-variable ZY substitutions using BOTH adaptive families; all disjoint original/count conditioners',complete=complete,tested_orbit_substitutions=tested,violated_substitutions=cuts,seconds=time.monotonic()-start)
    Path(a.source).with_name(Path(a.source).stem+'_mixed_zy.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Mixed ZY',tested,'complete',complete,'violations',len(cuts),'minimum',cuts[0]['slack']if cuts else None,flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source');p.add_argument('--seconds',type=float,default=30);main(p.parse_args())
