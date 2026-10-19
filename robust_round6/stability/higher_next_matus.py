"""Bounded grouped four-variable ZY/Matús separation on reoptimized joint W1..4.

Pairs P,Q run through all closed aggregate groups. Other two groups likewise
cover all aggregate closures. Stops at first genuine inequality violation.
"""
import os
os.environ['OMP_NUM_THREADS']='1';os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
import sys,json,time
ROOT=Path(__file__).resolve().parents[2];sys.path[:0]=[str(ROOT/'.deps'),str(ROOT/'robust_round6/root')]
import numpy as np
from joint_stage_inequalities import table
h,scale=table(ROOT/'robust_round6/root/joint_zy_4.json',[1,2,3,4]);n=12
def cl(m):return m|sum(1<<i for i in range(n)if h[m|1<<i]==h[m])
groups=np.array(sorted({cl(m)for m in range(len(h))}),dtype=np.int64)
start=time.monotonic();records=[];cuts=[];tested=0
for z in(0,22,128,1814):
    gg=np.array(sorted({cl(int(g)|z)for g in groups}),dtype=np.int64)
    def mi(a,b,c=z):return h[a|c]+h[b|c]-h[c]-h[a|b|c]
    cd=mi(gg[:,None],gg[None,:])
    for p,q in combinations(gg,2):
        if time.monotonic()-start>240:break
        if mi(p,q)<=0:continue
        tested+=1
        v=mi(p,q,gg|z);d=mi(p,gg,q|z)+mi(q,gg,p|z)
        ing=v[:,None]+v[None,:]+cd-mi(p,q)
        bests=ing.argmin(axis=1);low=ing[np.arange(len(gg)),bests]
        positions=np.flatnonzero(low<0)
        for i in positions:
            g,dd,vv=map(int,(low[i],d[i],v[i]));r,s=int(gg[i]),int(gg[bests[i]])
            if g+dd+vv<0:cuts.append(dict(kind='ZY',groups=list(map(int,(p,q,r,s,z))),slack=str(F(g+dd+vv,scale))))
            if dd==0:ss=[1]if g>=0 else[max(1,vv//(-g)+1)]
            else:
                t=(-2*g-dd)//(2*dd);ss=sorted({1,max(1,t),max(1,t+1)})
            for k in ss:
                value=k*g+vv+k*(k+1)//2*dd
                if value<0:cuts.append(dict(kind='Matus',k=k,groups=list(map(int,(p,q,r,s,z))),slack=str(F(value,scale))))
        if len(positions):records.append(dict(p=int(p),q=int(q),z=z,negative_ingleton_contexts=len(positions),minimum=str(F(int(low.min()),scale))))
        if cuts:break
    if cuts or time.monotonic()-start>240:break
out=dict(source='robust_round6/root/joint_zy_4.json',group_count=len(groups),tested_pairs=tested,conditioners=[0,22,128,1814],complete=time.monotonic()-start<=240 and not cuts,records=records,cuts=cuts,seconds=time.monotonic()-start)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print('DONE grouped Matús pairs',tested,'negIng contexts',len(records),'cuts',len(cuts),'seconds',round(out['seconds'],2),flush=True);print(cuts[:5])
