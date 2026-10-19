"""Unsymmetrized entropy tests for a restricted seven-share alphabet pattern.

No original or auxiliary symmetry is imposed. Seven separate AE extensions
share the same 127 original participant entropy coordinates. Numerical LP
values are exploratory until a separate exact logarithmic certificate exists.
"""
import os
os.environ['OMP_NUM_THREADS']='1';os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
from itertools import combinations
from collections import defaultdict
from math import log2
from fractions import Fraction as F
import argparse,json,time,sys
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'.deps'))
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

def auth(m):return any(all(m>>(s+i)%7&1 for i in range(5))for s in range(7))
def rot(m,t):return sum(1<<((i+t)%7)for i in range(7)if m>>i&1)

def main(args):
    start=time.monotonic();pattern=list(map(int,args.pattern.split(',')));assert len(pattern)==7
    coords={('original',m):m-1 for m in range(1,128)};rows={};labels=[]
    def add(row,c,label):
        key=tuple(sorted((j,v)for j,v in row.items()if v)),c
        if key[0]or c<0:rows.setdefault(key,label)
    for shift in range(7 if args.robust else 1):
        E,M,B,C,A=[rot(m,shift)for m in(22,55,23,54,86)]
        n=9 if args.robust else 8;full=(1<<n)-1
        def close(m):
            old=-1
            while old!=m:
                old=m
                if auth(m&127):m|=128
                if args.robust:
                    if m&256:m|=E
                    if m&M==M:m|=256
            return m
        known={}
        for m in range(256):
            p=m&127;known[close(m)]=({p-1:1}if p else{},2*int(bool(m&128)and not auth(p)))
        def h(m):
            m=close(m)
            if m in known:return known[m]
            key=('aux',shift,m)
            if key not in coords:coords[key]=len(coords)
            return {coords[key]:1},0
        def expr(terms):
            row=defaultdict(int);c=0
            for coef,m in terms:
                d,b=h(m);c+=coef*b
                for j,v in d.items():row[j]+=coef*v
            return {j:v for j,v in row.items()if v},c
        def inequality(terms,label):
            d,c=expr(terms);add({j:-v for j,v in d.items()},c,[shift,*label])
        def mi(p,q,z=0):return [(1,p|z),(1,q|z),(-1,p|q|z),(-1,z)]
        for i in range(n):inequality([(1,full),(-1,full^(1<<i))],['H',i])
        for i,j in combinations(range(n),2):
            rest=full^(1<<i)^(1<<j);z=rest
            while True:
                inequality(mi(1<<i,1<<j,z),['I',i,j,z])
                if not z:break
                z=(z-1)&rest
        if args.robust:
            defect=mi(A,B,C)+mi(A,C,B);residual=mi(A,B|C,256);leaks=[(1,256|B),(-1,B),(1,256|C),(-1,C)]
            k=args.k
            inequality([(k*(k+1)*v,m)for v,m in defect]+[(2*v,m)for v,m in mi(B,C,E)]+[(-2*k*v,m)for v,m in residual+leaks],['robust',k])
    slack=len(coords);items=list(rows);rr=[];cc=[];vv=[];rhs=[]
    for i,(row,b)in enumerate(items):
        for j,v in row:rr.append(i);cc.append(j);vv.append(v)
        rhs.append(float(b))
    for i,q in enumerate(pattern):
        r=len(rhs);rr.extend((r,r));cc.extend(((1<<i)-1,slack));vv.extend((1,-1));rhs.append(log2(q))
    matrix=coo_matrix((vv,(rr,cc)),shape=(len(rhs),slack+1)).tocsr();objective=np.zeros(slack+1);objective[slack]=1
    sol=linprog(objective,A_ub=matrix,b_ub=rhs,bounds=[(0,None)]*slack+[(None,None)],method='highs',options={'time_limit':90})
    out=dict(description=__doc__,pattern=pattern,robust=args.robust,k=args.k,variables=slack+1,rows=len(rhs),status=int(sol.status),message=sol.message,seconds=time.monotonic()-start)
    if sol.success:
        weights=[F(float(-t)).limit_denominator(1000000)for t in sol.ineqlin.marginals]
        aty=[F(0)]*(slack+1)
        for (row,b),w in zip(items,weights):
            for j,v in row:aty[j]+=v*w
        for i in range(7):aty[(1<<i)-1]+=weights[len(items)+i];aty[slack]-=weights[len(items)+i]
        exact=all(w>=0 for w in weights)and all(aty[j]>=0 for j in range(slack))and aty[slack]==-1
        out.update(minimum_slack=float(sol.fun),original_primal=list(map(float,sol.x[:127])),dual=list(map(float,sol.ineqlin.marginals)),exact_dual=exact,
          shannon_dual=[[rows[item],str(w)]for item,w in zip(items,weights)if w],
          alphabet_dual=[[i,str(weights[len(items)+i])]for i in range(7)if weights[len(items)+i]],
          exact_constant=str(-sum(F(item[1])*w for item,w in zip(items,weights))))
    dest=Path(__file__).with_name('alphabet_'+('_robust'if args.robust else'_shannon')+f'_k{args.k}_'+args.pattern.replace(',','_')+'.json');dest.write_text(json.dumps(out,indent=2)+'\n')
    print('Alphabet',pattern,args.robust,args.k,'slack',out.get('minimum_slack'),'status',sol.status,'seconds',round(out['seconds'],2),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--pattern',default='6,9,8,9,8,9,9');p.add_argument('--robust',action='store_true');p.add_argument('--k',type=int,default=4);main(p.parse_args())
