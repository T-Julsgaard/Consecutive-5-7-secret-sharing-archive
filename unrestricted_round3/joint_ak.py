"""Joint/iterated strong AK extensions, valid for arbitrary almost entropic ranks.

Unlike common information, an AK auxiliary is determined by its left source
only. Every subset of that source preserves its conditional entropy given the
right source. Earlier auxiliaries may be used in either argument.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import argparse,json,sys,time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'entropy'))
from shannon import entropy,authorized,transform
BASE=list(map(F,json.loads((ROOT/'entropy/shannon_certificate.json').read_text())['primal']))

def rotate(mask,blocks=1):
    offsets=[0]+[8+7*j for j in range(blocks)];rotating=sum(127<<j for j in offsets);out=mask&~rotating
    for offset in offsets:
        v=(mask>>offset)&127;out|=(((v<<1)&127)|(v>>6))<<offset
    return out

def build(pairs,patterns=None,cyclic=False):
    total=8+len(pairs);closed_cache={}
    for j,(a,b) in enumerate(pairs):assert max(a,b)<1<<(8+j)
    blocks=len(pairs)//7
    if cyclic:
        assert len(pairs)%7 in(0,1)
        for block in range(blocks):
            for j in range(7):assert tuple(rotate(v,blocks) for v in pairs[7*block+j])==tuple(pairs[7*block+(j+1)%7])
        if len(pairs)%7:assert all(rotate(v,blocks)==v for v in pairs[-1])
    def closure(mask):
        if mask in closed_cache:return closed_cache[mask]
        initial=mask
        while True:
            old=mask
            if authorized(mask&127):mask|=128
            for j,(a,b) in enumerate(pairs):
                if mask&a==a:mask|=1<<(8+j)
            if old==mask:break
        orbit=[mask]
        if cyclic:
            r=rotate(mask,blocks)
            while r!=mask:orbit.append(r);r=rotate(r,blocks)
        key=min(orbit);closed_cache[initial]=key
        for v in orbit:closed_cache[v]=key
        return key
    known={}
    for s in range(256):
        a,b=entropy(s);aff=(tuple((j,v) for j,v in enumerate(a) if v),b);key=closure(s)
        if key in known:assert known[key]==aff
        known[key]=aff
    free={}
    def affine(mask):
        key=closure(mask)
        if key in known:return known[key]
        if key not in free:free[key]=17+len(free)
        return ((free[key],1),),0
    inequalities={}
    def add(terms,label):
        row=defaultdict(int);bound=0
        for mult,mask in terms:
            a,b=affine(mask);bound+=mult*b
            for j,v in a:row[j]-=mult*v
        key=tuple(sorted((j,v) for j,v in row.items() if v)),bound
        if key[0] or bound<0:inequalities.setdefault(key,label)
    if patterns is None:patterns=[list(range(len(pairs)))]
    for pattern in patterns:
        active=list(range(8))+[8+j for j in pattern];full=sum(1<<i for i in active)
        for i in active:add([(1,full),(-1,full^(1<<i))],['H',full,i])
        for i,j in combinations(active,2):
            subsets=[0]
            for v in active:
                if v not in(i,j):subsets += [s|1<<v for s in subsets]
            for k in subsets:add([(1,k|1<<i),(1,k|1<<j),(-1,k),(-1,k|1<<i|1<<j)],['I',i,j,k])
    for j,(a,b) in enumerate(pairs):
        subset=a
        while True:
            terms=[(1,subset|1<<(8+j)),(-1,1<<(8+j)),(-1,subset|b),(1,b)]
            add(terms,['AK+',j,subset]);add([(-m,s) for m,s in terms],['AK-',j,subset])
            if subset==0:break
            subset=(subset-1)&a
    rows=[];cols=[];vals=[];items=list(inequalities)
    for i,(row,b) in enumerate(items):
        for j,v in row:rows.append(i);cols.append(j);vals.append(v)
    n=17+len(free);A=coo_matrix((vals,(rows,cols)),shape=(len(items),n)).tocsr()
    return A,[k[1] for k in items],[inequalities[k] for k in items],free,patterns

def solve(pairs,output,limit=60,patterns=None,cyclic=False,free_base=False):
    started=time.monotonic();A,b,labels,free,patterns=build(pairs,patterns,cyclic);n=A.shape[1]
    print(f'Built jointAK {len(pairs)} aux,{n}vars,{len(b)}rows in{time.monotonic()-started:.1f}s',flush=True)
    c=np.zeros(n)
    if free_base:c[0]=1
    else:c[17:]=1
    bounds=(0,None) if free_base else [(float(v),float(v)) for v in BASE]+[(0,None)]*(n-17)
    result=linprog(c,A_ub=A,b_ub=b,bounds=bounds,method='highs-ipm',options={'time_limit':limit,'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
    data={'description':__doc__,'pairs':pairs,'patterns':patterns,'cyclic':cyclic,'free_base':free_base,
        'variables':n,'constraints':len(b),'status':int(result.status),'message':result.message,'exact':False}
    if result.success:
        for denom in(20,60,120,420,2520,10080,1000000):
            x=[F(float(v)).limit_denominator(denom) for v in result.x]
            exact=all(v>=0 for v in x) and (free_base or x[:17]==BASE)
            exact &= all(sum(int(A.data[t])*x[int(A.indices[t])] for t in range(A.indptr[i],A.indptr[i+1]))<=bound for i,bound in enumerate(b))
            if exact:break
        data['exact']=bool(exact);data['primal']=list(map(str,x));data['free']=[[k,v] for k,v in free.items()];data['ratio']=str(x[0])
        if free_base:
            y=[F(float(-v)).limit_denominator(1000000) for v in result.ineqlin.marginals];aty=[F(0)]*n
            for i,v in enumerate(y):
                if v:
                    for t in range(A.indptr[i],A.indptr[i+1]):aty[int(A.indices[t])]+=int(A.data[t])*v
            data['exact_dual']=all(v>=0 for v in y) and all(v>=(-1 if j==0 else 0) for j,v in enumerate(aty)) and sum(a*v for a,v in zip(b,y))==-x[0]
            data['dual']=[[labels[i],str(v)] for i,v in enumerate(y) if v]
    data['elapsed']=time.monotonic()-started;Path(output).write_text(json.dumps(data,separators=(',',':'))+'\n')
    print(f'JointAK status{result.status}, exact{data["exact"]}, ratio{data.get("ratio")},elapsed{data["elapsed"]:.1f}s',flush=True)
    return data

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--pairs',default='[[43,212],[86,169]]');p.add_argument('--patterns')
    p.add_argument('--cyclic',action='store_true');p.add_argument('--free-base',action='store_true');p.add_argument('--limit',type=float,default=60)
    p.add_argument('--extra-pair')
    p.add_argument('--second-prototype')
    p.add_argument('--output',default=str(Path(__file__).with_name('joint_ak_two.json')))
    args=p.parse_args();pairs=json.loads(args.pairs)
    if args.cyclic:pairs=[[transform(43,s,1),128|(127^transform(43,s,1))] for s in range(7)]
    if args.second_prototype:
        a,b=json.loads(args.second_prototype)
        for j in range(7):pairs.append([a,b]);a=rotate(a,2);b=rotate(b,2)
    if args.extra_pair:pairs.append(json.loads(args.extra_pair))
    solve(pairs,args.output,args.limit,json.loads(args.patterns) if args.patterns else None,args.cyclic,args.free_base)
