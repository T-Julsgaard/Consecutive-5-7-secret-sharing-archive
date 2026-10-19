"""Couple individually tightened conditional-copy families on rotated bases.

Every original spectator is retained. Permutation symmetry is imposed only
within each family. Source recurrences have zero counts in other families;
unconditional information inequalities may be conditioned on other copies.
"""
import os
os.environ['OMP_NUM_THREADS']='1';os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
from itertools import combinations,product
from fractions import Fraction as F
from collections import defaultdict
import argparse,json,time,sys
ROOT=Path(__file__).resolve().parents[1];sys.path[:0]=[str(ROOT/'.deps'),str(ROOT/'entropy')]
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from shannon import NONEMPTY,canonical,authorized

def rotate(t,s):return(t&128)|sum(1<<((i+s)%7)for i in range(7)if t>>i&1)

def build(rotations,m,add_cuts=True):
    supports=[rotate(55,r)for r in rotations];targets=[rotate(64,r)for r in rotations];d=len(rotations);zero=(0,)*d
    counts=list(product(range(m+1),repeat=d))
    def close(t,k):
        if authorized(t&127):t|=128
        return(t,*tuple(0 if t&mask==mask else n for mask,n in zip(supports,k)))
    known={}
    for t in range(256):
        p=t&127;known[close(t,zero)]=({NONEMPTY.index(canonical(p)):1}if p else{},int(bool(t&128)and not authorized(p)))
    free=sorted({close(t,k)for t in range(256)for k in counts}-set(known));index={key:17+i for i,key in enumerate(free)};n=17+len(free)
    affine={}
    for t in range(256):
        for k in counts:
            key=close(t,k);affine[t,k]=known[key]if key in known else({index[key]:1},0)
    def expression(terms):
        row=defaultdict(int);c=0
        for coefficient,t,k in terms:
            rr,cc=affine[t,tuple(k)];c+=coefficient*cc
            for j,v in rr.items():row[j]+=coefficient*v
        return {j:v for j,v in row.items()if v},c
    sources={}
    def add(terms,label,sign=-1):
        rr,c=expression(terms);key=tuple(sorted((j,sign*v)for j,v in rr.items())), -sign*c
        if key[0]or key[1]<0:sources.setdefault(key,label)
    def inc(k,j,num=1):return tuple(a+(num if i==j else 0)for i,a in enumerate(k))
    full=(m,)*d
    for i in range(8):add([(1,255,full),(-1,255^(1<<i),full)],['H',i])
    for i,j in combinations(range(8),2):
        for t in range(256):
            if t&((1<<i)|(1<<j)):continue
            for k in counts:add([(1,t|1<<i,k),(1,t|1<<j,k),(-1,t,k),(-1,t|1<<i|1<<j,k)],['Ioo',i,j,t,k])
    for f in range(d):
        for k in counts:
            if k[f]>=m:continue
            kp=inc(k,f)
            for i in range(8):
                for t in range(256):
                    if t>>i&1:continue
                    add([(1,t|1<<i,k),(1,t,kp),(-1,t,k),(-1,t|1<<i,kp)],['Iov',i,f,t,k])
            if k[f]+2<=m:
                kpp=inc(k,f,2)
                for t in range(256):add([(2,t,kp),(-1,t,k),(-1,t,kpp)],['Ivv',f,t,k])
            for g in range(f+1,d):
                if k[g]>=m:continue
                kg=inc(k,g);kfg=inc(kp,g)
                for t in range(256):add([(1,t,kp),(1,t,kg),(-1,t,k),(-1,t,kfg)],['Icross',f,g,t,k])
        for amount in range(1,m+1):
            k=inc(zero,f,amount);previous=inc(zero,f,amount-1);M=supports[f];a=targets[f]
            for t in range(128):
                if t&M!=t:continue
                terms=[(1,t,k),(-1,t|a,previous),(1,M|a,zero),(-1,M,zero)]
                add(terms,['copy+',f,t,amount],1);add(terms,['copy-',f,t,amount],-1)
    cut_records=[]
    if add_cuts:
        old=json.loads((ROOT/'research_sprint1/cuts_joint_matus5.json').read_text())['cuts']
        for f,shift in enumerate(rotations):
            for cut in old:
                nc=len({i for i in cut['atoms']if i>=8});own=cut['conditioner_copies']
                if own+nc>m:continue
                z=rotate(cut['conditioner_original'],shift)
                def atom(i):return(rotate(1<<i,shift),0)if i<8 else(0,1<<(i-8))
                def join(*parts):
                    a=b=0
                    for x,y in parts:a|=x;b|=y
                    return a,b
                for other in counts:
                    if other[f]:continue
                    base=list(other);base[f]=own
                    def hh(coef,pair):
                        t,k=pair;kk=base.copy();kk[f]+=k.bit_count();return coef,t|z,tuple(kk)
                    def mi(a,b,c=(0,0)):
                        return[hh(1,join(a,c)),hh(1,join(b,c)),hh(-1,join(a,b,c)),hh(-1,c)]
                    def scale(v,terms):return[(v*a,t,k)for a,t,k in terms]
                    if cut.get('family'):
                        a,b,c,dd,e=map(atom,cut['atoms']);q=cut['k'];family=cut['family']
                        ing=mi(c,dd,a)+mi(c,dd,b)+mi(a,b)+scale(-1,mi(c,dd))
                        if family=='i':extra=mi(a,c,e)+mi(a,e,c);small=mi(c,e,a);defect=mi(a,dd,c)+mi(a,c,dd)
                        elif family=='ii':extra=mi(b,c,e)+mi(c,e,b);small=mi(b,e,c);defect=mi(b,c,dd)+mi(c,dd,b)
                        else:extra=mi(c,dd,e)+mi(c,e,dd);small=mi(dd,e,c);defect=mi(b,c,dd)+mi(c,dd,b)
                        terms=scale(2*q,ing+extra)+scale(2,small)+scale(q*(q-1),defect)
                    else:
                        p,q,r,s=map(atom,cut['atoms']);terms=scale(2,mi(p,q,r))+mi(p,q,s)+mi(r,s)+scale(-1,mi(p,q))+mi(p,r,q)+mi(q,r,p)
                    label=['information',f,cut,list(other)];add(terms,label);cut_records.append(label)
    items=list(sources);rr=[];cc=[];vv=[]
    for i,(row,b)in enumerate(items):
        for j,v in row:rr.append(i);cc.append(j);vv.append(v)
    A=coo_matrix((vv,(rr,cc)),shape=(len(items),n)).tocsr()
    return dict(n=n,free=free,affine=affine,items=items,labels=[sources[item]for item in items],A=A,b=np.array([b for row,b in items]),cuts=cut_records)

