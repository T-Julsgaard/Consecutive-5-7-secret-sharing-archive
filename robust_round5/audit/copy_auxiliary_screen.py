"""Bounded one-copy search on the NEW nine-variable 50/33 auxiliary witness.

Every case copies U, or has U in its conditioning tuple. Original eight-variable
copy searches are deliberately omitted. Fixed witness feasibility, not a claim
of entropic realizability. A discovered infeasibility requires a separate exact
certificate and a full variable-base optimization before changing any bound.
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
sys.path.insert(0,str(ROOT/'.deps'))
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from source_family_screen import h,scale,closure,witness_path,stage

def main(args):
    closed=sorted({closure(m)for m in range(512)})
    index={m:i for i,m in enumerate(closed)}
    n=len(closed);rows={}
    def affine(mask):
        return ({index[closure(mask&511)]:1},0)if mask&512 else({},h[mask])
    def add(terms):
        coeff={};constant=0
        for a,m in terms:
            r,c=affine(m);constant+=a*c
            for j,v in r.items():coeff[j]=coeff.get(j,0)+a*v
        key=(tuple(sorted((j,-v)for j,v in coeff.items()if v)),constant)
        if key[0] or key[1]<0:rows[key]=None
    for i in range(10):add([(1,1023),(-1,1023^(1<<i))])
    for i,j in combinations(range(10),2):
        rest=1023^(1<<i)^(1<<j);z=rest
        while True:
            add([(1,z|1<<i),(1,z|1<<j),(-1,z),(-1,z|1<<i|1<<j)])
            if not z:break
            z=(z-1)&rest
    entries=list(rows);rr=[];cc=[];vv=[]
    for rowid,(row,_)in enumerate(entries):
        for j,v in row:rr.append(rowid);cc.append(j);vv.append(v)
    A=csr_matrix((np.array(vv,dtype=np.int64),(rr,cc)),shape=(len(entries),n))
    b=np.array([bound for _,bound in entries],dtype=np.int64)
    cases=[]
    # Copy U over every original conditioner, prioritizing large contexts.
    cases += [(256,k)for k in sorted(range(256),key=lambda k:(-k.bit_count(),k))]
    # Copy an original singleton over U and up to three other original labels.
    for count in range(args.conditioner_size+1):
        for i in range(8):
            others=[j for j in range(8)if j!=i]
            for rest in combinations(others,count):
                cases.append((1<<i,256|sum(1<<j for j in rest)))
    if args.grouped:
        # Copy U together with one original label over original contexts.
        for i in range(8):
            for count in range(1,4):
                for rest in combinations([j for j in range(8)if j!=i],count):
                    cases.append((256|1<<i,sum(1<<j for j in rest)))
    if args.ak_lift_stage1:
        assert stage==1
        cases=[(64,55)]
    records=[];start=time.monotonic()
    for c,k in cases:
        if len(records)>=args.max_cases or time.monotonic()-start>=args.seconds:break
        fixed={}
        def bind(mask,value):
            j=index[closure(mask)]
            if j in fixed and fixed[j]!=value:raise AssertionError(('inconsistent copy equality',c,k,mask))
            fixed[j]=value
        z=k
        while True:
            bind(z,h[c|z])
            if not z:break
            z=(z-1)&k
        bind(511,h[511]+h[c|k]-h[k])
        if args.ak_lift_stage1:
            # The source stage1 is the tight AK reduction of (E,copy6),
            # with copy6 over M55. Preserve EVERY original spectator joint.
            noise=h[64|55]-h[55]
            for original in range(256):bind(original|22,h[original|256]+noise)
        bounds=[(fixed[j],fixed[j])if j in fixed else(0,None)for j in range(n)]
        sol=linprog(np.ones(n),A_ub=A,b_ub=b,bounds=bounds,method='highs',options={'time_limit':5,'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
        rec={'C':c,'K':k,'status':int(sol.status),'message':sol.message}
        if args.ak_lift_stage1:rec['ak_lift_stage1']=True
        if sol.success:
            exact=False
            for maxden in(1,2,4,8,16,33,66,132,264,1024,4096):
                values=[F(float(v)).limit_denominator(maxden)for v in sol.x]
                denom=lcm(*(v.denominator for v in values))
                if denom>10**10:continue
                nums=np.array([int(v*denom)for v in values],dtype=np.int64)
                # Coefficients have bounded row l1 norm, and these operands
                # are far below int64 overflow. All arithmetic is exact.
                assert int(np.abs(nums).max())<2**48 and int(np.abs(b).max())*denom<2**48
                exact=bool((A@nums<=b*denom).all())and all(nums[j]==value*denom for j,value in fixed.items())and bool((nums>=0).all())
                if exact:
                    rec.update(exact=True,denominator=denom,numerators=list(map(int,nums)))
                    break
            if not exact:rec['exact']=False
        records.append(rec)
        if len(records)%25==0 or not sol.success:
            print('copies',len(records),'of',len(cases),'C',c,'K',k,'status',sol.status,'seconds',round(time.monotonic()-start,2),flush=True)
            Path(args.output).write_text(json.dumps({'witness':str(witness_path),'stage':stage,'scale':scale,'closed_masks':closed,'rows':len(entries),'records':records,'seconds':time.monotonic()-start},indent=2)+'\n')
        if sol.status==2:
            print('INFEASIBLE: candidate requires exact dual and variable-base optimization',flush=True)
            break
    Path(args.output).write_text(json.dumps({'description':__doc__,'witness':str(witness_path),'stage':stage,'scale':scale,'closed_masks':closed,'rows':len(entries),'candidate_count':len(cases),'records':records,'seconds':time.monotonic()-start},indent=2)+'\n')
    print('DONE',len(records),'seconds',round(time.monotonic()-start,2),'statuses',{s:sum(r['status']==s for r in records)for s in range(5)},'exact',sum(r.get('exact',False)for r in records),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--seconds',type=int,default=450);p.add_argument('--max-cases',type=int,default=1000);p.add_argument('--conditioner-size',type=int,default=3);p.add_argument('--grouped',action='store_true');p.add_argument('--ak-lift-stage1',action='store_true');p.add_argument('--output',default=str(Path(__file__).with_suffix('.json')));main(p.parse_args())
