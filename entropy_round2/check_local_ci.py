"""Independent standard-library integer/rational checker of local CI LPs."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import lcm
from pathlib import Path
import argparse,json

REPS=[1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127]

def check(path):
    data=json.loads(Path(path).read_text());protos=data['prototypes'];blocks=len(protos)
    x=list(map(F,data['primal']));free=dict(data['free']);n=len(x)
    def rotate(mask):
        r=mask&128
        for offset in [0]+[8+7*j for j in range(blocks)]:
            v=(mask>>offset)&127;r|=(((v<<1)&127)|(v>>6))<<offset
        return r
    pairs=[]
    for j,(a,b) in enumerate(protos):
        assert max(a,b)<1<<(8+7*j)
        for i in range(7):pairs.append((a,b));a=rotate(a);b=rotate(b)
    closure_cache={}
    def canon(mask):
        if mask in closure_cache:return closure_cache[mask]
        initial=mask
        while True:
            old=mask;p=mask&127
            selected=[i for i in range(7) if p>>i&1]
            if any((j-i)%7 not in(1,6) for i,j in combinations(selected,2)):mask|=128
            for j,(a,b) in enumerate(pairs):
                if a&mask==a or b&mask==b:mask|=1<<(8+j)
            if old==mask:break
        orbit=[mask];r=rotate(mask)
        while r!=mask:orbit.append(r);r=rotate(r)
        answer=min(orbit);closure_cache[initial]=answer
        for r in orbit:closure_cache[r]=answer
        return answer
    def base(mask):
        p=mask&127
        row={}
        if p:
            rep=min(sum(1<<((t+sign*i)%7) for i in range(7) if p>>i&1) for t in range(7) for sign in(-1,1))
            row[REPS.index(rep)]=1
        positions=[i for i in range(7) if p>>i&1]
        auth=any((j-i)%7 not in(1,6) for i,j in combinations(positions,2))
        return row,int(bool(mask&128) and not auth)
    known={canon(mask):base(mask) for mask in range(256)}
    def affine(mask):
        key=canon(mask)
        if key in known:return known[key]
        assert key in free,f'Missing entropy coordinate {mask}'
        return {free[key]:1},0
    def terms(label):
        kind=label[0]
        if kind=='H':
            _,full,i=label;assert full>>i&1
            return [(1,full),(-1,full^(1<<i))]
        if kind=='I':
            _,i,j,k=label;assert i!=j and not k&((1<<i)|(1<<j))
            return [(1,k|1<<i),(1,k|1<<j),(-1,k),(-1,k|1<<i|1<<j)]
        assert kind in('CI+','CI-')
        j=label[1];a,b=pairs[j];sign=1 if kind=='CI+' else -1
        return [(sign,a),(sign,b),(-sign,a|b),(-sign,1<<(8+j))]
    combined=defaultdict(F);rhs=F(0)
    for label,weight in data['dual']:
        weight=F(weight);assert weight>=0
        for mult,mask in terms(label):
            row,const=affine(mask)
            for j,v in row.items():combined[j]-=weight*mult*v
            rhs+=weight*mult*const
    if 'fixed_base' not in data:
        assert all(combined[j]>=(-1 if j==0 else 0) for j in range(n))
        assert rhs==-F(data['bound'])==-x[0]
    else:assert x[:17]==list(map(F,data['fixed_base']))
    assert all(v>=0 for v in x)
    scale=lcm(*(v.denominator for v in x));xi=[int(v*scale) for v in x]
    hcache={}
    def h(mask):
        if mask not in hcache:
            row,const=affine(mask);hcache[mask]=sum(v*xi[j] for j,v in row.items())+const*scale
        return hcache[mask]
    count=0
    for pattern in data['patterns']:
        active=list(range(8))+[8+j for j in pattern];assert len(set(active))==len(active)
        full=sum(1<<i for i in active)
        for i in active:assert h(full)>=h(full^(1<<i))
        for i,j in combinations(active,2):
            submasks=[0]
            for v in active:
                if v not in(i,j):submasks += [s|1<<v for s in submasks]
            for k in submasks:
                assert h(k|1<<i)+h(k|1<<j)>=h(k)+h(k|1<<i|1<<j),(i,j,k)
                count+=1
    for j,(a,b) in enumerate(pairs):
        z=1<<(8+j)
        assert h(z)==h(a)+h(b)-h(a|b)
        assert h(a|z)==h(a) and h(b|z)==h(b)
    print(f'PASS exact local CI {"feasible point" if "fixed_base" in data else "optimum"} {x[0]}: {count} local CMIs, {len(pairs)} intersection identities, {len(data["dual"])} dual terms.')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('path');check(p.parse_args().path)
