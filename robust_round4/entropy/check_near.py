"""Independent rational coefficient audit of affine near-endpoint inequalities."""
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import argparse,json

REPS=[1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127]

def check(path):
    data=json.loads(Path(path).read_text());approx='approx_common' in Path(path).name;free=data['free_auxiliary_sets']
    def auth(p):return any(all(p>>((i+j)%7)&1 for j in range(5)) for i in range(7))
    def close(mask):
        while True:
            old=mask
            if auth(mask&127):mask|=128
            if mask&256:mask|=22
            if (mask&55==55 if approx else(mask&23==23 or mask&54==54)):mask|=256
            if old==mask:return mask
    known={}
    for mask in range(256):
        p=mask&127;row={}
        if p:
            r=min(sum(1<<((t+sign*i)%7) for i in range(7) if p>>i&1) for t in range(7) for sign in(-1,1));row[REPS.index(r)]=1
        known[close(mask)]=row,int(bool(mask&128) and not auth(p))
    assert free==sorted({close(mask) for mask in range(512)}-set(known))
    def h(mask):
        key=close(mask);return known[key] if key in known else({17+free.index(key):F(1)},F(0))
    def expr(terms):
        row=defaultdict(F);constant=F(0)
        for factor,mask in terms:
            a,b=h(mask);constant+=factor*b
            for j,v in a.items():row[j]+=factor*v
        return {j:v for j,v in row.items() if v},constant
    def mi(a,b,c=0):return[(1,a|c),(1,b|c),(-1,a|b|c),(-1,c)]
    for cert in data['certificates']:
        if approx:
            lam=F(cert['lambda']);terms=mi(86,55,256)+[(lam,23|256),(lam,54|256),(-lam,23),(-lam,54)];sign=-1
        else:terms=cert['terms'];sign=cert['sign']
        objective,constant=expr(terms);combined=defaultdict(F);rhs=F(0);capweight=F(0)
        for label,weight in cert['dual']:
            weight=F(weight);assert weight>=0
            if label[0]=='cap':row={0:F(1)};bound=F(3,2);capweight+=weight
            else:
                if label[0]=='H':part=[(-1,511),(1,511^(1<<label[1]))]
                else:
                    _,i,j,c=label;assert 0<=i<j<9 and not c&((1<<i)|(1<<j));part=[(-v,s) for v,s in mi(1<<i,1<<j,c)]
                row,c=expr(part);bound=-c
            for j,v in row.items():combined[j]+=weight*v
            rhs+=weight*bound
        assert all(combined[j]>=sign*objective.get(j,0) for j in range(17+len(free)))
        assert F(cert['intercept'])==sign*rhs+constant and F(cert['epsilon_coefficient'])==sign*capweight
    print(f'PASS:{len(data["certificates"])} exact affine entropy inequalities with correct epsilon coefficients, common={not approx}.')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('path');check(p.parse_args().path)
