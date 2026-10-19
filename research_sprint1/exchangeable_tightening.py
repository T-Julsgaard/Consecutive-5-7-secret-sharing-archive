"""Exact orbit-compressed Shannon model for individually tightened IID copies.

Original secret/share coordinates are dihedrally symmetric. Only the source
copies, conditionally IID over M55 before individual-coordinate tightening,
are permutation symmetric in the extension. Coordinate H(T,k) means T plus
any k distinct reduced copies. No nesting or independence of reduced copies
is assumed; their cumulative tuples are nested by construction.
"""
import os
os.environ['OMP_NUM_THREADS']='1';os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
from itertools import combinations
from fractions import Fraction as F
from collections import defaultdict
import argparse,json,time,sys
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT/'.deps'),str(ROOT/'entropy')]
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from shannon import NONEMPTY,canonical,authorized

def model(m,cuts=()):
    def close(t):return t|128 if authorized(t&127) else t
    known={}
    for t in range(256):
        p=t&127;known[close(t)]=({NONEMPTY.index(canonical(p)):1}if p else{},int(bool(t&128)and not authorized(p)))
    free=sorted({(close(t),k)for k in range(1,m+1)for t in range(256)if t&55!=55})
    index={key:17+i for i,key in enumerate(free)};n=17+len(free)
    def h(t,k):
        t=close(t)
        if k==0 or t&55==55:return known[t]
        return {index[t,k]:1},0
    def expression(terms):
        row=defaultdict(int);constant=0
        for factor,t,k in terms:
            r,c=h(t,k);constant+=factor*c
            for j,v in r.items():row[j]+=factor*v
        return {j:v for j,v in row.items()if v},constant
    sources={}
    def add(terms,label,sign=-1):
        row,c=expression(terms);key=tuple(sorted((j,sign*v)for j,v in row.items())), -sign*c
        if key[0]or key[1]<0:sources.setdefault(key,label)
    for i in range(8):add([(1,255,m),(-1,255^(1<<i),m)],['H',i])
    for i,j in combinations(range(8),2):
        rest=255^(1<<i)^(1<<j);t=rest
        while True:
            for k in range(m+1):add([(1,t|1<<i,k),(1,t|1<<j,k),(-1,t,k),(-1,t|1<<i|1<<j,k)],['Ioo',i,j,t,k])
            if not t:break
            t=(t-1)&rest
    for i in range(8):
        for t in range(256):
            if t>>i&1:continue
            for k in range(m):add([(1,t|1<<i,k),(1,t,k+1),(-1,t,k),(-1,t|1<<i,k+1)],['Iov',i,t,k])
    for t in range(256):
        for k in range(m-1):add([(2,t,k+1),(-1,t,k),(-1,t,k+2)],['Ivv',t,k])
    for k in range(1,m+1):
        for t in range(56):
            if t&55!=t:continue
            terms=[(1,t,k),(-1,t|64,k-1),(1,119,0),(-1,55,0)]
            add(terms,['copy+',t,k],1);add(terms,['copy-',t,k],-1)
    for cut in cuts:
        z=cut['conditioner_original'];count=cut['conditioner_copies']
        def atom(i):return(1<<i,0)if i<8 else(0,1<<(i-8))
        def union(*parts):
            a=b=0
            for c,d in parts:a|=c;b|=d
            return a,b
        def hterm(coef,group):
            t,k=group;return(coef,z|t,count+k.bit_count())
        def mutual(a,b,c=(0,0)):
            return [hterm(1,union(a,c)),hterm(1,union(b,c)),hterm(-1,union(a,b,c)),hterm(-1,c)]
        if cut.get('family'):
            a,b,c,d,e=map(atom,cut['atoms']);k=cut['k'];family=cut['family']
            ing=mutual(c,d,a)+mutual(c,d,b)+mutual(a,b)+[(-v,t,j)for v,t,j in mutual(c,d)]
            if family=='i':
                extra=mutual(a,c,e)+mutual(a,e,c);small=mutual(c,e,a);defect=mutual(a,d,c)+mutual(a,c,d)
            elif family=='ii':
                extra=mutual(b,c,e)+mutual(c,e,b);small=mutual(b,e,c);defect=mutual(b,c,d)+mutual(c,d,b)
            else:
                assert family=='iii'
                extra=mutual(c,d,e)+mutual(c,e,d);small=mutual(d,e,c);defect=mutual(b,c,d)+mutual(c,d,b)
            terms=[(2*k*v,t,j)for v,t,j in ing+extra]+[(2*v,t,j)for v,t,j in small]+[(k*(k-1)*v,t,j)for v,t,j in defect]
            add(terms,['Matus5',family,cut['atoms'],z,count,k])
        else:
            p,q,r,s=map(atom,cut['atoms'])
            terms=[(2*v,t,k)for v,t,k in mutual(p,q,r)]+mutual(p,q,s)+mutual(r,s)+[(-v,t,k)for v,t,k in mutual(p,q)]+mutual(p,r,q)+mutual(q,r,p)
            add(terms,['ZY',cut['atoms'],z,count])
    items=list(sources);rr=[];cc=[];vv=[]
    for i,(row,b)in enumerate(items):
        for j,v in row:rr.append(i);cc.append(j);vv.append(v)
    matrix=coo_matrix((vv,(rr,cc)),shape=(len(items),n)).tocsr()
    return dict(free=free,n=n,items=items,labels=[sources[item]for item in items],A=matrix,b=np.array([b for row,b in items]),expression=expression)

def run(args):
    start=time.monotonic();cuts=json.loads(Path(args.cuts).read_text())['cuts']if args.cuts else [];md=model(args.copies,cuts);n=md['n'];c=np.zeros(n);c[0]=1
    print('Exchangeable model built',args.copies,n,len(md['items']),'seconds',round(time.monotonic()-start,2),flush=True)
    sol=linprog(c,A_ub=md['A'],b_ub=md['b'],bounds=(0,None),method='highs',options={'time_limit':90,'dual_feasibility_tolerance':1e-9,'primal_feasibility_tolerance':1e-9})
    out=dict(description=__doc__,copies=args.copies,status=int(sol.status),message=sol.message,free=md['free'],seconds=time.monotonic()-start)
    if sol.success:
        x=[F(float(v)).limit_denominator(10000000)for v in sol.x];y=[F(float(-v)).limit_denominator(10000000)for v in sol.ineqlin.marginals]
        aty=[F(0)]*n
        for (row,b),w in zip(md['items'],y):
            if w:
                for j,v in row:aty[j]+=v*w
        exact=all(v>=0 for v in x+y)and all(sum(v*x[j]for j,v in row)<=b for row,b in md['items'])and all(v>=(-1 if j==0 else 0)for j,v in enumerate(aty))and sum(F(b)*w for (row,b),w in zip(md['items'],y))==-x[0]
        out.update(bound=str(x[0]),exact=exact,primal=list(map(str,x)),dual=[[label,str(w)]for label,w in zip(md['labels'],y)if w])
        print('Exchangeable',args.copies,x[0],float(x[0]),'exact',exact,'terms',len(out['dual']),'seconds',round(time.monotonic()-start,2),flush=True)
    else:print(sol.message,flush=True)
    if cuts:out['ZY_cuts']=cuts
    Path(args.output or Path(__file__).with_name(f'exchangeable_{args.copies}.json')).write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--copies',type=int,default=4);p.add_argument('--cuts');p.add_argument('--output');run(p.parse_args())
