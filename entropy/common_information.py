"""Linear-rank lower bound from an auxiliary common-information subspace.

This is NOT a valid lower-bound model for arbitrary secret-sharing schemes.
For linear ranks, U=A intersection B satisfies H(U|A)=H(U|B)=0 and H(U)=I(A;B).
"""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import argparse
import json
import numpy as np
from shannon import entropy,NONEMPTY,frac,Simplex

def build(left,right,access):
    # Every entropy containing U and a set containing left or right is fixed.
    free=[s for s in range(1,256) if s&left!=left and s&right!=right]
    variables=17+len(free);index={s:17+i for i,s in enumerate(free)}
    affine=[]
    for mask in range(512):
        s=mask&255
        if not mask&256 or s&left==left or s&right==right:
            a,b=entropy(s,access);affine.append((a+[0]*len(free),b))
        elif s==0:
            a0,b0=entropy(left,access);a1,b1=entropy(right,access);a2,b2=entropy(left|right,access)
            affine.append(([u+v-w for u,v,w in zip(a0,a1,a2)]+[0]*len(free),b0+b1-b2))
        else:
            row=[0]*variables;row[index[s]]=1;affine.append((row,0))
    constraints={}
    def add(terms,label):
        row=np.zeros(variables,dtype=int);bound=0
        for mult,mask in terms:
            a,b=affine[mask];row-=mult*np.array(a);bound+=mult*b
        if any(row) or bound<0:constraints.setdefault((tuple(map(int,row)),bound),label)
    for i in range(9):add([(1,511),(-1,511^(1<<i))],f'H({i}|rest)')
    for i,j in combinations(range(9),2):
        rest=511^(1<<i)^(1<<j);k=rest
        while True:
            add([(1,k|1<<i),(1,k|1<<j),(-1,k),(-1,k|1<<i|1<<j)],f'I({i};{j}|{k})')
            if k==0:break
            k=(k-1)&rest
    items=list(constraints)
    return affine,[list(v[0]) for v in items],[v[1] for v in items],[constraints[v] for v in items],free

def main(left,right,access,output):
    affine,A,b,labels,free=build(left,right,access)
    c=[0]*len(A[0]);c[0]=1
    try:
        from scipy.optimize import linprog
        sol=linprog(c,A_ub=np.array(A),b_ub=np.array(b),bounds=(0,None),method='highs')
        if not sol.success:raise RuntimeError(sol.message)
        xf,yf=sol.x,-sol.ineqlin.marginals
    except ImportError:
        xf,yf,_=Simplex(A,b,[-v for v in c]).solve()
    x=list(map(frac,xf));y=list(map(frac,yf))
    assert all(v>=0 for v in x+y)
    assert all(sum(F(a)*v for a,v in zip(row,x))<=bound for row,bound in zip(A,b))
    assert all(sum(F(A[i][j])*y[i] for i in range(len(b)))>=-c[j] for j in range(len(c)))
    assert sum(F(a)*v for a,v in zip(b,y))==-x[0]
    data={'description':'Common-information linear-rank relaxation; not arbitrary entropy bound',
        'access':access,'left':left,'right':right,'representatives':NONEMPTY,'free_auxiliary_sets':free,
        'A':A,'b':b,'labels':labels,'primal':list(map(str,x)),'dual':[[i,str(v)] for i,v in enumerate(y) if v],
        'linear_lower_bound':str(x[0])}
    Path(output).write_text(json.dumps(data,indent=2)+'\n')
    print(f'{access}: {len(c)} variables,{len(b)} inequalities; exact CI bound {x[0]} ({sum(bool(v) for v in y)} dual terms)')
    print('base entropies',dict(zip(NONEMPTY,map(str,x[:17]))))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--left',type=int,default=8);p.add_argument('--right',type=int,default=160)
    p.add_argument('--access',choices=['original','graph'],default='graph');p.add_argument('--output',default=str(Path(__file__).with_name('graph_ci_certificate.json')))
    args=p.parse_args();main(args.left,args.right,args.access,args.output)
