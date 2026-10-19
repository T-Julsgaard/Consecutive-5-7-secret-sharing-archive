"""Joint unreduced source copies and reduced auxiliaries, fixed original profile.

No nesting of reduced W_i is assumed. Every original spectator joint enters
the AK reduction equality; the source-copy joint remains in the Shannon cone.
"""
import os
os.environ['OMP_NUM_THREADS']='1'
os.environ['OPENBLAS_NUM_THREADS']='1'
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from math import lcm
import argparse,json,sys,time
ROOT=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(ROOT/'.deps'),str(ROOT/'entropy')]
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from shannon import NONEMPTY,canonical,authorized

def run(stages,output,last_only=False,variable=False,symmetric=False):
    start=time.monotonic();ws=[stages] if last_only else list(range(1,stages+1))
    total=8+stages+len(ws);full=(1<<total)-1
    copies=[1<<(8+i) for i in range(stages)]
    aux={stage:1<<(8+stages+j) for j,stage in enumerate(ws)}
    allw=sum(aux.values());source=ROOT/'robust_round5/entropy/joint_exact_6_stationary.json'
    base=list(map(F,json.loads(source.read_text())['primal'][:17]));scale=1 if variable else 33
    def close(mask):
        while True:
            old=mask
            if authorized(mask&127):mask|=128
            if mask&allw:mask|=22
            if mask&55==55:mask|=allw
            if old==mask:
                if symmetric:
                    count=(mask&sum(copies)).bit_count()
                    mask=(mask&~sum(copies))|sum(copies[:count])
                return mask
    known={}
    for mask in range(256):
        p=mask&127;secret=int(bool(mask&128) and not authorized(p))
        known[close(mask)]=({NONEMPTY.index(canonical(p)):1} if variable and p else {},
            secret if variable else int(scale*(secret+(base[NONEMPTY.index(canonical(p))] if p else 0))))
    free=sorted({close(mask)for mask in range(full+1)}-set(known))
    offset=17 if variable else 0;index={m:offset+i for i,m in enumerate(free)};n=len(free)+offset
    def h(mask):
        key=close(mask)
        return known[key] if key in known else ({index[key]:1},0)
    ub={};eq={}
    def add(terms,label,equality=False):
        row={};constant=0
        for factor,mask in terms:
            a,b=h(mask);constant+=factor*b
            for j,v in a.items():row[j]=row.get(j,0)+factor*v
        row=tuple(sorted((j,-v)for j,v in row.items()if v));bound=constant
        if equality:
            if row and row[0][1]<0:row=tuple((j,-v)for j,v in row);bound=-bound
            if row or bound:eq.setdefault((row,bound),label)
        elif row or bound<0:ub.setdefault((row,bound),label)
    def mi(a,b,c=0):return[(1,a|c),(1,b|c),(-1,a|b|c),(-1,c)]
    for i in range(total):add([(1,full),(-1,full^(1<<i))],['H',i])
    if symmetric:
        ordinary=list(range(8))+list(range(8+stages,total))
        pairs=list(combinations(ordinary,2))+[(i,8)for i in ordinary]+([(8,9)]if stages>=2 else [])
        for i,j in pairs:
            nonr=[k for k in ordinary if k not in(i,j)];availr=[r for r in copies if r not in(1<<i,1<<j)]
            for subset in range(1<<len(nonr)):
                given=sum(1<<k for t,k in enumerate(nonr)if subset>>t&1)
                for count in range(len(availr)+1):
                    context=given|sum(availr[:count]);add(mi(1<<i,1<<j,context),['I',i,j,context])
    else:
        for i,j in combinations(range(total),2):
            rest=full^(1<<i)^(1<<j);given=rest
            while True:
                add(mi(1<<i,1<<j,given),['I',i,j,given])
                if not given:break
                given=(given-1)&rest
    prev=0
    for i,r in enumerate(copies,1):
        copybase=55|prev;subset=copybase
        while True:
            add([(1,subset|r),(-1,subset|64)],['copy_marginal',i,subset],True)
            if not subset:break
            subset=(subset-1)&copybase
        add(mi(r,255,copybase),['copy_independence',i],True)
        prev|=r
        if i in aux:
            for original in range(256):
                add([(1,original|aux[i]),(-1,original|22|prev),(i,119),(-i,55)],['AK',i,original],True)
    def matrix(source_rows):
        items=list(source_rows);rr=[];cc=[];vv=[]
        for i,(row,bound)in enumerate(items):
            for j,v in row:rr.append(i);cc.append(j);vv.append(v)
        return csr_matrix((np.array(vv,dtype=np.int64),(rr,cc)),shape=(len(items),n)),np.array([b for _,b in items],dtype=np.int64),items
    A,b,items=matrix(ub);E,d,eitems=matrix(eq)
    print('Built',stages,'last_only',last_only,'variables',n,'inequalities',len(b),'equalities',len(d),'seconds',round(time.monotonic()-start,2),flush=True)
    objective=np.ones(n) if not variable else np.array([1]+[0]*(n-1))
    sol=linprog(objective,A_ub=A,b_ub=b,A_eq=E,b_eq=d,bounds=(0,None),method='highs',options={'time_limit':90,'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
    rec={'description':__doc__,'stages':stages,'last_only':last_only,'variable_base':variable,'source_permutation_symmetry':symmetric,'base_source':str(source.relative_to(ROOT)),'scale':scale,'free_masks':free,'status':int(sol.status),'message':sol.message,'inequalities':len(b),'equalities':len(d),'elapsed':time.monotonic()-start}
    if sol.success:
        exact=False
        for maxden in(1,2,4,8,16,33,66,132,264,1024,4096,1000000):
            values=[F(float(v)).limit_denominator(maxden)for v in sol.x];den=lcm(*(v.denominator for v in values))
            if den>10**9:continue
            nums=np.array([int(v*den)for v in values],dtype=np.int64)
            assert int(np.abs(nums).max())*20<2**62 and int(np.abs(np.concatenate((b,d))).max())*den*20<2**62
            if bool((A@nums<=b*den).all()) and bool((E@nums==d*den).all()) and bool((nums>=0).all()):exact=True;break
        rec.update(exact=exact)
        if not exact:rec['float_primal']=list(map(float,sol.x))
        if exact:rec.update(denominator=den,numerators=list(map(int,nums)))
        if variable:rec['bound']=str(values[0]);rec['raw_bound']=float(sol.fun)
    Path(output).write_text(json.dumps(rec,indent=2)+'\n')
    print('Result',sol.status,rec.get('exact'),rec.get('bound'),'elapsed',round(time.monotonic()-start,2),flush=True)
    return rec

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--stages',type=int,default=2);p.add_argument('--last-only',action='store_true');p.add_argument('--variable',action='store_true');p.add_argument('--symmetric',action='store_true');p.add_argument('--output');args=p.parse_args()
    run(args.stages,args.output or str(Path(__file__).with_name(f'lift_{args.stages}{"_last" if args.last_only else ""}{"_symmetric" if args.symmetric else ""}{"_variable" if args.variable else ""}.json')),args.last_only,args.variable,args.symmetric)
