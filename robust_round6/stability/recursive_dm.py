"""Recursive exact Double Markov screens on a nontrivial source auxiliary.

Fixed nine-variable stage-one profile only. In the zero-defect mode a new V
is a common function of x,y and screens a from xy. The positive-defect mode
instead uses the valid conditional k=4, lambda=1 robust extension inequality.
Source profiles are NOT assumed almost entropic; infeasibility is only a
candidate, not a universal secret-sharing bound.
"""
import os
os.environ['OMP_NUM_THREADS']='1';os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
from itertools import combinations
from fractions import Fraction as F
from math import lcm
import sys,json,time,argparse
ROOT=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(ROOT/'.deps'),str(ROOT/'robust_round5/audit')]
os.environ['CYCLIC_AUDIT_WITNESS']=str(ROOT/'robust_round5/entropy/exact_all_8.json')
os.environ['CYCLIC_AUDIT_STAGE']='1'
from source_family_screen import h,scale,mi,closure
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

def close_source(m):
    return m|sum(1<<i for i in range(9)if h[m|1<<i]==h[m])

CLOSE=[close_source(m) for m in range(512)]

def model(x,y,robust=False):
    e=CLOSE[x]&CLOSE[y]
    def close(m):
        while True:
            old=m;m=(m&512)|CLOSE[m&511]
            if m&512:m|=e
            determines_auxiliary=(m&(x|y)==x|y)if robust else(m&x==x or m&y==y)
            if determines_auxiliary:m|=512
            if m==old:return m
    known={close(m):h[m]for m in range(512)}
    free=sorted(set(close(m)for m in range(1024))-set(known));index={m:i for i,m in enumerate(free)}
    def expression(terms):
        row={};c=0
        for v,m in terms:
            m=close(m)
            if m in known:c+=v*known[m]
            else:
                j=index[m];row[j]=row.get(j,0)+v
        return {j:v for j,v in row.items()if v},c
    rows={}
    def add(terms):
        row,c=expression(terms);key=tuple(sorted((j,-v)for j,v in row.items())),c
        if key[0]or c<0:rows[key]=None
    for i in range(10):add([(1,1023),(-1,1023^(1<<i))])
    for i,j in combinations(range(10),2):
        rest=1023^(1<<i)^(1<<j);z=rest
        while True:
            add([(1,z|1<<i),(1,z|1<<j),(-1,z),(-1,z|1<<i|1<<j)])
            if not z:break
            z=(z-1)&rest
    entries=list(rows);rr=[];cc=[];vv=[]
    for i,(row,c)in enumerate(entries):
        for j,v in row:rr.append(i);cc.append(j);vv.append(v)
    A=csr_matrix((np.array(vv,dtype=np.int64),(rr,cc)),shape=(len(rows),len(free)))
    b=np.array([c for row,c in entries],dtype=np.int64)
    return dict(e=e,free=free,expression=expression,A=A,b=b)

def main(args):
    start=time.monotonic();groups=sorted(set(CLOSE));labels=groups if args.broad else sorted(set(CLOSE[m]for m in [1<<i for i in range(9)]+[22,23,54,55,86]+list(range(256,512))))
    candidates=[]
    for x,y in combinations(labels,2):
        e=x&y
        if x&y in(x,y)or mi(x,y,e)==0:continue
        for a in groups:
            if args.involving_aux and not (a|x|y)&256:continue
            d=mi(a,x,y)+mi(a,y,x)
            r0=mi(a,x|y,e);j=mi(x,y,e)
            allowed=(0<d<=args.max_defect and F(d,j)<=F(args.max_ratio))if args.positive else d==0
            if allowed:
                if r0>0:candidates.append((x,y,a,r0,d,j))
    candidates.sort(key=lambda t:(F(t[4],t[5]),-t[3],t[:3]));print('groups',len(groups),'pairslabels',len(labels),'candidates',len(candidates),flush=True)
    records=[];cache={};violations=[]
    for x,y,a,r0,d,jv in candidates:
        if time.monotonic()-start>args.seconds or len(records)>=args.limit:break
        key=x,y
        if key not in cache:cache[key]=model(x,y,args.positive)
        m=cache[key];row,c=m['expression']([(1,a|512),(1,x|y|512),(-1,512),(-1,a|x|y|512)])
        rhs=0
        if args.positive:
            row,c=m['expression']([(1,a|512),(1,x|y|512),(-1,512),(-1,a|x|y|512),(1,x|512),(-1,x),(1,y|512),(-1,y)])
            rhs=F(5,2)*d+F(jv,4)
        objective=np.zeros(len(m['free']))
        for j,v in row.items():objective[j]=v
        sol=linprog(objective,A_ub=m['A'],b_ub=m['b'],bounds=(0,None),method='highs',options={'time_limit':5,'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
        rec=dict(x=x,y=y,a=a,e=m['e'],scale=scale,status=int(sol.status),D=str(F(d,scale)),J=str(F(jv,scale)),rhs=str(rhs/scale))
        if sol.success:
            rec['minimum']=float(sol.fun+c)/scale
            if sol.fun+c<=float(rhs)+1e-6:
                for md in(1,2,4,8,16,33,66,132,264,1024,4096):
                    vals=[F(float(v)).limit_denominator(md)for v in sol.x];den=lcm(*(v.denominator for v in vals));nums=np.array([int(v*den)for v in vals],dtype=np.int64)
                    if den>10**8:continue
                    if (nums>=0).all()and(m['A']@nums<=m['b']*den).all()and sum(v*nums[j]for j,v in row.items())+c*den<=rhs*den:
                        rec.update(exact=True,denominator=den,numerators=list(map(int,nums)),free=m['free']);break
            else:violations.append(rec);print('VIOLATION',rec,flush=True)
        else:violations.append(rec);print('FAILED',rec,sol.message,flush=True)
        records.append(rec)
        if len(records)%50==0:print('recursive DM',len(records),'seconds',round(time.monotonic()-start,2),'models',len(cache),'violations',len(violations),flush=True)
        if violations:break
    out=dict(description=__doc__,source='robust_round5/entropy/exact_all_8.json',stage=1,scale=scale,candidate_count=len(candidates),tested=len(records),seconds=time.monotonic()-start,records=records,violations=violations)
    Path(args.output).write_text(json.dumps(out,indent=2)+'\n');print('DONE',len(records),'exact',sum(r.get('exact',False)for r in records),'violations',len(violations),'seconds',round(out['seconds'],2),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--seconds',type=float,default=500);p.add_argument('--limit',type=int,default=100000);p.add_argument('--broad',action='store_true');p.add_argument('--involving-aux',action='store_true');p.add_argument('--positive',action='store_true');p.add_argument('--max-defect',type=int,default=16);p.add_argument('--max-ratio',default='1/3');p.add_argument('--output',default=str(Path(__file__).with_suffix('.json')));main(p.parse_args())
