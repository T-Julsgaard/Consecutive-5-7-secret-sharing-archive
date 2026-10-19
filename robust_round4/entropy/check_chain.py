"""Independent exact arithmetic audit of local AE time-chain certificates."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import argparse,json

REPS=[1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127]

def check(path):
    data=json.loads(Path(path).read_text());stages=data['stages'];local=data['local_auxiliary_coordinates'];free=data['free_auxiliary_sets']
    x=list(map(F,data['primal']));assert len(x)==17+local*stages and local==len(free)
    def auth(p):return any(all(p>>((i+j)%7)&1 for j in range(5)) for i in range(7))
    def close(mask):
        while True:
            old=mask
            if auth(mask&127):mask|=128
            if mask&256:mask|=22
            if mask&55==55:mask|=256
            if old==mask:return mask
    known={}
    for mask in range(256):
        p=mask&127;row={}
        if p:
            r=min(sum(1<<((t+sign*i)%7) for i in range(7) if p>>i&1) for t in range(7) for sign in(-1,1))
            row[REPS.index(r)]=1
        val=row,int(bool(mask&128) and not auth(p));key=close(mask)
        if key in known:assert known[key]==val
        known[key]=val
    assert free==sorted({close(mask) for mask in range(512)}-set(known))
    def h(mask,stage):
        if stage==0:
            if mask&256:mask=(mask&255)|22
            assert mask<256
        key=close(mask)
        if key in known:return known[key]
        assert stage>0
        return {17+(stage-1)*local+free.index(key):F(1)},F(0)
    def expr(terms,stage):
        row=defaultdict(F);constant=F(0)
        for factor,mask in terms:
            a,b=h(mask,stage);constant+=factor*b
            for j,v in a.items():row[j]+=factor*v
        return {j:v for j,v in row.items() if v},constant
    def mi(a,b,c=0):return[(1,a|c),(1,b|c),(-1,a|b|c),(-1,c)]
    def source(label):
        stage,kind,*rest=label;assert 1<=stage<=stages
        if kind=='H':
            i=rest[0];return expr([(-1,511),(1,511^(1<<i))],stage)
        if kind=='I':
            i,j,c=rest;assert 0<=i<j<9 and not c&((1<<i)|(1<<j))
            return expr([(-v,s) for v,s in mi(1<<i,1<<j,c)],stage)
        if kind=='leak':
            other,given=rest;assert (other,given) in[(23,54),(54,23)]
            return expr([(1,256|given),(-1,given)]+[(-stage*v,s) for v,s in mi(86,other,given)],stage)
        assert kind in('recurrence+','recurrence-')
        a,c=expr(mi(23,54,256),stage);b,d=expr(mi(23,54,86|256),stage-1)
        for j,v in b.items():a[j]=a.get(j,F(0))-v
        factor=1 if kind=='recurrence+' else -1
        return {j:factor*v for j,v in a.items() if v},factor*(c-d)
    assert all(v>=0 for v in x)
    def val(mask,stage):
        a,b=h(mask,stage);return sum(v*x[j] for j,v in a.items())+b
    for stage in range(1,stages+1):
        ent=[val(mask,stage) for mask in range(512)]
        for i in range(9):assert ent[511]>=ent[511^(1<<i)]
        for i,j in combinations(range(9),2):
            rest=511^(1<<i)^(1<<j);c=rest
            while True:
                assert ent[c|1<<i]+ent[c|1<<j]>=ent[c]+ent[c|1<<i|1<<j]
                if c==0:break
                c=(c-1)&rest
        for label in[[stage,'leak',23,54],[stage,'leak',54,23],[stage,'recurrence+'],[stage,'recurrence-']]:
            a,b=source(label);assert sum(v*x[j] for j,v in a.items())+b<=0
    combined=defaultdict(F);bound=F(0)
    for label,weight in data['dual']:
        weight=F(weight);assert weight>=0;a,b=source(label)
        for j,v in a.items():combined[j]+=weight*v
        bound-=weight*b
    assert all(combined[j]>=(-1 if j==0 else 0) for j in range(len(x)))
    assert bound==-x[0]==-F(data['bound'])
    print(f'PASS exact {stages}-stage local AE chain lower bound {x[0]};{len(data["dual"])} rational source weights.')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('path');check(p.parse_args().path)
