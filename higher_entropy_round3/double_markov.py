"""Endpoint-only nonlinear Double Markov extension, with local/full scopes.

Every auxiliary is a true maximal common part justified by two exact Markov
premises on the 3/2 endpoint face. This is NOT a generic common-information
extension and does not by itself give a uniform lower bound above 3/2.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import argparse
import json
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'.deps'))
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix


def rotate(mask, families):
    result = mask & 128
    for start in [0]+[8+7*f for f in range(families)]:
        a = (mask >> start) & 127
        result |= (((a << 1) & 127) | (a >> 6)) << start
    return result


def canonical_original(mask):
    return min(sum(1<<((shift+sign*i)%7) for i in range(7) if mask>>i&1)
               for shift in range(7) for sign in (-1,1))


def authorized(mask):
    return any(all(mask>>((i+j)%7)&1 for j in range(5)) for i in range(7))


def setup(families):
    source = json.loads((ROOT/'entropy/shannon_certificate.json').read_text())
    reps, base = source['representatives'],list(map(F,source['primal']))
    assert base[reps.index(43)] == F(23,4)
    originals = []
    for mask in range(256):
        s = mask & 127
        index = reps.index(canonical_original(s)) if s else None
        constant = F(int(bool(mask&128) and not authorized(s)))
        originals.append(({0:1},constant) if index == reps.index(43)
                         else ({},constant+(base[index] if index is not None else 0)))
    values = [sum(F(23,4)*v for v in row.values())+c for row,c in originals]
    original_closure=[]
    for mask in range(256):
        closed=mask
        for i in range(8):
            if values[mask|1<<i] == values[mask]:
                # A dependency is used only when it is independent of t.
                assert originals[mask|1<<i] == originals[mask]
                closed |= 1<<i
        original_closure.append(closed)
    prototypes = [(23,54,86,22),(105,108,106,104)][:families]
    triples=[]
    for prototype in prototypes:
        current=prototype
        for i in range(7):
            triples.append(current)
            current=tuple(rotate(m,0) for m in current)
    # Exact DM premises hold as affine identities in the exceptional entropy t.
    for b,c,a,e in triples:
        assert b&c==e
        for terms in [[(1,a|b),(1,b|c),(-1,a|b|c),(-1,b)],
                      [(1,a|c),(1,b|c),(-1,a|b|c),(-1,c)]]:
            coefficient=defaultdict(int);constant=F(0)
            for v,m in terms:
                row,offset=originals[m];constant+=v*offset
                for j,x in row.items():coefficient[j]+=v*x
            assert not any(coefficient.values()) and not constant
    return originals,original_closure,triples


def patterns(families, scope):
    q=7*families
    if scope == 'full':
        assert families == 1, 'Full 22-variable enumeration is deliberately disabled'
        return [list(range(q))]
    if scope == 'single':
        return [[7*f] for f in range(families)]
    result = [[7*f,7*f+d] for f in range(families) for d in (1,2,3)]
    if families == 2:
        result += [[0,7+d] for d in range(7)]
    return result


def build(families,scope):
    originals,original_closure,triples=setup(families)
    cache={};known={};free={};affine_cache={}
    def key(mask):
        if mask in cache:return cache[mask]
        initial=mask;old=-1
        while old != mask:
            old=mask
            mask=(mask&~255)|original_closure[mask&255]
            for j,(b,c,a,e) in enumerate(triples):
                u=1<<(8+j)
                if mask&u:mask |= e
                if mask&b==b or mask&c==c:mask |= u
        orbit=[mask];r=rotate(mask,families)
        while r!=mask:orbit.append(r);r=rotate(r,families)
        value=min(orbit)
        for r in orbit:cache[r]=value
        cache[initial]=value
        return value
    for mask in range(256):
        k=key(mask);row,offset=originals[mask]
        affine=(tuple(sorted(row.items())),offset)
        if k in known:assert known[k]==affine
        known[k]=affine
    def affine(mask):
        if mask in affine_cache:return affine_cache[mask]
        k=key(mask)
        if k in known:out=known[k]
        else:
            if k not in free:free[k]=1+len(free)
            out=(((free[k],1),),F(0))
        affine_cache[mask]=out
        return out
    constraints={}
    def add(terms,label):
        row=defaultdict(int);offset=F(0)
        for v,m in terms:
            a,b=affine(m);offset+=v*b
            for j,c in a:row[j]-=v*c
        row=tuple(sorted((j,v) for j,v in row.items() if v))
        if row or offset<0:constraints.setdefault((row,offset),label)
    scopes=patterns(families,scope)
    for pattern in scopes:
        active=list(range(8))+[8+j for j in pattern]
        full=sum(1<<i for i in active)
        for i in active:add([(1,full),(-1,full^(1<<i))],['H',full,i])
        for i,j in combinations(active,2):
            others=[k for k in active if k not in (i,j)]
            subsets=[0]
            for k in others:subsets += [s|1<<k for s in subsets]
            for k in subsets:
                add([(1,k|1<<i),(1,k|1<<j),(-1,k),(-1,k|1<<i|1<<j)],['I',i,j,k])
    for j,(b,c,a,e) in enumerate(triples):
        u=1<<(8+j)
        terms=[(1,a|u),(1,b|c|u),(-1,u),(-1,a|b|c|u)]
        add(terms,['DM+',j]);add([(-v,m) for v,m in terms],['DM-',j])
    rows=list(constraints);rr=[];cc=[];vv=[]
    for i,(row,bound) in enumerate(rows):
        for j,v in row:rr.append(i);cc.append(j);vv.append(v)
    A=coo_matrix((vv,(rr,cc)),shape=(len(rows),1+len(free))).tocsr()
    return A,np.array([float(b) for _,b in rows]),rows,[constraints[r] for r in rows],free,triples,scopes


def run(families,scope,seconds,output,fixed_t=None):
    start=time.monotonic();A,b,rows,labels,free,triples,scopes=build(families,scope)
    print(f'Built {A.shape[1]} variables, {A.shape[0]} distinct rows, {len(scopes)} scopes in {time.monotonic()-start:.2f}s',flush=True)
    lower,upper=(F(23,4),F(47,8)) if fixed_t is None else (fixed_t,fixed_t)
    bounds=[(float(lower),float(upper))]+[(0,None)]*len(free)
    result=linprog(np.ones(A.shape[1]),A_ub=A,b_ub=b,bounds=bounds,method='highs-ipm',options={
        'time_limit':seconds,'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
    record={'scope':'Endpoint-only nonlinear Double Markov extension; no uniform lower bound claimed',
            'families':families,'scope_kind':scope,'scopes':scopes,'triples':triples,
            'variables':A.shape[1],'constraints':A.shape[0],
            't_bounds':[str(lower),str(upper)],'status':int(result.status),'message':result.message,
            'free':[[k,j] for k,j in free.items()],'seconds':time.monotonic()-start}
    if result.success:
        exact=None
        for denominator in [4,8,16,32,64,256,1024,4096,65536,1000000]:
            x=[F(float(v)).limit_denominator(denominator) for v in result.x]
            if min(x)<0 or not lower<=x[0]<=upper:continue
            if all(sum(v*x[j] for j,v in row)<=bound for row,bound in rows):exact=x;break
        record['exact_primal_checked']=exact is not None
        if exact is not None:
            record['primal']=list(map(str,exact));record['t']=str(exact[0])
        else:record['numerical_primal']=list(map(float,result.x))
    Path(output).write_text(json.dumps(record,separators=(',',':'))+'\n')
    print(json.dumps({k:v for k,v in record.items() if k not in ('free','primal','numerical_primal','triples')},indent=2),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--families',type=int,choices=[1,2],default=2)
    parser.add_argument('--scope',choices=['single','pair','full'],default='pair')
    parser.add_argument('--seconds',type=float,default=90)
    parser.add_argument('--fixed-t')
    parser.add_argument('--output',default=str(Path(__file__).with_name('dm_pair.json')))
    args=parser.parse_args()
    run(args.families,args.scope,args.seconds,args.output,F(args.fixed_t) if args.fixed_t else None)
