"""Independent standard-library exact checker for finite-k robust lower bounds.

Checks source Shannon/perfectness substitutions and the two declared finite-k
AE-extension inequalities. Validity of the latter is a cited mathematical
premise, proved separately from this arithmetic audit.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import argparse,json

REPS=[1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127]

def check(path):
    data=json.loads(Path(path).read_text());k=data['k'];assert k>=1
    x=list(map(F,data['primal']));free=data['free_auxiliary_sets'];n=len(x)
    def authorized(mask):return any(all(mask>>((i+j)%7)&1 for j in range(5)) for i in range(7))
    def close(mask):
        while True:
            previous=mask
            if authorized(mask&127):mask|=128
            if mask&256:mask|=22
            if mask&55==55:mask|=256
            if previous==mask:return mask
    known={}
    for mask in range(256):
        p=mask&127;row={}
        if p:
            representative=min(sum(1<<((t+sign*i)%7) for i in range(7) if p>>i&1) for t in range(7) for sign in(-1,1))
            row[REPS.index(representative)]=1
        item=row,int(bool(mask&128) and not authorized(p));key=close(mask)
        if key in known:assert known[key]==item
        known[key]=item
    assert free==sorted({close(mask) for mask in range(512)}-set(known))
    def h(mask):
        key=close(mask)
        return known[key] if key in known else ({17+free.index(key):F(1)},F(0))
    def expr(terms):
        row=defaultdict(F);constant=F(0)
        for mult,mask in terms:
            a,b=h(mask);constant+=mult*b
            for j,v in a.items():row[j]+=mult*v
        return {j:v for j,v in row.items() if v},constant
    def mutual(a,b,c=0):return [(1,a|c),(1,b|c),(-1,a|b|c),(-1,c)]
    screen=mutual(86,55,256)
    leak=[(1,256|23),(-1,23),(1,256|54),(-1,54)]
    defect=mutual(86,23,54)+mutual(86,54,23)
    joint=mutual(23,54)
    if data.get('conditioned'):joint+=[(-1,22)]
    def source(label):
        kind=label[0]
        if kind=='H':
            _,i=label;assert 0<=i<9;terms=[(-1,511),(1,511^(1<<i))]
        elif kind=='I':
            _,i,j,c=label;assert 0<=i<j<9 and not c&((1<<i)|(1<<j))
            terms=[(-v,s) for v,s in mutual(1<<i,1<<j,c)]
        else:
            assert label[1]==k
            if kind=='extension_leak':terms=leak+[((1-k)*v,s) for v,s in defect]
            elif kind=='extension_combined':
                lam=F(label[2]);assert lam==F(data['lambda']) and data['combined'];coefficient=1+(1+lam)*F(k-1,2)
                if data.get('sharpened'):coefficient=1+lam*F(k-1,2)
                terms=screen+[(lam*v,s) for v,s in leak]+[(-coefficient*v,s) for v,s in defect]+[(-F(v,k),s) for v,s in joint]
            else:
                assert kind=='extension_screen';terms=screen+[(-k*v,s) for v,s in defect]+[(-F(v,k),s) for v,s in joint]
        row,const=expr(terms);return row,-const
    # Verify every elementary9-variable Shannon inequality, not just dual rows.
    assert len(x)==17+len(free) and all(v>=0 for v in x)
    entropy=[]
    for mask in range(512):
        row,c=h(mask);entropy.append(sum(v*x[j] for j,v in row.items())+c)
    for i in range(9):assert entropy[511]>=entropy[511^(1<<i)]
    for i,j in combinations(range(9),2):
        rest=511^(1<<i)^(1<<j);c=rest
        while True:
            assert entropy[c|1<<i]+entropy[c|1<<j]>=entropy[c]+entropy[c|1<<i|1<<j]
            if c==0:break
            c=(c-1)&rest
    extension_labels=[['extension_combined',k,data['lambda']]] if data.get('combined') else [['extension_leak',k],['extension_screen',k]]
    for label in extension_labels:
        row,bound=source(label);assert sum(v*x[j] for j,v in row.items())<=bound
    # Independently sum all exact dual coefficients.
    combined=defaultdict(F);bound=F(0)
    for label,mult in data['dual']:
        mult=F(mult);assert mult>=0;row,rhs=source(label)
        for j,v in row.items():combined[j]+=mult*v
        bound+=mult*rhs
    assert all(combined[j]>=(-1 if j==0 else 0) for j in range(n))
    assert bound==-x[0]==-F(data['bound'])
    print(f'PASS exact finite-k{k} lower bound {x[0]} = {float(x[0]):.12f};{len(data["dual"])} source terms; all9-variable elemental inequalities.')
    return x[0]

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('path');check(p.parse_args().path)
