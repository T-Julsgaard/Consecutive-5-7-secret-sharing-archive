"""Independent integer check of saved recursive robust-extension witnesses.

Reconstructs the source profile without importing generator code, checks every
elemental ten-variable inequality and the k=4,lambda=1 extension inequality.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
import json,runpy,time
ROOT=Path(__file__).resolve().parents[2]
# This sibling checker independently reconstructs and checks the source data.
source=runpy.run_path(str(Path(__file__).with_name('check_recursive_dm.py')))
h=source['h'];cl=source['cl'];groups=source['groups'];scale=source['den'];mi=source['mi']
data=json.loads(Path(__file__).with_name('recursive_robust_broad.json').read_text())
seen=set();started=time.monotonic()
for rec in data['records']:
    assert rec['status']==0 and rec['exact']
    x,y,a,e=rec['x'],rec['y'],rec['a'],rec['e'];assert e==cl[x]&cl[y]
    xy=x|y
    def close(m):
        old=-1
        while old!=m:
            old=m;m=(m&512)|cl[m&511]
            if m&512:m|=e
            if m&xy==xy:m|=512
        return m
    known={close(m):h[m]*rec['denominator']for m in range(512)}
    free=sorted(set(close(m)for m in range(1024))-set(known));assert free==rec['free']
    for m,v in zip(free,rec['numerators']):known[m]=v
    v=[known[close(m)]for m in range(1024)];den=rec['denominator']
    assert all(z>=0 for z in v)
    for i in range(10):assert v[1023]>=v[1023^(1<<i)]
    for i,j in combinations(range(10),2):
        z=rest=1023^(1<<i)^(1<<j)
        while True:
            assert v[z|1<<i]+v[z|1<<j]>=v[z]+v[z|1<<i|1<<j]
            if not z:break
            z=(z-1)&rest
    defect=mi(a,x,y)+mi(a,y,x);jv=mi(x,y,e)
    lhs=v[a|512]+v[x|y|512]-v[512]-v[a|x|y|512]+v[x|512]-v[x]+v[y|512]-v[y]
    assert 4*lhs<=den*(10*defect+jv)
    assert v[512|xy]==v[xy]and v[512|e]==v[512]
    seen.add((x,y,a))
expected=set()
for x,y in combinations(groups,2):
    e=x&y;jv=mi(x,y,e)
    if x&y in(x,y)or jv==0:continue
    for a in groups:
        if not(a|x|y)&256:continue
        d=mi(a,x,y)+mi(a,y,x)
        if 0<d<=16 and 3*d<=jv and mi(a,x|y,e)>0:expected.add((x,y,a))
assert seen==expected
print('PASS recursive robust extensions:',len(seen),'complete specified cases, full elemental Shannon and rational source row; seconds',round(time.monotonic()-started,2))
