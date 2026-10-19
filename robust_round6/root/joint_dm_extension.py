"""Exact-DM extension tests on genuinely joint multi-stage marginals.

The fixed source is a rational polymatroid, not assumed almost entropic.
Infeasibility would reject this particular witness only. It would not by
itself improve the universal bound. Functional and screening constraints
are those of the almost-entropic Double Markov consequence at zero defect.
"""
import os
os.environ['OMP_NUM_THREADS']='1';os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
from math import lcm
import json,time,argparse
from joint_stage_inequalities import table,ROOT
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

def run(stages,x,y,a,seconds,source='robust_round5/entropy/joint_exact_6_stationary.json'):
    start=time.monotonic();h,scale=table(ROOT/source,stages)
    n=8+len(stages);v=1<<n;full=2*v-1
    close0=[m|sum(1<<i for i in range(n) if h[m|1<<i]==h[m]) for m in range(v)]
    x,y,a=map(lambda m:close0[m],(x,y,a));e=x&y
    def mi(p,q,z=0):return int(h[p|z]+h[q|z]-h[p|q|z]-h[z])
    defect=mi(a,x,y)+mi(a,y,x);assert defect==0
    def close(m):
        while True:
            old=m;m=(m&v)|close0[m&(v-1)]
            if m&v:m|=e
            if m&x==x or m&y==y:m|=v
            if m==old:return m
    cl=[close(m)for m in range(full+1)];known={cl[m]:int(h[m]) for m in range(v)}
    free=sorted(set(cl)-set(known));index={m:i for i,m in enumerate(free)}
    def expression(terms):
        row={};const=0
        for coef,m in terms:
            m=cl[m]
            if m in known:const+=coef*known[m]
            else:
                j=index[m];row[j]=row.get(j,0)+coef
        return {j:c for j,c in row.items()if c},const
    rows={}
    def add(terms):
        row,c=expression(terms);key=tuple(sorted((j,-coef)for j,coef in row.items())),c
        if key[0] or c<0:rows[key]=None
    for i in range(n+1):add([(1,full),(-1,full^(1<<i))])
    for i,j in combinations(range(n+1),2):
        rest=full^(1<<i)^(1<<j);z=rest
        while True:
            add([(1,z|1<<i),(1,z|1<<j),(-1,z),(-1,z|1<<i|1<<j)])
            if not z:break
            z=(z-1)&rest
    entries=list(rows);rr=[];cc=[];vv=[]
    for i,(row,c)in enumerate(entries):
        for j,coef in row:rr.append(i);cc.append(j);vv.append(coef)
    A=csr_matrix((np.array(vv,dtype=np.int64),(rr,cc)),shape=(len(entries),len(free)))
    b=np.array([c for row,c in entries],dtype=np.int64)
    row,c=expression([(1,a|v),(1,x|y|v),(-1,v),(-1,a|x|y|v)])
    objective=np.zeros(len(free))
    for j,coef in row.items():objective[j]=coef
    print('DM extension built',stages,x,y,a,'variables',len(free),'rows',len(entries),flush=True)
    sol=linprog(objective,A_ub=A,b_ub=b,bounds=(0,None),method='highs',options={'time_limit':seconds})
    out=dict(description=__doc__,source=source,stages=stages,x=x,y=y,a=a,e=e,scale=scale,defect=0,status=int(sol.status),message=sol.message,free=free)
    if sol.success:
        out['minimum']=float(sol.fun+c)/scale
        for md in(1,2,4,8,16,33,66,132,264,1024,4096):
            values=[F(float(t)).limit_denominator(md)for t in sol.x];den=lcm(*(t.denominator for t in values));nums=np.array([int(t*den)for t in values],dtype=np.int64)
            if den>10**8:continue
            if (nums>=0).all()and(A@nums<=b*den).all():
                out.update(exact=True,denominator=den,numerators=list(map(int,nums)),exact_minimum=str(F(sum(coef*int(nums[j])for j,coef in row.items())+c*den,den*scale)));break
    out['seconds']=time.monotonic()-start
    dest=Path(__file__).with_name('joint_dm_extension_'+'_'.join(map(str,stages))+f'_{x}_{y}_{a}.json');dest.write_text(json.dumps(out,indent=2)+'\n')
    print('DM extension',out.get('exact_minimum',out.get('minimum')),out.get('exact',False),'seconds',round(out['seconds'],2),flush=True)
    return out

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--stages',default='1,2,3,4');p.add_argument('--x',type=int,default=23);p.add_argument('--y',type=int,default=3862);p.add_argument('--a',type=int,default=64);p.add_argument('--seconds',type=int,default=60);p.add_argument('--source',default='robust_round5/entropy/joint_exact_6_stationary.json');args=p.parse_args();run(list(map(int,args.stages.split(','))),args.x,args.y,args.a,args.seconds,args.source)
