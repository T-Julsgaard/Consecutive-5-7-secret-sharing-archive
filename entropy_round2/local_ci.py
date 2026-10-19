"""Local Shannon scopes glued across cyclic families of linear intersections.

All variables in different scopes denote the SAME entropy coordinates. Missing
cross-scope inequalities are deliberately omitted: this is an outer relaxation.
"""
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

def rotate(mask,blocks):
    result=mask&128
    for shift in [0]+[8+7*k for k in range(blocks)]:
        v=(mask>>shift)&127;result|=(((v<<1)&127)|(v>>6))<<shift
    return result

def make_pairs(prototypes):
    pairs=[]
    for block,(a,b) in enumerate(prototypes):
        if max(a,b)>=1<<(8+7*block):raise ValueError('Prototype references a later auxiliary family')
        for i in range(7):
            pairs.append((a,b));a=rotate(a,block);b=rotate(b,block)
    return pairs

def build(prototypes,patterns):
    blocks=len(prototypes);pairs=make_pairs(prototypes)
    cache={};maps={};free={}
    def key(mask):
        if mask in cache:return cache[mask]
        initial=mask;previous=-1
        while previous!=mask:
            previous=mask;p=mask&127
            if any(p>>i&1 and p>>j&1 and (j-i)%7 not in(1,6) for i,j in combinations(range(7),2)):mask|=128
            for j,(a,b) in enumerate(pairs):
                if mask&a==a or mask&b==b:mask|=1<<(8+j)
        orbit=[mask];rot=rotate(mask,blocks)
        while rot!=mask:orbit.append(rot);rot=rotate(rot,blocks)
        value=min(orbit)
        for v in orbit:cache[v]=value
        cache[initial]=value;return value
    known={}
    for mask in range(256):
        a,b=entropy(mask,'graph');aff=(tuple((i,v) for i,v in enumerate(a) if v),b)
        k=key(mask)
        if k in known:assert known[k]==aff
        known[k]=aff
    def affine(mask):
        k=key(mask)
        if k in known:return known[k]
        if k not in free:free[k]=17+len(free)
        return ((free[k],1),),0
    constraints={}
    def add(terms,label):
        row=defaultdict(int);bound=0
        for mult,mask in terms:
            coeff,const=affine(mask)
            for k,v in coeff:row[k]-=mult*v
            bound+=mult*const
        row=tuple(sorted((k,v) for k,v in row.items() if v))
        if row or bound<0:constraints.setdefault((row,bound),label)
    for pattern in patterns:
        active=list(range(8))+[8+j for j in pattern]
        full=sum(1<<i for i in active)
        # Local nonnegative conditional entropies, then all local CMIs.
        for i in active:add([(1,full),(-1,full^(1<<i))],['H',full,i])
        for i,j in combinations(active,2):
            other=[v for v in active if v not in(i,j)]
            subsets=[0]
            for v in other:subsets += [s|1<<v for s in subsets]
            for k in subsets:add([(1,k|1<<i),(1,k|1<<j),(-1,k),(-1,k|1<<i|1<<j)],['I',i,j,k])
    for j,(a,b) in enumerate(pairs):
        terms=[(1,a),(1,b),(-1,a|b),(-1,1<<(8+j))]
        add(terms,['CI+',j]);add([(-m,s) for m,s in terms],['CI-',j])
    items=list(constraints);rows=[];cols=[];values=[]
    for i,(row,bound) in enumerate(items):
        for j,v in row:rows.append(i);cols.append(j);values.append(v)
    n=17+len(free);A=coo_matrix((values,(rows,cols)),shape=(len(items),n)).tocsr()
    return A,[v[1] for v in items],[constraints[v] for v in items],free

def run(prototypes,patterns,output,limit,fixed_base=None):
    start=time.monotonic();A,b,labels,free=build(prototypes,patterns);n=A.shape[1]
    print(f'LOCAL built{n}vars,{len(b)}constraints in{time.monotonic()-start:.1f}s',flush=True)
    c=np.zeros(n);c[0]=1 if fixed_base is None else 0
    bounds=(0,None) if fixed_base is None else [(float(v),float(v)) for v in fixed_base]+[(0,None)]*(n-17)
    result=linprog(c,A_ub=A,b_ub=b,bounds=bounds,method='highs',options={'time_limit':limit})
    if not result.success:print(result.message,flush=True);return
    x=list(map(frac,result.x));y=list(map(lambda v:frac(-v),result.ineqlin.marginals))
    exact=all(v>=0 for v in x+y);aty=[F(0)]*n
    for i,bound in enumerate(b):
        exact &= sum(int(A.data[t])*x[int(A.indices[t])] for t in range(A.indptr[i],A.indptr[i+1]))<=bound
        if y[i]:
            for t in range(A.indptr[i],A.indptr[i+1]):aty[int(A.indices[t])]+=int(A.data[t])*y[i]
    if fixed_base is None:exact &= all(v>=(-1 if j==0 else 0) for j,v in enumerate(aty)) and sum(a*v for a,v in zip(b,y))==-x[0]
    else:exact &= x[:17]==fixed_base
    data={'description':'Cyclic local-scope CI linear-rank relaxation','prototypes':prototypes,'patterns':patterns,
        'variables':n,'constraints':len(b),'float_bound':float(result.fun),'bound':str(x[0]),'exact':bool(exact),
        'free':[[k,v] for k,v in free.items()],'primal':list(map(str,x)),
        'dual':[[labels[i],str(v)] for i,v in enumerate(y) if v],'elapsed_seconds':time.monotonic()-start}
    if fixed_base is not None:
        data['fixed_base']=list(map(str,fixed_base));data['certificate_kind']='feasible_local_extension_only';data['dual']=[]
    Path(output).write_text(json.dumps(data,separators=(',',':'))+'\n')
    print(f'LOCAL bound{x[0]}, exact{exact}, dualterms{len(data["dual"])},elapsed{time.monotonic()-start:.1f}s',flush=True)
    return data

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--prototypes',default='[[1,132],[1,136],[256,32768]]')
    p.add_argument('--patterns',default='[[0,7,14,1,8,15],[0,7,14,2,9,16],[0,7,14,3,10,17]]')
    p.add_argument('--output',default=str(Path(__file__).with_name('local_two_vertex.json')));p.add_argument('--time-limit',type=float,default=120)
    p.add_argument('--fixed-base')
    args=p.parse_args();fixed=list(map(F,json.loads(Path(args.fixed_base).read_text())['primal'][:17])) if args.fixed_base else None
    run(json.loads(args.prototypes),json.loads(args.patterns),args.output,args.time_limit,fixed)
