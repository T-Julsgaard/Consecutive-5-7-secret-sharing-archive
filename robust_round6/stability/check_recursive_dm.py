"""Independent exact saturation check for all stage-one aggregate Double Markov triples.

No project entropy code, numerical solvers, or third-party dependencies.
This verifies a barrier for one fixed polymatroid, not a real scheme.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
from math import lcm
import json,time
ROOT=Path(__file__).resolve().parents[2]
start=time.monotonic()
data=json.loads((ROOT/'robust_round5/entropy/exact_all_8.json').read_text())
v=list(map(F,data['primal']));w=data['local_auxiliary_coordinates'];v=v[:17]+v[17:17+w]
reps=[1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127]
def auth(m):return any(all(m>>(s+i)%7&1 for i in range(5))for s in range(7))
def orb(m):return min(sum(1<<((s*i+t)%7)for i in range(7)if m>>i&1)for s in(-1,1)for t in range(7))
def close(m):
    old=-1
    while old!=m:
        old=m
        if auth(m&127):m|=128
        if m&256:m|=22
        if m&55==55:m|=256
    return m
known={}
for m in range(256):
    p=m&127;q=(v[reps.index(orb(p))]if p else F(0))+int(bool(m&128)and not auth(p))
    if close(m)in known:assert known[close(m)]==q
    known[close(m)]=q
for i,m in enumerate(data['free_auxiliary_sets']):known[m]=v[17+i]
den=lcm(*(q.denominator for q in v));h=[int(known[close(m)]*den)for m in range(512)]
def mi(a,b,c=0):return h[a|c]+h[b|c]-h[c]-h[a|b|c]
for i in range(9):assert h[511]>=h[511^(1<<i)]
rows=0
for i,j in combinations(range(9),2):
    rest=511^(1<<i)^(1<<j);c=rest
    while True:
        assert mi(1<<i,1<<j,c)>=0;rows+=1
        if not c:break
        c=(c-1)&rest
cl=[m|sum(1<<i for i in range(9)if h[m|1<<i]==h[m])for m in range(512)]
for m in range(512):assert h[cl[m]]==h[m]and cl[cl[m]]==cl[m]
groups=sorted(set(cl));total=zeros=nontrivial=zeros_aux=0
for x,y in combinations(groups,2):
    e=x&y
    assert cl[e]==e
    for a in groups:
        total+=1;d=mi(a,x,y)+mi(a,y,x)
        if d:continue
        zeros+=1;zeros_aux+=bool((x|y|a)&256)
        r=mi(a,x|y,e)
        if r:
            nontrivial+=1
            raise AssertionError(('nontrivial zero Double Markov triple',a,x,y,e,r,den))
assert nontrivial==0
result=dict(source='robust_round5/entropy/exact_all_8.json',stage=1,scale=den,shannon_rows=rows+9,distinct_functional_closures=len(groups),aggregate_triples=total,zero_defect_triples=zeros,zero_defect_triples_involving_U=zeros_aux,nontrivial_zero_defect_triples=nontrivial,exact=True,seconds=time.monotonic()-start)
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
