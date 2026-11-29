"""Symmetry-reduced Shannon entropy LP for cyclic-consecutive secret sharing.

Search uses a small NumPy simplex. Certificates use rational arithmetic only.
No external LP solver is required. Run python entropy/shannon.py --help.
"""
from __future__ import annotations
import argparse
from fractions import Fraction as F
from itertools import combinations
import json
from pathlib import Path
import numpy as np

N=7
FULL=(1<<N)-1

def transform(mask, shift, reflection):
    return sum(1<<((shift+reflection*i)%N) for i in range(N) if mask>>i&1)

def canonical(mask):
    return min(transform(mask,s,r) for s in range(N) for r in (-1,1))

REPS=sorted({canonical(a) for a in range(1<<N)})
NONEMPTY=REPS[1:]
INDEX={r:i for i,r in enumerate(NONEMPTY)}

def authorized(mask,access='original'):
    if access=='graph':
        return any(mask>>i&1 and mask>>j&1 and (j-i)%7 not in (1,6) for i,j in combinations(range(7),2))
    return any(mask & (FULL ^ (1<<i) ^ (1<<((i+1)%N))) == (FULL ^ (1<<i) ^ (1<<((i+1)%N))) for i in range(N))

def entropy(mask,access='original'):
    """Affine entropy H(mask) where bit 7 is the secret, H(secret)=1."""
    p=mask&FULL
    coeff=[0]*len(NONEMPTY)
    if p: coeff[INDEX[canonical(p)]]=1
    const=int(bool(mask&(1<<N)) and not authorized(p,access))
    return coeff,const

def linear_combination(terms,access='original'):
    row=[0]*len(NONEMPTY); constant=0
    for mult,mask in terms:
        a,b=entropy(mask,access)
        row=[x+mult*y for x,y in zip(row,a)]
        constant+=mult*b
    return row,constant

def shannon_constraints(extra=None,access='original'):
    """Return A,b,labels for A*x<=b; duplicate orbit constraints removed."""
    constraints={}
    def add(terms,label):
        row,b=linear_combination(terms,access)
        # entropy linear combination >=0 becomes -row*x <= constant
        a=tuple(-v for v in row)
        if any(a) or b<0: constraints.setdefault((a,b),label)
    universe=(1<<(N+1))-1
    for i in range(N+1):
        add([(1,universe),(-1,universe^(1<<i))],f'H({i}|rest)')
    for i,j in combinations(range(N+1),2):
        rest=universe^(1<<i)^(1<<j)
        k=rest
        while True:
            add([(1,k|1<<i),(1,k|1<<j),(-1,k),(-1,k|1<<i|1<<j)],f'I({i};{j}|{k})')
            if k==0: break
            k=(k-1)&rest
    if extra:
        for terms,label in extra: add(terms,label)
    items=sorted(constraints)
    return [list(k[0]) for k in items],[k[1] for k in items],[constraints[k] for k in items]

class Simplex:
    """Two-phase tableau for max c*x, A*x<=b, x>=0 (KACTL convention)."""
    EPS=1e-9
    def __init__(self,A,b,c):
        self.m,self.n=len(b),len(c)
        m,n=self.m,self.n
        self.B=list(range(n,n+m)); self.N=list(range(n))+[-1]
        self.D=np.zeros((m+2,n+2),float)
        self.D[:m,:n]=A; self.D[:m,n]=-1; self.D[:m,n+1]=b
        self.D[m,:n]=-np.array(c); self.D[m+1,n]=1
    def pivot(self,r,s):
        d=self.D; inv=1/d[r,s]
        pivot_row=d[r,:].copy(); pivot_col=d[:,s].copy()
        d-=np.outer(pivot_col,pivot_row)*inv
        d[r,:]=pivot_row*inv; d[:,s]=-pivot_col*inv; d[r,s]=inv
        self.B[r],self.N[s]=self.N[s],self.B[r]
    def phase(self,phase):
        x=self.m+1 if phase==1 else self.m
        for _ in range(10000):
            eligible=[j for j in range(self.n+1) if not (phase==2 and self.N[j]==-1)]
            s=min(eligible,key=lambda j:(self.D[x,j],self.N[j]))
            if self.D[x,s]>=-self.EPS:return True
            eligible=[i for i in range(self.m) if self.D[i,s]>self.EPS]
            if not eligible:return False
            r=min(eligible,key=lambda i:(self.D[i,self.n+1]/self.D[i,s],self.B[i]))
            self.pivot(r,s)
        raise RuntimeError('simplex iteration limit')
    def solve(self):
        r=min(range(self.m),key=lambda i:self.D[i,self.n+1])
        if self.D[r,self.n+1]<-self.EPS:
            self.pivot(r,self.n)
            if not self.phase(1) or self.D[self.m+1,self.n+1]<-self.EPS:raise ValueError('infeasible')
            if abs(self.D[self.m+1,self.n+1])>self.EPS:raise ValueError('infeasible')
            if -1 in self.B:
                r=self.B.index(-1)
                candidates=[j for j in range(self.n+1) if abs(self.D[r,j])>self.EPS]
                if candidates:self.pivot(r,min(candidates,key=lambda j:(self.D[r,j],self.N[j])))
        if not self.phase(2):raise ValueError('unbounded')
        x=np.zeros(self.n)
        for i in range(self.m):
            if 0<=self.B[i]<self.n:x[self.B[i]]=self.D[i,self.n+1]
        y=np.zeros(self.m)
        for j in range(self.n+1):
            if self.N[j]>=self.n:y[self.N[j]-self.n]=self.D[self.m,j]
        return x,y,self.D[self.m,self.n+1]

def frac(x):return F(float(x)).limit_denominator(1000000)

def run(output):
    A,b,labels=shannon_constraints()
    c=[0]*len(NONEMPTY);c[INDEX[canonical(1)]]=-1
    x,y,val=Simplex(A,b,c).solve()
    xf=list(map(frac,x));yf=list(map(frac,y))
    assert all(sum(F(a)*v for a,v in zip(row,xf))<=bound for row,bound in zip(A,b))
    assert all(v>=0 for v in xf+yf)
    assert all(sum(F(A[i][j])*yf[i] for i in range(len(b)))>=c[j] for j in range(len(c)))
    primal=sum(F(a)*v for a,v in zip(c,xf)); dual=sum(F(a)*v for a,v in zip(b,yf))
    assert primal==dual
    data={'description':'Original c(5,7) dihedral Shannon LP exact primal/dual certificate',
          'representatives':NONEMPTY,'objective':c,'A':A,'b':b,'labels':labels,
          'primal':[str(v) for v in xf], 'dual':[str(v) for v in yf],
          'lower_bound':str(-primal)}
    Path(output).write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
    print(f'{len(NONEMPTY)} variables, {len(b)} inequalities; Shannon optimum {-primal}')
    print('Nonzero dual constraints:',sum(bool(v) for v in yf))
    print('Primal orbit entropies:',dict(zip(NONEMPTY,map(str,xf))))
    print('Certificate:',output)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--output',default=str(Path(__file__).with_name('shannon_certificate.json')))
    args=parser.parse_args();run(args.output)
