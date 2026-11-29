"""Independent standard-library audit of the unsymmetrized endpoint face."""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import json

FULL=255
EXCEPTIONAL=[43,45,53,85,86,90,106] # cyclic order of the inequality graph

def authorized(s):
    return any(all(s & (1<<((i+j)%7)) for j in range(5)) for i in range(7))

def row(label):
    a=[Q(0)]*127;b=Q(0)
    if label[0]=='cap':
        a[(1<<label[1])-1]=1
        return a,Q(3,2)
    if label[0]=='H':
        terms=[(1,FULL),(-1,FULL^(1<<label[1]))]
    else:
        _,i,j,k=label
        assert i<j and not k&((1<<i)|(1<<j))
        terms=[(1,k|1<<i),(1,k|1<<j),(-1,k),(-1,k|1<<i|1<<j)]
    for sign,m in terms:
        s=m&127
        if s:a[s-1]-=sign
        b+=sign*int(bool(m&128) and not authorized(s))
    return a,b

def labels():
    for i in range(8):yield ['H',i]
    for i,j in combinations(range(8),2):
        rest=FULL^(1<<i)^(1<<j);k=rest
        while True:
            yield ['I',i,j,k]
            if not k:break
            k=(k-1)&rest
    for i in range(7):yield ['cap',i]

def orbit(s):
    return {sum(1<<((t+r*i)%7) for i in range(7) if s&(1<<i)) for t in range(7) for r in (-1,1)}

def entropy(s,z):
    if not s:return Q(0)
    size=s.bit_count()
    if s in EXCEPTIONAL:return 6-z[EXCEPTIONAL.index(s)]
    if size<=4:return Q(3*size,2)
    if size==5:return Q(15,2) if authorized(s) else Q(7)
    return Q(8)

def point(z):return [entropy(s,z) for s in range(1,128)]

def feasible(x,rows):
    assert len(x)==127 and min(x)>=0
    for a,b in rows:assert sum(v*c for v,c in zip(x,a))<=b

def solve(equations):
    mat=[list(a)+[b] for a,b in equations]
    for c in range(7):
        p=next((r for r in range(c,7) if mat[r][c]),None)
        if p is None:return
        mat[c],mat[p]=mat[p],mat[c]
        v=mat[c][c];mat[c]=[x/v for x in mat[c]]
        for r in range(7):
            if r!=c:
                v=mat[r][c];mat[r]=[x-v*y for x,y in zip(mat[r],mat[c])]
    return tuple(r[-1] for r in mat)

def main():
    data=json.loads(Path(__file__).with_name('face.json').read_text())
    rows=[row(l) for l in labels()]
    bounds={}
    assert len(data['certificates'])==34
    for cert in data['certificates']:
        m,sgn=cert['mask'],cert['sign'];x=list(map(Q,cert['primal']))
        feasible(x,rows)
        total=[Q(0)]*127;rhs=Q(0)
        for l,v in cert['dual']:
            v=Q(v);assert v>=0;a,b=row(l)
            total=[u+v*w for u,w in zip(total,a)];rhs+=v*b
        assert all(v>=(sgn if i==m-1 else 0) for i,v in enumerate(total))
        assert rhs==sgn*x[m-1]==Q(cert['bound'])
        bounds[(m,sgn)]=sgn*rhs
    assert set(bounds)=={(min(orbit(s)),t) for s in range(1,128) for t in (-1,1)}
    # Exact bounds fix all nonexceptional coordinates, with no symmetry assumption.
    for s in range(1,128):
        r=min(orbit(s))
        if r==43:assert [bounds[r,-1],bounds[r,1]]==[Q(11,2),Q(6)]
        else:assert bounds[r,-1]==bounds[r,1]==entropy(s,[Q(0)]*7)
    assert orbit(43)==set(EXCEPTIONAL)
    # The reduced face is z_i>=0, z_i+z_(i+1)<=1/2.
    facets=[]
    for i in range(7):
        a=[Q(0)]*7;a[i]=-1;facets.append((a,Q(0)))
        a=[Q(0)]*7;a[i]=a[(i+1)%7]=1;facets.append((a,Q(1,2)))
    base=point([Q(0)]*7)
    projected=[]
    for a,b in rows:
        projected.append(([-a[s-1] for s in EXCEPTIONAL],b-sum(v*c for v,c in zip(base,a))))
    assert all(f in projected for f in facets)
    # Enumerate every vertex of this bounded seven-dimensional polytope.
    vertices=set()
    for indices in combinations(range(14),7):
        v=solve([facets[i] for i in indices])
        if v is not None and all(sum(x*c for x,c in zip(v,a))<=b for a,b in facets):vertices.add(v)
    expected={tuple(Q(1,2) if s>>i&1 else Q(0) for i in range(7)) for s in range(128) if all(not(s>>i&1 and s>>((i+1)%7)&1) for i in range(7))}
    expected.add((Q(1,4),)*7)
    assert vertices==expected and len(vertices)==30
    # All Shannon/perfectness rows hold on every vertex, so they hold throughout.
    for v in vertices:
        assert all(sum(x*c for x,c in zip(v,a))<=b for a,b in projected)
    print('PASS: 34 exact unsymmetrized coordinate certificates; seven-dimensional endpoint face; all 30 vertices.')
    print('The face is a scaled fractional stable-set polytope of C7, not a realizability certificate.')

if __name__=='__main__':main()
