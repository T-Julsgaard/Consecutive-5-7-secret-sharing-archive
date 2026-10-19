"""Standard-library audit; imports neither search code nor a numerical solver."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import json,sys

ORBIT=[1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127]

def check(path):
    d=json.loads(Path(path).read_text());m=d['stages'];free=d['free_auxiliary_sets'];local=len(free);p=list(map(Q,d['primal']))
    assert len(p)==17+m*local and all(x>=0 for x in p)
    def auth(a):return any(all(a>>(j+i)%7&1 for j in range(5)) for i in range(7))
    def close(a):
        while True:
            b=a
            if auth(a&127):a|=128
            if a&256:a|=22
            if a&55==55:a|=256
            if b==a:return a
    known={}
    for a in range(256):
        b=a&127;r={}
        if b:
            canonical=min(sum(1<<((s+t*i)%7) for i in range(7) if b>>i&1) for s in range(7) for t in(-1,1))
            r[ORBIT.index(canonical)]=Q(1)
        value=r,Q(bool(a&128) and not auth(b));key=close(a)
        if key in known:assert known[key]==value
        known[key]=value
    assert free==sorted({close(a) for a in range(512)}-set(known))
    def entropy(a,i):
        if i==0 and a&256:a=(a&255)|22
        key=close(a)
        if key in known:return known[key]
        assert i>0
        return {17+(i-1)*local+free.index(key):Q(1)},Q(0)
    def expr(terms,i):
        r=defaultdict(Q);c=Q(0)
        for v,a in terms:
            row,b=entropy(a,i);c+=v*b
            for j,x in row.items():r[j]+=v*x
        return {j:x for j,x in r.items() if x},c
    def val(a,i):
        r,c=entropy(a,i);return sum(x*p[j] for j,x in r.items())+c
    contexts=[0,23,54,55] if d['mode']=='four' else [a for a in range(128) if a&55==a]
    def source(label):
        i,kind,*extra=label;assert 1<=i<=m
        if kind=='H':
            j=extra[0];assert 0<=j<9
            return expr([(-1,511),(1,511^(1<<j))],i)
        if kind=='I':
            j,k,c=extra;assert 0<=j<k<9 and not c&((1<<j)|(1<<k))
            return expr([(-1,c|1<<j),(-1,c|1<<k),(1,c),(1,c|1<<j|1<<k)],i)
        if kind in('fixed+','fixed-'):
            assert d['stationary'] and i==m and extra[0] in free
            r,c=expr([(1,extra[0])],i);s,b=expr([(-1,extra[0])],i-1)
            for j,v in s.items():r[j]=r.get(j,Q(0))+v
            factor=1 if kind=='fixed+' else -1
            return {j:factor*v for j,v in r.items() if v},factor*(c+b)
        assert kind in('exact+','exact-') and extra[0] in contexts
        t=extra[0];r,c=expr([(1,t|256)],i);s,b=expr([(-1,t|86|256),(1,86|55),(-1,55)],i-1)
        for j,v in s.items():r[j]=r.get(j,Q(0))+v
        factor=1 if kind=='exact+' else -1
        return {j:factor*v for j,v in r.items() if v},factor*(c+b)
    for i in range(1,m+1):
        h=[val(a,i) for a in range(512)]
        for j in range(9):assert h[511]>=h[511^(1<<j)]
        for j,k in combinations(range(9),2):
            rest=511^(1<<j)^(1<<k);c=rest
            while True:
                assert h[c|1<<j]+h[c|1<<k]>=h[c]+h[c|1<<j|1<<k]
                if not c:break
                c=(c-1)&rest
        for t in contexts:assert val(t|256,i)==val(t|86|256,i-1)-val(119,0)+val(55,0)
    if d.get('stationary'):
        assert all(val(a,m)==val(a,m-1) for a in range(512))
    r=defaultdict(Q);b=Q(0)
    for label,weight in d['dual']:
        weight=Q(weight);assert weight>=0;s,c=source(label)
        for j,v in s.items():r[j]+=weight*v
        b-=weight*c
    assert all(r[j]>=(-1 if j==0 else 0) for j in range(len(p)))
    assert b==-p[0]==-Q(d['bound'])
    print('PASS',Path(path).name,'exact relaxation optimum',p[0],'all stage Shannon rows and exact recurrences')

if __name__=='__main__':
    for path in sys.argv[1:]:check(path)
