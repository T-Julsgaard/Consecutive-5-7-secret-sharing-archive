"""Full joint Shannon time chain with all32 exact entropy recurrences.

Source joint validity uses fresh copies over the entire original profile
before each Lemma6 reduction; it does not reduce nested z_i directly.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import argparse,json,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path[:0]=[str(ROOT/'.deps'),str(ROOT/'entropy')]
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from shannon import NONEMPTY,canonical,authorized

def run(stages,output,stationary=False,additional_inequalities=(),auxiliary_dependencies=()):
    started=time.monotonic();total=8+stages+len(auxiliary_dependencies);full=(1<<total)-1;all_aux=((1<<stages)-1)<<8
    def close(mask):
        while True:
            old=mask
            if authorized(mask&127):mask|=128
            if mask&all_aux:mask|=22
            if mask&55==55:mask|=all_aux
            if stationary and mask&((1<<(7+stages))|(1<<(6+stages))):mask|=(1<<(7+stages))|(1<<(6+stages))
            for j,(determines,contained) in enumerate(auxiliary_dependencies):
                bit=1<<(8+stages+j)
                if mask&bit:mask|=contained
                if mask&determines==determines:mask|=bit
            if mask==old:return mask
    known={}
    for mask in range(256):
        p=mask&127;row={NONEMPTY.index(canonical(p)):1} if p else {}
        value=row,int(bool(mask&128) and not authorized(p));key=close(mask)
        if key in known:assert known[key]==value
        known[key]=value
    free=sorted({close(mask) for mask in range(full+1)}-set(known));index={s:17+i for i,s in enumerate(free)};n=17+len(free)
    def h(mask):
        key=close(mask);return known[key] if key in known else ({index[key]:1},0)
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
    for stage in range(1,stages+1):
        u=1<<(7+stage);previous=22 if stage==1 else 1<<(6+stage)
        for other,given in[(23,54),(54,23)]:
            add([(1,u|given),(-1,given)]+[(-stage*v,s) for v,s in mi(86,other,given)],['leak',stage,other,given],sign=1)
        terms=mi(23,54,u)+[(-v,s) for v,s in mi(23,54,86|previous)]
        add(terms,['recurrence+',stage],sign=1);add(terms,['recurrence-',stage],sign=-1)
        for t in range(56):
            if t&55!=t:continue
            terms=[(1,t|u),(-1,t|86|previous),(1,119),(-1,55)]
            add(terms,['exact+',stage,t],sign=1);add(terms,['exact-',stage,t],sign=-1)
    for terms,label in additional_inequalities:
        add(terms,label)
    rr=[];cc=[];vv=[];items=list(sources)
    for i,(row,b) in enumerate(items):
        for j,v in row:rr.append(i);cc.append(j);vv.append(float(v))
    A=coo_matrix((vv,(rr,cc)),shape=(len(items),n)).tocsr();b=[item[1] for item in items];labels=[sources[item] for item in items]
    print('Jointchainbuilt',stages,n,len(b),f'{time.monotonic()-started:.1f}s',flush=True)
    c=np.zeros(n);c[0]=1;sol=linprog(c,A_ub=A,b_ub=list(map(float,b)),bounds=(0,None),method='highs',options={'time_limit':90})
    if not sol.success:
        print(sol.message,flush=True);return
    x=[F(float(v)).limit_denominator(10000000) for v in sol.x];y=[F(float(-v)).limit_denominator(10000000) for v in sol.ineqlin.marginals]
    exact=all(v>=0 for v in x+y) and all(sum(v*x[j] for j,v in row)<=bb for (row,bb) in items)
    aty=[F(0)]*n
    for (row,bb),v in zip(items,y):
        if v:
            for j,a in row:aty[j]+=a*v
    exact &= all(v>=(-1 if j==0 else 0) for j,v in enumerate(aty)) and sum(a*v for a,v in zip(b,y))==-x[0]
    data={'description':__doc__,'stages':stages,'stationary':stationary,'bound':str(x[0]),'exact':bool(exact),'free_auxiliary_sets':free,
        'primal':list(map(str,x)),'dual':[[labels[i],str(v)] for i,v in enumerate(y) if v],'elapsed':time.monotonic()-started}
    if additional_inequalities:
        data['additional_inequalities']=[{'terms':terms,'label':label}for terms,label in additional_inequalities]
    if auxiliary_dependencies:
        data['auxiliary_dependencies']=list(auxiliary_dependencies)
    Path(output).write_text(json.dumps(data,indent=2)+'\n');print('Jointchain',stages,x[0],float(x[0]),'exact',exact,'terms',len(data['dual']),flush=True)
    return data

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--stages',type=int,default=3);p.add_argument('--output');p.add_argument('--stationary',action='store_true');args=p.parse_args()
    assert not args.stationary or args.stages>=2
    run(args.stages,args.output or str(Path(__file__).with_name(f'joint_exact_{args.stages}{"_stationary" if args.stationary else ""}.json')),args.stationary)
