"""Joint common-information extensions: exploratory linear-rank bounds only."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import argparse,json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from shannon import entropy,frac

def build(pairs,access='graph'):
    q=len(pairs);total=8+q;size=1<<total
    keys=[]
    for mask in range(size):
        base=mask&255;aux=mask>>8
        for j,(left,right) in enumerate(pairs):
            if base&left==left or base&right==right:aux&=~(1<<j)
        keys.append((base,aux))
    free=sorted(set(keys)-{(s,0) for s in range(256)}-{(0,1<<j) for j in range(q)})
    index={key:17+i for i,key in enumerate(free)};n=17+len(free)
    affine=[]
    for base,aux in keys:
        if aux==0:
            a,b=entropy(base,access);affine.append((np.array(a+[0]*len(free),dtype=np.int64),b))
        elif base==0 and aux.bit_count()==1:
            left,right=pairs[aux.bit_length()-1]
            a,p=entropy(left,access);b,r=entropy(right,access);c,s=entropy(left|right,access)
            affine.append((np.array([u+v-w for u,v,w in zip(a,b,c)]+[0]*len(free),dtype=np.int64),p+r-s))
        else:
            row=np.zeros(n,dtype=np.int64);row[index[(base,aux)]]=1;affine.append((row,0))
    constraints={}
    def add(terms,label):
        row=np.zeros(n,dtype=np.int64);bound=0
        for mult,mask in terms:
            a,b=affine[mask];row-=mult*a;bound+=mult*b
        if np.any(row) or bound<0:constraints.setdefault((tuple(map(int,row)),bound),label)
    full=size-1
    for i in range(total):add([(1,full),(-1,full^(1<<i))],f'H({i}|rest)')
    for i,j in combinations(range(total),2):
        rest=full^(1<<i)^(1<<j);k=rest
        while True:
            add([(1,k|1<<i),(1,k|1<<j),(-1,k),(-1,k|1<<i|1<<j)],f'I({i};{j}|{k})')
            if k==0:break
            k=(k-1)&rest
    items=list(constraints)
    return [list(v[0]) for v in items],[v[1] for v in items],[constraints[v] for v in items],free

def solve(pairs,access,output):
    A,b,labels,free=build(pairs,access);n=len(A[0]);c=[1]+[0]*(n-1)
    print(f'{len(pairs)}CI: {n} variables,{len(b)} inequalities pairs={pairs}',flush=True)
    sol=linprog(c,A_ub=csr_matrix(np.array(A)),b_ub=b,bounds=(0,None),method='highs')
    if not sol.success:raise RuntimeError(sol.message)
    x=list(map(frac,sol.x));y=list(map(lambda v:frac(-v),sol.ineqlin.marginals))
    assert all(v>=0 for v in x+y)
    assert all(sum(F(a)*v for a,v in zip(row,x) if a)<=bound for row,bound in zip(A,b))
    assert all(sum(F(A[i][j])*y[i] for i in range(len(b)) if A[i][j] and y[i])>=-c[j] for j in range(n))
    assert sum(F(a)*v for a,v in zip(b,y) if v)==-x[0]
    data={'access':access,'pairs':pairs,'linear_lower_bound':str(x[0]),'variables':n,'constraints':len(b),
        'free_auxiliary_keys':free,'primal':list(map(str,x)), 'dual':[[i,str(v)] for i,v in enumerate(y) if v],
        'active_source_inequalities':[[labels[i],str(v)] for i,v in enumerate(y) if v]}
    Path(output).write_text(json.dumps(data,indent=2)+'\n')
    print(f'EXACT joint CI bound={x[0]}, {sum(bool(v) for v in y)} dual terms',flush=True)
    return data

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--pairs',default='[[1,132],[2,136]]');p.add_argument('--access',choices=['original','graph'],default='graph')
    p.add_argument('--output',default=str(Path(__file__).with_name('graph_2ci_result.json')))
    args=p.parse_args();solve(json.loads(args.pairs),args.access,args.output)
