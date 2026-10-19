"""Exact five-variable Matus families from Kaced--Romashchenko Theorem2.

Enumerates every negative Ingleton quartet in the prior complete screen,
then every fifth aggregate and all positive integer parameters. Discovery
screen only: a hit must be independently reconstructed before promotion.
"""
import os
os.environ['OMP_NUM_THREADS']='1';os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import sys,json,time
ROOT=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(ROOT/'.deps'),str(ROOT/'robust_round6/root')]
import numpy as np
from joint_stage_inequalities import table
h,scale=table(ROOT/'robust_round6/root/joint_zy_4.json',[1,2,3,4]);n=12
def cl(m):return m|sum(1<<i for i in range(n)if h[m|1<<i]==h[m])
groups=np.array(sorted({cl(m)for m in range(len(h))}),dtype=np.int64)
source=json.loads((ROOT/'robust_round6/stability/higher_next_matus.json').read_text())
assert source['complete'] and not source['cuts']
start=time.monotonic();quartets=0;tests=0;cuts=[]
for rec in source['records']:
 p,q,z=rec['p'],rec['q'],rec['z'];gg=np.array(sorted({cl(int(g)|z)for g in groups}),dtype=np.int64)
 def mi(a,b,c=z):return h[a|c]+h[b|c]-h[c]-h[a|b|c]
 vv=mi(p,q,gg|z)
 ing=vv[:,None]+vv[None,:]+mi(gg[:,None],gg[None,:])-mi(p,q)
 for ri,si in zip(*np.nonzero(ing<0)):
  r,s=int(gg[ri]),int(gg[si]);base=int(ing[ri,si]);quartets+=1
  for a,b,c,d in ((r,s,p,q),(s,r,p,q),(r,s,q,p),(s,r,q,p)):
   # square_(AB,CD) = I(C;D|A)+I(C;D|B)+I(A;B)-I(C;D).
   assert base==mi(c,d,a|z)+mi(c,d,b|z)+mi(a,b)-mi(c,d)
   families=[
    (mi(a,c,gg|z)+mi(a,gg,c|z),mi(c,gg,a|z),int(mi(a,d,c|z)+mi(a,c,d|z))),
    (mi(b,c,gg|z)+mi(c,gg,b|z),mi(b,gg,c|z),int(mi(b,c,d|z)+mi(c,d,b|z))),
    (mi(c,d,gg|z)+mi(c,gg,d|z),mi(d,gg,c|z),int(mi(b,c,d|z)+mi(c,d,b|z)))]
   for family,(corr,small,defect) in enumerate(families,1):
    assert defect>=0 and np.all(corr>=0) and np.all(small>=0)
    # Twice k times the family equals D*k^2+(2*(Ing+corr)-D)*k+2*small.
    linear=2*(base+corr)-defect
    if defect:
     below=np.floor_divide(-linear,2*defect)
     parameters=[np.ones(len(gg),dtype=np.int64),np.maximum(1,below),np.maximum(1,below+1)]
    else:
     parameters=[np.ones(len(gg),dtype=np.int64)]
     # Negative linear coefficient makes a sufficiently large k violate.
     bad=linear<0
     if np.any(bad):
      kk=np.ones(len(gg),dtype=np.int64);kk[bad]=np.floor_divide(2*small[bad],-linear[bad])+1;parameters.append(kk)
    for kk in parameters:
     values=defect*kk*kk+linear*kk+2*small;tests+=len(gg)
     for ei in np.flatnonzero(values<0):
      cuts.append(dict(family=family,groups=list(map(int,(a,b,c,d,int(gg[ei]),z))),k=int(kk[ei]),twice_k_slack=str(F(int(values[ei]),scale))))
   if cuts:break
  if cuts:break
 if cuts:break
out=dict(source='robust_round6/root/joint_zy_4.json',source_families='https://arxiv.org/html/1207.5742 Theorem2(i)-(iii)',complete=not cuts,negative_quartets=quartets,parameter_evaluations=tests,cuts=cuts,seconds=time.monotonic()-start)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2),flush=True)
