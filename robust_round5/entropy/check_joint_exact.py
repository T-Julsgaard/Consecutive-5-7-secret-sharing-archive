"""Standard-library exact audit of joint exact-entropy time-chain LPs.

Adapted from the independently implemented round4 joint checker.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import argparse,json

REPS=[1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127]

def check(path):
    data=json.loads(Path(path).read_text());chain='stages' in data
    stages=data['stages'] if chain else len(data['families']);total=8+stages;full=(1<<total)-1
    families=[[22,23,54,86]]*stages if chain else data['families']
    if not chain:
        assert len(data['shifts'])==stages
        for shift,family in zip(data['shifts'],families):
            assert family==[sum(1<<((i+shift)%7) for i in range(7) if s>>i&1) for s in(22,23,54,86)]
    x=list(map(F,data['primal']));free=data['free_auxiliary_sets']
    def auth(p):return any(all(p>>((i+j)%7)&1 for j in range(5)) for i in range(7))
    def close(mask):
        while True:
            old=mask
            if auth(mask&127):mask|=128
            for j,(e,b,c,a) in enumerate(families):
                if mask&(1<<(8+j)):mask|=e
                if mask&(b|c)==b|c:mask|=1<<(8+j)
            if data.get('stationary'):
                pair=(1<<(7+stages))|(1<<(6+stages))
                if mask&pair:mask|=pair
            if old==mask:return mask
    known={}
    for mask in range(256):
        p=mask&127;row={}
        if p:
            r=min(sum(1<<((t+sign*i)%7) for i in range(7) if p>>i&1) for t in range(7) for sign in(-1,1))
            row[REPS.index(r)]=1
        item=row,int(bool(mask&128) and not auth(p));key=close(mask)
        if key in known:assert known[key]==item
        known[key]=item
    assert free==sorted({close(mask) for mask in range(full+1)}-set(known))
    def h(mask):
        key=close(mask);return known[key] if key in known else({17+free.index(key):F(1)},F(0))
    def expr(terms):
        row=defaultdict(F);c=F(0)
        for factor,mask in terms:
            a,b=h(mask);c+=factor*b
            for j,v in a.items():row[j]+=factor*v
        return {j:v for j,v in row.items() if v},c
    def mi(a,b,c=0):return[(1,a|c),(1,b|c),(-1,a|b|c),(-1,c)]
    def source(label):
        kind=label[0]
        if kind=='H':return expr([(-1,full),(1,full^(1<<label[1]))])
        if kind=='I':
            _,i,j,c=label;assert 0<=i<j<total and not c&((1<<i)|(1<<j))
            return expr([(-v,s) for v,s in mi(1<<i,1<<j,c)])
        if kind=='leak':
            _,stage,other,given=label;assert chain and 1<=stage<=stages and (other,given) in[(23,54),(54,23)]
            return expr([(1,(1<<(7+stage))|given),(-1,given)]+[(-stage*v,s) for v,s in mi(86,other,given)])
        if kind in('recurrence+','recurrence-'):
            stage=label[1];assert chain and 1<=stage<=stages
            u=1<<(7+stage);previous=22 if stage==1 else 1<<(6+stage);sign=1 if kind=='recurrence+' else -1
            return expr([(sign*v,s) for v,s in mi(23,54,u)]+[(-sign*v,s) for v,s in mi(23,54,86|previous)])
        if kind in('exact+','exact-'):
            _,stage,t=label;assert chain and 1<=stage<=stages and t&55==t
            u=1<<(7+stage);previous=22 if stage==1 else 1<<(6+stage);sign=1 if kind=='exact+' else -1
            return expr([(sign,t|u),(-sign,t|86|previous),(sign,119),(-sign,55)])
        assert kind=='combined' and not chain
        _,j,k=label;assert k==data['k'];e,b,c,a=families[j];u=1<<(8+j);coefficient=F(k+1,2)
        return expr(mi(a,b|c,u)+[(1,b|u),(-1,b),(1,c|u),(-1,c)]+[(-coefficient*v,s) for v,s in mi(a,b,c)+mi(a,c,b)]+[(-F(v,k),s) for v,s in mi(b,c,e)])
    assert all(v>=0 for v in x)
    values=[]
    for mask in range(full+1):
        a,b=h(mask);values.append(sum(v*x[j] for j,v in a.items())+b)
    for i in range(total):assert values[full]>=values[full^(1<<i)]
    if data.get('stationary'):
        a,b=1<<(7+stages),1<<(6+stages)
        assert values[a|b]==values[a]==values[b]
    for i,j in combinations(range(total),2):
        rest=full^(1<<i)^(1<<j);c=rest
        while True:
            assert values[c|1<<i]+values[c|1<<j]>=values[c]+values[c|1<<i|1<<j]
            if c==0:break
            c=(c-1)&rest
    extras=[]
    if chain:
        for stage in range(1,stages+1):
            extras +=[['leak',stage,23,54],['leak',stage,54,23],['recurrence+',stage],['recurrence-',stage]]
            extras +=[[kind,stage,t] for t in range(128) if t&55==t for kind in('exact+','exact-')]
    else:extras=[['combined',j,data['k']] for j in range(stages)]
    for label in extras:
        a,b=source(label);assert sum(v*x[j] for j,v in a.items())+b<=0
    combined=defaultdict(F);bound=F(0)
    for label,weight in data['dual']:
        weight=F(weight);assert weight>=0;a,b=source(label)
        for j,v in a.items():combined[j]+=weight*v
        bound-=weight*b
    assert all(combined[j]>=(-1 if j==0 else 0) for j in range(len(x)))
    assert bound==-x[0]==-F(data['bound'])
    print(f'PASS exact full joint {"chain" if chain else "rotation"} lower bound{x[0]}, {stages}auxiliaries,{len(data["dual"])} rational weights.')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('path');check(p.parse_args().path)
