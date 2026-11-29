"""Independent standard-library exact audit of joint/iterated AK witnesses."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import lcm
from pathlib import Path
import argparse,json

REPS=[1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127]

def check(path):
    data=json.loads(Path(path).read_text());assert data['status']==0 and data['exact']
    pairs=data['pairs'];x=list(map(F,data['primal']));free=dict(data['free']);cache={}
    def auth(s):
        missing=[i for i in range(7) if not s>>i&1]
        return len(missing)<2 or len(missing)==2 and (missing[0]-missing[1])%7 in(1,6)
    blocks=len(pairs)//7
    def rotate(mask):
        offsets=[0]+[8+7*j for j in range(blocks)];rotating=sum(127<<j for j in offsets);out=mask&~rotating
        for offset in offsets:
            v=(mask>>offset)&127;out|=(((v<<1)&127)|(v>>6))<<offset
        return out
    if data['cyclic']:
        assert len(pairs)%7 in(0,1)
        for block in range(blocks):
            for j in range(7):assert tuple(rotate(v) for v in pairs[7*block+j])==tuple(pairs[7*block+(j+1)%7])
        if len(pairs)%7:assert all(rotate(v)==v for v in pairs[-1])
    def closed(mask):
        if mask in cache:return cache[mask]
        initial=mask
        while True:
            old=mask
            if auth(mask&127):mask|=128
            for j,(a,b) in enumerate(pairs):
                if mask&a==a:mask|=1<<(8+j)
            if old==mask:break
        orbit=[mask]
        if data['cyclic']:
            r=rotate(mask)
            while r!=mask:orbit.append(r);r=rotate(r)
        key=min(orbit)
        for s in orbit:cache[s]=key
        cache[initial]=key;return key
    def base(mask):
        p=mask&127;row={}
        if p:
            rep=min(sum(1<<((t+sign*i)%7) for i in range(7) if p>>i&1) for t in range(7) for sign in(-1,1))
            row[REPS.index(rep)]=1
        return row,int(bool(mask&128) and not auth(p))
    known={}
    for mask in range(256):
        key=closed(mask);value=base(mask)
        if key in known:assert known[key]==value
        known[key]=value
    def affine(mask):
        key=closed(mask)
        if key in known:return known[key]
        assert key in free,f'Missing entropy coordinate{mask}'
        return {free[key]:1},0
    if not data['free_base']:
        source=Path(__file__).resolve().parents[1]/'entropy/shannon_certificate.json'
        assert data['primal'][:17]==json.loads(source.read_text())['primal']
    assert all(v>=0 for v in x)
    scale=lcm(*(v.denominator for v in x));values=[int(v*scale) for v in x];hcache={}
    def h(mask):
        if mask not in hcache:
            a,b=affine(mask);hcache[mask]=sum(v*values[j] for j,v in a.items())+b*scale
        return hcache[mask]
    count=0
    for pattern in data['patterns']:
        active=list(range(8))+[8+j for j in pattern];assert len(set(active))==len(active)
        full=sum(1<<i for i in active)
        for i in active:assert h(full)>=h(full^(1<<i))
        for i,j in combinations(active,2):
            subsets=[0]
            for v in active:
                if v not in(i,j):subsets += [s|1<<v for s in subsets]
            for k in subsets:
                assert h(k|1<<i)+h(k|1<<j)>=h(k)+h(k|1<<i|1<<j),(i,j,k)
                count+=1
    akcount=0
    for j,(a,b) in enumerate(pairs):
        assert max(a,b)<1<<(8+j);z=1<<(8+j)
        assert h(a|z)==h(a)
        subset=a
        while True:
            assert h(subset|z)-h(z)==h(subset|b)-h(b),(j,subset)
            akcount+=1
            if subset==0:break
            subset=(subset-1)&a
    if data['free_base']:
        combined=defaultdict(F);rhs=F(0)
        for label,weight in data['dual']:
            weight=F(weight);assert weight>=0
            if label[0]=='H':
                _,full,i=label;terms=[(1,full),(-1,full^(1<<i))]
            elif label[0]=='I':
                _,i,j,k=label;assert i!=j and not k&((1<<i)|(1<<j))
                terms=[(1,k|1<<i),(1,k|1<<j),(-1,k),(-1,k|1<<i|1<<j)]
            else:
                kind,j,s=label;a,b=pairs[j];assert s&a==s and kind in('AK+','AK-')
                sign=1 if kind=='AK+' else -1;z=1<<(8+j)
                terms=[(sign,s|z),(-sign,z),(-sign,s|b),(sign,b)]
            for mult,mask in terms:
                a,b=affine(mask);rhs+=weight*mult*b
                for j,v in a.items():combined[j]-=weight*mult*v
        assert all(combined[j]>=(-1 if j==0 else 0) for j in range(len(x)))
        assert rhs==-x[0]
    print(f'PASS: exact jointAK point ratio{x[0]}, {count} CMIs, {akcount} subset identities, {len(pairs)} deterministic auxiliary conditions.')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('path');check(p.parse_args().path)
