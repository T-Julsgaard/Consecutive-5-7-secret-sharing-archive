"""Joint rotated approximate-common-part auxiliaries with sharp finite-k bounds."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import argparse,json,sys,time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'entropy'))
from shannon import NONEMPTY,canonical,authorized,transform

def run(shifts,output,k=4):
    started=time.monotonic();families=[[transform(s,t,1) for s in(22,23,54,86)] for t in shifts];total=8+len(shifts);full=(1<<total)-1
    def close(mask):
        while True:
            old=mask
            if authorized(mask&127):mask|=128
            for j,(e,b,c,a) in enumerate(families):
                if mask&(1<<(8+j)):mask|=e
                if mask&(b|c)==b|c:mask|=1<<(8+j)
            if mask==old:return mask
    known={}
    for mask in range(256):
        p=mask&127;row={NONEMPTY.index(canonical(p)):1} if p else {}
        value=row,int(bool(mask&128) and not authorized(p));key=close(mask)
        if key in known:assert known[key]==value
        known[key]=value
    free=sorted({close(mask) for mask in range(full+1)}-set(known));index={s:17+i for i,s in enumerate(free)};n=17+len(free)
    def h(mask):
        key=close(mask);return known[key] if key in known else({index[key]:1},0)
    def expr(terms):
        row=defaultdict(F);constant=F(0)
        for factor,mask in terms:
            a,b=h(mask);constant+=factor*b
            for j,v in a.items():row[j]+=factor*v
        return {j:v for j,v in row.items() if v},constant
    sources={}
    def add(terms,label,sign=-1):
        a,b=expr(terms);key=tuple(sorted((j,sign*v) for j,v in a.items())), -sign*b
        if key[0] or key[1]<0:sources.setdefault(key,label)
    def mi(a,b,c=0):return[(1,a|c),(1,b|c),(-1,a|b|c),(-1,c)]
    for i in range(total):add([(1,full),(-1,full^(1<<i))],['H',i])
    for i,j in combinations(range(total),2):
        rest=full^(1<<i)^(1<<j);c=rest
        while True:
            add(mi(1<<i,1<<j,c),['I',i,j,c])
            if c==0:break
            c=(c-1)&rest
    for j,(e,b,c,a) in enumerate(families):
        u=1<<(8+j);coef=F(k+1,2)
        terms=mi(a,b|c,u)+[(1,b|u),(-1,b),(1,c|u),(-1,c)]
        terms +=[(-coef*v,s) for v,s in mi(a,b,c)+mi(a,c,b)]
        terms +=[(-F(v,k),s) for v,s in mi(b,c,e)]
        add(terms,['combined',j,k],sign=1)
    rr=[];cc=[];vv=[];items=list(sources)
    for i,(row,b) in enumerate(items):
        for j,v in row:rr.append(i);cc.append(j);vv.append(float(v))
    A=coo_matrix((vv,(rr,cc)),shape=(len(items),n)).tocsr();b=[item[1] for item in items];labels=[sources[item] for item in items]
    print('Rotatedbuilt',shifts,n,len(b),f'{time.monotonic()-started:.1f}s',flush=True)
    c=np.zeros(n);c[0]=1;sol=linprog(c,A_ub=A,b_ub=list(map(float,b)),bounds=(0,None),method='highs',options={'time_limit':90})
    if not sol.success:print(sol.message,flush=True);return
    x=[F(float(v)).limit_denominator(10000000) for v in sol.x];y=[F(float(-v)).limit_denominator(10000000) for v in sol.ineqlin.marginals]
    exact=all(v>=0 for v in x+y) and all(sum(v*x[j] for j,v in row)<=bb for row,bb in items)
    aty=[F(0)]*n
    for (row,bb),v in zip(items,y):
        if v:
            for j,a in row:aty[j]+=a*v
    exact &= all(v>=(-1 if j==0 else 0) for j,v in enumerate(aty)) and sum(a*v for a,v in zip(b,y))==-x[0]
    data={'description':__doc__,'shifts':shifts,'families':families,'k':k,'bound':str(x[0]),'exact':bool(exact),'free_auxiliary_sets':free,
        'primal':list(map(str,x)),'dual':[[labels[i],str(v)] for i,v in enumerate(y) if v],'elapsed':time.monotonic()-started}
    Path(output).write_text(json.dumps(data,indent=2)+'\n');print('Rotated',shifts,x[0],float(x[0]),'exact',exact,'terms',len(data['dual']),flush=True)
    return data

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--shifts',default='0,1');p.add_argument('--output');args=p.parse_args();shifts=list(map(int,args.shifts.split(',')))
    run(shifts,args.output or str(Path(__file__).with_name('rotated_'+args.shifts.replace(',','_')+'.json')))
