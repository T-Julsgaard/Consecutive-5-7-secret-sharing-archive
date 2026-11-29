"""Sparse, iterated common-information extension LP; LINEAR ranks only.

Each auxiliary j is the common information of two sets of earlier variables.
Unlike entropy/multiple_common_information.py, groups may contain auxiliaries.
Optional cyclic symmetry acts on the entire auxiliary family.
"""
from __future__ import annotations
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import argparse,json,sys,time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'entropy'))
from shannon import entropy,frac

def cyclic_pairs(distance=2):return [[1<<i,128|(1<<((i+distance)%7))] for i in range(7)]

def build(pairs,cyclic=False):
    q=len(pairs);total=8+q;size=1<<total
    if cyclic and q!=7:raise ValueError('Cyclic family requires7 auxiliaries')
    for j,(a,b) in enumerate(pairs):
        if a>=1<<(8+j) or b>=1<<(8+j):raise ValueError('CI arguments must use earlier variables')
    def closure(mask):
        previous=-1
        while previous!=mask:
            previous=mask
            participants=mask&127
            if any(participants>>i&1 and participants>>j&1 and (j-i)%7 not in (1,6) for i,j in combinations(range(7),2)):mask|=128
            for j,(a,b) in enumerate(pairs):
                if mask&a==a or mask&b==b:mask|=1<<(8+j)
        return mask
    closed=[closure(mask) for mask in range(size)]
    if cyclic:
        def rotate(mask):
            p=mask&127;aux=(mask>>8)&127
            return ((p<<1)&127)|(p>>6)|(mask&128)|((((aux<<1)&127)|(aux>>6))<<8)
        canon={}
        for mask in set(closed):
            orbit=[mask];rot=rotate(mask)
            while rot!=mask:orbit.append(rot);rot=rotate(rot)
            for v in orbit:canon[v]=min(orbit)
        closed=[canon[mask] for mask in closed]
    affines={}
    for mask in range(256):
        row,const=entropy(mask,'graph');aff=(tuple((i,v) for i,v in enumerate(row) if v),const)
        if closed[mask] in affines:assert affines[closed[mask]]==aff
        affines[closed[mask]]=aff
    free=sorted(set(closed)-set(affines))
    for j,key in enumerate(free):affines[key]=(((17+j,1),),0)
    maps=[affines[k] for k in closed];n=17+len(free)
    constraints={}
    def add(terms,label):
        row=defaultdict(int);bound=0
        for mult,mask in terms:
            coeff,const=maps[mask]
            for k,v in coeff:row[k]-=mult*v
            bound+=mult*const
        key=tuple(sorted((k,v) for k,v in row.items() if v)),bound
        if key[0] or bound<0:constraints.setdefault(key,label)
    full=size-1
    for i in range(total):add([(1,full),(-1,full^(1<<i))],['H',i])
    for i,j in combinations(range(total),2):
        rest=full^(1<<i)^(1<<j);k=rest
        while True:
            add([(1,k|1<<i),(1,k|1<<j),(-1,k),(-1,k|1<<i|1<<j)],['I',i,j,k])
            if k==0:break
            k=(k-1)&rest
    for j,(a,b) in enumerate(pairs):
        terms=[(1,a),(1,b),(-1,a|b),(-1,1<<(8+j))]
        add(terms,['CI+',j]);add([(-m,s) for m,s in terms],['CI-',j])
    items=list(constraints);rows=[];cols=[];values=[]
    for i,(row,bound) in enumerate(items):
        for j,v in row:rows.append(i);cols.append(j);values.append(v)
    A=coo_matrix((values,(rows,cols)),shape=(len(items),n)).tocsr();b=[item[1] for item in items]
    return A,b,[constraints[item] for item in items],maps,free

def solve(pairs,cyclic,output,time_limit=120):
    started=time.monotonic();A,b,labels,maps,free=build(pairs,cyclic)
    n=A.shape[1];c=np.zeros(n);c[0]=1
    print(f'Built {n} variables {len(b)} constraints in {time.monotonic()-started:.1f}s',flush=True)
    sol=linprog(c,A_ub=A,b_ub=b,bounds=(0,None),method='highs',options={'time_limit':time_limit})
    if not sol.success:
        print(sol.message,flush=True);return None
    print(f'FLOAT optimum {sol.fun:.12g};elapsed{time.monotonic()-started:.1f}s',flush=True)
    x=list(map(frac,sol.x));y=list(map(lambda v:frac(-v),sol.ineqlin.marginals))
    primal_ok=all(v>=0 for v in x)
    for i,bound in enumerate(b):
        primal_ok &= sum(F(int(A.data[t]))*x[int(A.indices[t])] for t in range(A.indptr[i],A.indptr[i+1]))<=bound
    aty=[F(0)]*n
    for i,v in enumerate(y):
        if v:
            for t in range(A.indptr[i],A.indptr[i+1]):aty[int(A.indices[t])]+=int(A.data[t])*v
    dual_ok=all(v>=0 for v in y) and all(v>=(-1 if j==0 else 0) for j,v in enumerate(aty))
    dual=sum(F(v)*a for a,v in zip(b,y))
    exact=primal_ok and dual_ok and dual==-x[0]
    data={'description':'Sparse linear-rank CI relaxation, no arbitrary entropy claim','pairs':pairs,'cyclic':cyclic,
        'variables':n,'constraints':len(b),'float_bound':float(sol.fun),'exact':exact,'bound':str(x[0]),
        'free_closed_representatives':free,'primal':list(map(str,x)),
        'dual':[[labels[i],str(v)] for i,v in enumerate(y) if v],
        'elapsed_seconds':time.monotonic()-started}
    Path(output).write_text(json.dumps(data,separators=(',',':'))+'\n')
    print(f'Exact={exact}; bound={x[0]};dual_terms={len(data["dual"])}',flush=True)
    return data

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--pairs');p.add_argument('--cyclic',action='store_true');p.add_argument('--distance',type=int,default=2)
    p.add_argument('--output',default=str(Path(__file__).with_name('cyclic7_ci.json')));p.add_argument('--time-limit',type=float,default=120)
    args=p.parse_args();pairs=json.loads(args.pairs) if args.pairs else cyclic_pairs(args.distance)
    solve(pairs,args.cyclic,args.output,args.time_limit)
