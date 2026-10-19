"""Bounded aggregate-triple conditional-extension search (discovery only).

All old eight variables remain spectators. E is a literal common subtuple
of the perfectness closures of x,y. No generic common-information premise
is used. Float discoveries must be exact-certified independently.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import argparse,json,sys,time
ROOT=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(ROOT/'.deps'),str(ROOT/'entropy')]
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix,vstack
from shannon import canonical,NONEMPTY,authorized,transform

def perfect_close(mask):
    return mask|128 if authorized(mask&127) else mask

def mutual(a,b,c=0):
    return [(1,a|c),(1,b|c),(-1,c),(-1,a|b|c)]

def model(x,y):
    x=perfect_close(x);y=perfect_close(y);e=x&y;xy=x|y
    def close(mask):
        while True:
            old=mask;mask=perfect_close(mask)
            if mask&256:mask|=e
            if mask&xy==xy:mask|=256
            if mask==old:return mask
    known={}
    for mask in range(256):
        p=mask&127;value=({NONEMPTY.index(canonical(p)):F(1)} if p else {},F(bool(mask&128) and not authorized(p)))
        key=close(mask)
        if key in known:assert known[key]==value
        known[key]=value
    free=sorted({close(mask) for mask in range(512)}-set(known));idx={s:17+i for i,s in enumerate(free)}
    def h(mask):
        key=close(mask)
        return known[key] if key in known else ({idx[key]:F(1)},F(0))
    def expr(terms):
        row=defaultdict(F);b=F(0)
        for factor,mask in terms:
            r,c=h(mask);b+=factor*c
            for j,v in r.items():row[j]+=factor*v
        return {j:v for j,v in row.items() if v},b
    rows={}
    def add(terms,label):
        row,c=expr(terms);key=(tuple(sorted((j,-v) for j,v in row.items())),c)
        if row or c<0:rows.setdefault(key,label)
    for i in range(9):add([(1,511),(-1,511^(1<<i))],['H',i])
    for i,j in combinations(range(9),2):
        rest=511^(1<<i)^(1<<j);c=rest
        while True:
            add(mutual(1<<i,1<<j,c),['I',i,j,c])
            if c==0:break
            c=(c-1)&rest
    rr=[];cc=[];vv=[];bs=[];labels=[];exactrows=[]
    for i,((row,b),label) in enumerate(rows.items()):
        for j,v in row:rr.append(i);cc.append(j);vv.append(float(v))
        bs.append(b);labels.append(label);exactrows.append(dict(row))
    n=17+len(free);mat=coo_matrix((vv,(rr,cc)),shape=(len(bs),n)).tocsr()
    return dict(x=x,y=y,e=e,xy=xy,free=free,n=n,expr=expr,A=mat,b=bs,labels=labels,rows=exactrows)

def extension(m,a,k,lam):
    x,y,e=m['x'],m['y'],m['e'];a=perfect_close(a)
    terms=mutual(a,x|y,256)
    terms +=[(lam,256|x),(-lam,x),(lam,256|y),(-lam,y)]
    coef=1+lam*F(k-1,2)
    terms +=[(-coef*v,s) for v,s in mutual(a,x,y)+mutual(a,y,x)]
    terms +=[(-F(v,k),s) for v,s in mutual(x,y,e)]
    return m['expr'](terms)

def solve(m,a,k=4,lam=F(1),fixed=None):
    row,c=extension(m,a,k,lam);dense=np.zeros(m['n'])
    for j,v in row.items():dense[j]=float(v)
    A=vstack([m['A'],coo_matrix(dense.reshape(1,-1))]).tocsr()
    b=list(map(float,m['b']))+[-float(c)]
    objective=np.zeros(m['n']);objective[0]=1
    bounds=[(float(v),float(v)) for v in fixed]+[(0,None)]*(m['n']-17) if fixed is not None else (0,None)
    sol=linprog(objective,A_ub=A,b_ub=b,bounds=bounds,method='highs',options={'time_limit':90})
    return sol,row,c

def canontriple(a,x,y):
    def tr(z,s,r):return transform(z&127,s,r)|(z&128)
    return min((tr(a,s,r),*sorted((tr(x,s,r),tr(y,s,r)))) for s in range(7) for r in(-1,1))

def main(args):
    start=time.monotonic();old=json.loads((ROOT/'robust_round4/entropy/sharpened_k_4.json').read_text());fixed=list(map(F,old['primal'][:17]))
    def h(mask):
        p=mask&127
        return (fixed[NONEMPTY.index(canonical(p))] if p else 0)+int(bool(mask&128) and not authorized(p))
    def val(terms):return sum(v*h(s) for v,s in terms)
    # All genuine distinct common-core-plus-singleton triples, including S.
    candidates={}
    for e in range(256):
        available=[1<<i for i in range(8) if not e>>i&1]
        if len(available)<3:continue
        for dx,dy in combinations(available,2):
            x,y=perfect_close(e|dx),perfect_close(e|dy)
            if x==y:continue
            for da in available:
                if da in(dx,dy):continue
                a=perfect_close(e|da);key=canontriple(a,x,y)
                if key in candidates:continue
                d=val(mutual(a,x,y)+mutual(a,y,x));j=val(mutual(x,y,x&y))
                if j<=0 or d>F(args.max_defect):continue
                candidates[key]=(float(d/j),d,j)
    if args.broad:
        groups=sorted({perfect_close(s) for s in range(1,256)})
        transformed={z:[transform(z&127,s,r)|(z&128) for s in range(7) for r in(-1,1)] for z in groups}
        hv=np.array([float(h(s)) for s in range(256)]);aa=np.array(groups)
        pairs=[]
        for x,y in combinations(groups,2):
            if x&y in(x,y):continue
            if (x,y)!=min(tuple(sorted((u,v))) for u,v in zip(transformed[x],transformed[y])):continue
            pairs.append((x,y))
        for x,y in pairs:
            e=x&y;j=h(x)+h(y)-h(x|y)-h(e)
            if j<=0:continue
            defect=hv[aa|y]+hv[x|y]-hv[y]-hv[aa|x|y]+hv[aa|x]+hv[x|y]-hv[x]-hv[aa|x|y]
            screen=hv[aa|e]+hv[x|y]-hv[e]-hv[aa|x|y]
            for pos in np.flatnonzero((defect<=float(F(args.max_defect))+1e-9)&(screen>1e-9)):
                a=groups[pos]
                key=min((u,*sorted((v,w))) for u,v,w in zip(transformed[a],transformed[x],transformed[y]))
                if key in candidates:continue
                d=val(mutual(a,x,y)+mutual(a,y,x));candidates[key]=(float(d/j),d,j)
    ordered=sorted(candidates,key=lambda key:(candidates[key][0],key))
    if args.limit:ordered=ordered[:args.limit]
    print('candidate_count',len(candidates),'selected',len(ordered),flush=True)
    records=[];cache={};better=[]
    for index,(a,x,y) in enumerate(ordered):
        if time.monotonic()-start>args.seconds:break
        if (x,y) not in cache:cache[x,y]=model(x,y)
        m=cache[x,y]
        for k in args.k:
            sol,row,c=solve(m,a,k,F(1),fixed)
            status='feasible' if sol.success else sol.message
            rec=dict(a=a,x=x,y=y,e=m['e'],k=k,d=str(candidates[a,x,y][1]),J=str(candidates[a,x,y][2]),status=status)
            if not sol.success and sol.status==2:
                res,_,_=solve(m,a,k,F(1));rec['bound']=float(res.fun) if res.success else res.message
                better.append(rec);print('VIOLATION',rec,flush=True)
            records.append(rec)
        if index%20==0:print('progress',index,'/',len(ordered),'elapsed',round(time.monotonic()-start,1),flush=True)
    result=dict(description=__doc__,candidate_count=len(ordered),tested=len(records),seconds=time.monotonic()-start,records=records,violations=better)
    Path(args.output).write_text(json.dumps(result,indent=2)+'\n')
    print('DONE',len(records),'violations',len(better),'seconds',result['seconds'],flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--seconds',type=int,default=540);p.add_argument('--max-defect',default='1/2');p.add_argument('--k',type=int,nargs='+',default=[3,4,5]);p.add_argument('--broad',action='store_true');p.add_argument('--limit',type=int,default=0);p.add_argument('--output',default=str(Path(__file__).with_name('aggregate_scan.json')));main(p.parse_args())