def run(args):
    started=time.monotonic();rots=list(map(int,args.rotations.split(',')));md=build(rots,args.copies,not args.shannon_only);n=md['n'];c=np.zeros(n);c[0]=1
    print('Coupled built',rots,args.copies,n,len(md['items']),'seconds',round(time.monotonic()-started,2),flush=True)
    bounds=[(0,None)]*n
    if args.fixed_face:
        face=[F(v,33)for v in (50,100,100,150,100,150,200,150,150,200,200,250,192,234,234,267,267)]
        bounds[:17]=[(float(v),float(v))for v in face]
        c[:]=0
        if args.simple_profile:c[17:]=1
    sol=linprog(c,A_ub=md['A'],b_ub=md['b'],bounds=bounds,method=args.method,options={'time_limit':args.time_limit,'dual_feasibility_tolerance':1e-9,'primal_feasibility_tolerance':1e-9})
    out=dict(description=__doc__,rotations=rots,copies=args.copies,status=int(sol.status),message=sol.message,free=md['free'],added_information_rows=md['cuts'],fixed_face=args.fixed_face,method=args.method,time_limit=args.time_limit,simple_profile=args.simple_profile)
    if sol.success:
        exact=False
        for maxden in(1000,100000,10000000):
            x=[F(float(v)).limit_denominator(maxden)for v in sol.x]
            # Fixed-face optimization is only a primal search. Its bound
            # multipliers and auxiliary objective are not a universal dual.
            y=[] if args.fixed_face else [F(float(-v)).limit_denominator(maxden)for v in sol.ineqlin.marginals]
            aty=[F(0)]*n
            for (row,b),w in zip(md['items'],y):
                if w:
                    for j,v in row:aty[j]+=v*w
            primal=all(v>=0 for v in x)and all(sum(v*x[j]for j,v in row)<=b for row,b in md['items'])and(not args.fixed_face or x[:17]==face)
            dual=not args.fixed_face and all(v>=0 for v in y)and all(v>=(-1 if j==0 else 0)for j,v in enumerate(aty))and sum(F(b)*w for (row,b),w in zip(md['items'],y))==-x[0]
            if primal and (dual or args.fixed_face):exact=True;break
        out.update(bound=str(x[0]),exact=exact,primal_exact=primal,dual_exact=dual,primal=list(map(str,x)),dual=[[label,str(w)]for label,w in zip(md['labels'],y)if w])
        out['verification_scope']='primal feasibility only' if args.fixed_face else 'primal and original-objective dual'
        out['profile']=[[t,*k,str(sum(F(v)*x[j]for j,v in md['affine'][t,k][0].items())+md['affine'][t,k][1])]for t in range(256)for k in product(range(args.copies+1),repeat=len(rots))]
        print('Coupled',rots,args.copies,x[0],float(x[0]),'exact',exact,'dualterms',len(out['dual']),flush=True)
    else:print(sol.message,flush=True)
    out['seconds']=time.monotonic()-started
    path=Path(__file__).with_name('coupled_'+'_'.join(map(str,rots))+f'_m{args.copies}'+('_shannon'if args.shannon_only else'')+('_face'if args.fixed_face else'')+('_simple'if args.simple_profile else'')+('_'+args.method if args.fixed_face else'')+'.json');path.write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--rotations',default='0,3');p.add_argument('--copies',type=int,default=3);p.add_argument('--shannon-only',action='store_true');p.add_argument('--fixed-face',action='store_true');p.add_argument('--simple-profile',action='store_true');p.add_argument('--method',choices=['highs','highs-ipm','highs-ds'],default='highs');p.add_argument('--time-limit',type=float,default=90);run(p.parse_args())
