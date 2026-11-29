"""Independent exact audit of an endpoint Double-Markov contradiction.

Imports no entropy builder, solver, or closure code. Conditional Double Markov
is valid for actual distributions with the explicitly checked zero premises.
This checker cannot certify a uniform information-ratio gap above 3/2.
"""
from fractions import Fraction as F
from collections import defaultdict
from pathlib import Path
import json,sys

EXC={43,45,53,85,86,90,106}

def authorized(m):
    absent={i for i in range(7) if not m&(1<<i)}
    return len(absent)<2 or len(absent)==2 and any(absent=={i,(i+1)%7} for i in range(7))

def base(m):
    p=m&127;k=p.bit_count();offset=F(0);a={}
    if p in EXC:a[0]=F(1)
    elif k<=4:offset=F(3*k,2)
    elif k==5:offset=F(15,2) if authorized(p) else F(7)
    else:offset=F(8)
    if m&128 and not authorized(p):offset+=1
    return a,offset

def main(path):
    data=json.loads(Path(path).read_text());q=7*data['families'];n=8+q
    triples=data['triples'];free=dict(data['free']);assert len(triples)==q
    def rotate(m):
        out=m&128
        for first in [0]+[8+7*f for f in range(data['families'])]:
            for j in range(7):
                if m&(1<<(first+j)):out|=1<<(first+(j+1)%7)
        return out
    for f in range(data['families']):
        for j in range(7):assert tuple(map(rotate,triples[7*f+j]))==tuple(triples[7*f+(j+1)%7])
    def expression(terms,which):
        total=defaultdict(F);rhs=F(0)
        for coeff,m in terms:
            a,b=which(m);rhs+=coeff*b
            for j,v in a.items():total[j]+=coeff*v
        return {j:v for j,v in total.items() if v},rhs
    for b,c,a,e in triples:
        assert b&c==e and b|c|a<256
        for k,l in ((b,c),(c,b)):
            assert expression([(1,a|k),(1,k|l),(-1,k),(-1,a|k|l)],base)==({},0)
    cache={}
    def close(m):
        if m in cache:return cache[m]
        original=m
        while True:
            before=m;p=m&255
            # Infer functional dependencies from exact affine entropy equality.
            for i in range(8):
                if base(p|1<<i)==base(p):m|=1<<i
            for j,(b,c,a,e) in enumerate(triples):
                u=1<<(8+j)
                if m&u:m|=e
                if m&b==b or m&c==c:m|=u
            if m==before:break
        candidates=[];r=m
        for _ in range(7):candidates.append(r);r=rotate(r)
        assert r==m
        out=min(candidates)
        for r in candidates:cache[r]=out
        cache[original]=out
        return out
    known={}
    for m in range(256):
        k=close(m);v=base(m)
        if k in known:assert known[k]==v
        known[k]=v
    assert all(k==close(k) for k in free)
    assert len(set(free.values()))==len(free) and set(free.values())==set(range(1,len(free)+1))
    assert not (known.keys()&free.keys())
    def h(m):
        assert 0<=m<1<<n
        k=close(m)
        return known[k] if k in known else ({free[k]:F(1)},F(0))
    result=defaultdict(F);bound=F(0)
    for label,value in data['dual']:
        value=F(value);assert value>=0
        kind=label[0]
        if kind=='t_upper':a,b={0:F(1)},F(data['t_bounds'][1])
        elif kind=='t_lower':a,b={0:F(-1)},-F(data['t_bounds'][0])
        else:
            if kind=='H':
                _,full,i=label;assert full&(1<<i)
                terms=[(1,full),(-1,full^(1<<i))]
            elif kind=='I':
                _,i,j,k=label;assert 0<=i<j<n and not k&((1<<i)|(1<<j))
                terms=[(1,k|1<<i),(1,k|1<<j),(-1,k),(-1,k|1<<i|1<<j)]
            else:
                assert kind in ('DM+','DM-');_,j=label;b,c,a,e=triples[j];u=1<<(8+j)
                sign=1 if kind=='DM+' else -1
                terms=[(sign,a|u),(sign,b|c|u),(-sign,u),(-sign,a|b|c|u)]
            a,b=expression(terms,h);a={j:-v for j,v in a.items()}
        for j,v in a.items():result[j]+=value*v
        bound+=value*b
    assert all(v>=0 for v in result.values()) and bound<0,(dict(result),bound)
    # Bounds must cover the whole interval still allowed for actual symmetric schemes.
    assert F(data['t_bounds'][0])<=F(23,4) and F(data['t_bounds'][1])>=F(47,8)
    print(f'PASS: {len(data["dual"])} exact source terms give nonnegative left side <= {bound}.')
    print('This excludes finite attainment at 3/2, subject to the stated endpoint and Double-Markov premises; it does not separate the infimum.')

def unrotated_audit(path):
    """Check the stronger asymmetric identity, using only one auxiliary at a time."""
    data=json.loads(Path(path).read_text());exc=[43,45,53,85,86,90,106]
    def original(m):
        p=m&127
        if p in EXC:return {('h',p):F(1)},F(int(bool(m&128) and not authorized(p)))
        return base(m)
    def turn(m,t):
        return (m&128)|sum(1<<((i+t)%7) for i in range(7) if m&(1<<i))
    total=defaultdict(F);constant=F(0)
    for shift in range(7):
        b,c,a,e=[turn(m,shift) for m in (23,54,86,22)]
        def expr(terms):
            coefficients=defaultdict(F);offset=F(0)
            for factor,m in terms:
                has_u=bool(m&256);p=m&255
                if has_u:p|=e
                while True:
                    old=p
                    for i in range(8):
                        if original(p|1<<i)==original(p):p|=1<<i
                    if old==p:break
                if has_u and p&b!=b and p&c!=c:row,bb={('u',p):F(1)},F(0)
                else:row,bb=original(p)
                offset+=factor*bb
                for j,v in row.items():coefficients[j]+=factor*v
            return {j:v for j,v in coefficients.items() if v},offset
        # Independently audit the two original-variable Double-Markov premises.
        for k,l in ((b,c),(c,b)):
            rr,bb=expr([(1,a|k),(1,k|l),(-1,k),(-1,a|k|l)])
            assert not rr and bb==0
        coefficients=defaultdict(F);rhs=F(0)
        for label,weight in data['dual']:
            weight=F(weight)
            if label[0]=='I':
                _,i,j,k=label
                ii=(i+shift)%7 if i<7 else i;jj=(j+shift)%7 if j<7 else j
                kk=turn(k&255,shift)|(k&256)
                terms=[(1,kk|1<<ii),(1,kk|1<<jj),(-1,kk),(-1,kk|1<<ii|1<<jj)]
            else:
                assert label==['DM-',0]
                terms=[(-1,a|256),(-1,b|c|256),(1,256),(1,a|b|c|256)]
            rr,bb=expr(terms);rhs+=weight*bb
            for v,x in rr.items():coefficients[v]+=weight*x
        coefficients={v:x for v,x in coefficients.items() if x}
        expected={('h',turn(90,shift)):F(2),('h',turn(86,shift)):F(-2)}
        assert coefficients==expected and rhs==-1,(shift,coefficients,rhs)
        for v,x in coefficients.items():total[v]+=x
        constant+=rhs
    assert not any(total.values()) and constant==-7
    print('PASS: no symmetry or joint auxiliary assumptions: seven separate rotated identities sum nonnegative CMIs to -7.')

if __name__=='__main__':
    main(sys.argv[1])
    unrotated_audit(sys.argv[1])
