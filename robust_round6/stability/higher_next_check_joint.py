"""Independent exact primal/ZY audit and aggregate DM separation after reoptimization.

Standard library only; imports no search, generator, or project entropy code.
"""
from pathlib import Path
from fractions import Fraction as F
from math import lcm
from itertools import combinations
from collections import defaultdict
import json,time
ROOT=Path(__file__).resolve().parents[2]
start=time.monotonic();path=ROOT/'robust_round6/root/joint_zy_4.json';data=json.loads(path.read_text())
v=list(map(F,data['primal']));stages=data['stages'];n=8+stages;full=(1<<n)-1;allw=full^255
reps=[1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127]
def auth(m):return any(all(m>>(s+i)%7&1 for i in range(5))for s in range(7))
def orb(m):return min(sum(1<<((s*i+t)%7)for i in range(7)if m>>i&1)for s in(-1,1)for t in range(7))
def close(m):
    old=-1
    while old!=m:
        old=m
        if auth(m&127):m|=128
        if m&allw:m|=22
        if m&55==55:m|=allw
    return m
known={}
for m in range(256):
    p=m&127;q=(v[reps.index(orb(p))]if p else F(0))+int(bool(m&128)and not auth(p))
    if close(m)in known:assert known[close(m)]==q
    known[close(m)]=q
free=sorted(set(close(m)for m in range(full+1))-set(known));assert free==data['free_auxiliary_sets']
for i,m in enumerate(free):known[m]=v[17+i]
scale=lcm(*(q.denominator for q in v));h=[int(known[close(m)]*scale)for m in range(full+1)]
def mi(a,b,c=0):return h[a|c]+h[b|c]-h[c]-h[a|b|c]
def zy(a,b,c,d,z=0):return 2*mi(a,b,c|z)+mi(a,b,d|z)+mi(c,d,z)-mi(a,b,z)+mi(a,c,b|z)+mi(b,c,a|z)
def terms_mi(a,b,c=0):return[(1,a|c),(1,b|c),(-1,c),(-1,a|b|c)]
def normalize(terms):
    out=defaultdict(int)
    for c,m in terms:out[m]+=c
    return {m:c for m,c in out.items()if c}
assert all(q>=0 for q in h)
shannon=n
for i in range(n):assert h[full]>=h[full^(1<<i)]
for i,j in combinations(range(n),2):
    c=rest=full^(1<<i)^(1<<j)
    while True:
        assert mi(1<<i,1<<j,c)>=0;shannon+=1
        if not c:break
        c=(c-1)&rest
recurrences=0
for i in range(1,stages+1):
    u=1<<(7+i);previous=22 if i==1 else 1<<(6+i)
    assert h[u|23]-h[23]<=i*mi(86,54,23)
    assert h[u|54]-h[54]<=i*mi(86,23,54)
    assert mi(23,54,u)==mi(23,54,86|previous)
    for t in range(56):
        if t&55!=t:continue
        assert h[t|u]==h[t|86|previous]-h[119]+h[55];recurrences+=1
for rec in data['additional_inequalities']:
    kind,a,b,c,d=rec['label'];assert kind=='ZY'
    terms=[]
    for weight,p,q,r in[(2,a,b,c),(1,a,b,d),(1,c,d,0),(-1,a,b,0),(1,a,c,b),(1,b,c,a)]:terms +=[(weight*coef,mask)for coef,mask in terms_mi(p,q,r)]
    assert normalize(terms)==normalize(rec['terms'])
    assert zy(a,b,c,d)>=0
assert F(h[1],scale)==F(50,33)
print('PASS exact primal',shannon,'elemental rows',recurrences,'recurrences',len(data['additional_inequalities']),'valid ZY rows',flush=True)
atomic=0;atomic_negative=[]
for p,q in combinations([1<<i for i in range(n)],2):
    for r in [1<<i for i in range(n)if not(p|q)>>i&1]:
        for s in [1<<i for i in range(n)if not(p|q|r)>>i&1]:
            z=rest=full^(p|q|r|s)
            while True:
                value=zy(p,q,r,s,z);atomic+=1
                if value<0:atomic_negative.append(dict(groups=[p,q,r,s,z],slack=str(F(value,scale))))
                if not z:break
                z=(z-1)&rest
print('Atomic conditioned ZY',atomic,'negative',len(atomic_negative),'seconds',round(time.monotonic()-start,2),flush=True)
cl=[m|sum(1<<i for i in range(n)if h[m|1<<i]==h[m])for m in range(full+1)];groups=sorted(set(cl));nontrivial=[];zeros=tests=0;cuts=[]
for x,y in combinations(groups,2):
    e=x&y
    for a in groups:
        tests+=1;defect=mi(a,x,y)+mi(a,y,x)
        if defect:continue
        zeros+=1;residual=mi(a,x|y,e)
        if residual<=0:continue
        nontrivial.append(dict(x=x,y=y,a=a,E=e,residual=str(F(residual,scale))))
        for p,q,r in[(x,y,a),(a,y,x),(a,x,y)]:
            for s in groups:
                ing=mi(p,q,r)+mi(p,q,s)+mi(r,s)-mi(p,q)
                if ing>=0:continue
                value=zy(p,q,r,s)
                if value<0:cuts.append(dict(kind='ZY',groups=[p,q,r,s],slack=str(F(value,scale))))
out=dict(source=str(path.relative_to(ROOT)),scale=scale,exact_primal=True,shannon_rows=shannon,exact_recurrences=recurrences,declared_valid_ZY=len(data['additional_inequalities']),conditioned_atomic_tests=atomic,conditioned_atomic_negative=atomic_negative,closed_groups=len(groups),aggregate_DM_triples=tests,zero_defects=zeros,nontrivial=nontrivial,cuts=cuts,seconds=time.monotonic()-start)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print('DONE groups',len(groups),'DMtriples',tests,'zero',zeros,'nontrivial',len(nontrivial),'cuts',len(cuts),'seconds',round(out['seconds'],2));print(cuts[:8])
