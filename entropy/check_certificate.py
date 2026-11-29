"""Independent standard-library exact checker, without importing the LP builder."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import re

def check(path):
    data=json.loads(Path(path).read_text(encoding='utf-8'))
    reps=data['representatives']; x=list(map(Fraction,data['primal'])); y=list(map(Fraction,data['dual']))
    def orbit(mask):
        values=[]
        positions=[i for i in range(7) if mask&(1<<i)]
        for shift in range(7):
            values.append(sum(1<<((i+shift)%7) for i in positions))
            values.append(sum(1<<((shift-i)%7) for i in positions))
        return min(values)
    def auth(mask):
        missing=[i for i in range(7) if not mask&(1<<i)]
        return len(missing)<=1 or (len(missing)==2 and (missing[0]-missing[1])%7 in (1,6))
    def affine(mask):
        participants=mask&127
        row=[0]*len(reps)
        if participants:row[reps.index(orbit(participants))]=1
        return row,int(bool(mask&128) and not auth(participants))
    def from_label(label):
        row=[0]*len(reps); constant=0
        if label.startswith('H('):
            i=int(re.fullmatch(r'H\((\d+)\|rest\)',label)[1])
            terms=[(1,255),(-1,255^(1<<i))]
        else:
            match=re.fullmatch(r'I\((\d+);(\d+)\|(\d+)\)',label)
            i,j,k=map(int,match.groups())
            assert not k&((1<<i)|(1<<j))
            terms=[(1,k|1<<i),(1,k|1<<j),(-1,k),(-1,k|1<<i|1<<j)]
        for mult,mask in terms:
            a,b=affine(mask)
            row=[u-mult*v for u,v in zip(row,a)]
            constant+=mult*b
        return row,constant
    assert len(x)==len(reps)==17 and len(y)==len(data['A'])==len(data['b'])==len(data['labels'])
    for a,b,label in zip(data['A'],data['b'],data['labels']):
        assert (a,b)==from_label(label),f'Invalid source inequality {label}'
    assert all(v>=0 for v in x+y)
    h=[]
    for mask in range(256):
        a,b=affine(mask);h.append(sum(Fraction(u)*v for u,v in zip(a,x))+b)
    # Full monotonicity and submodularity, not only orbit representatives.
    for a in range(256):
        for b in range(256):
            assert h[a]+h[b]>=h[a|b]+h[a&b],f'Submodular failure {a},{b}'
            if a&b==a:assert h[a]<=h[b],f'Monotonicity failure {a},{b}'
    assert h[0]==0 and h[128]==1
    for a in range(128):assert h[a|128]-h[a]==int(not auth(a))
    A=data['A'];b=data['b'];c=data['objective']
    assert c==[-1]+[0]*16
    for row,bound in zip(A,b):assert sum(Fraction(a)*v for a,v in zip(row,x))<=bound
    residuals=[sum(Fraction(A[i][j])*y[i] for i in range(len(y)))-c[j] for j in range(len(x))]
    assert all(v>=0 for v in residuals)
    primal=sum(Fraction(a)*v for a,v in zip(c,x));dual=sum(Fraction(a)*v for a,v in zip(b,y))
    assert primal==dual==-Fraction(data['lower_bound'])
    print(f'PASS: exact primal and dual value {-primal}; full 256-set polymatroid; {len(A)} source inequalities; {sum(bool(v) for v in y)} nonzero dual weights.')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('certificate',nargs='?',default=str(Path(__file__).with_name('shannon_certificate.json')))
    check(p.parse_args().certificate)
