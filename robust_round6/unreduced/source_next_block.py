"""Copy the full outside-M block and retain the AK reduction of its a-coordinate.

Source block exchangeability is enforced only on the source marginal,
excluding W. No exchange of original a with copy a keeps S or b fixed.
"""
import os
os.environ['OMP_NUM_THREADS']='1';os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
from math import lcm
import json,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path[:0]=[str(ROOT/'.deps'),str(ROOT/'entropy')]
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from shannon import NONEMPTY,canonical,authorized

def run():
    started=time.monotonic();full=4095;W=2048;source=ROOT/'robust_round5/entropy/joint_exact_6_stationary.json'
    base=list(map(F,json.loads(source.read_text())['primal'][:17]))
    def close(mask):
        while True:
            old=mask
            if authorized(mask&127):mask|=128
            copied=(mask&55)| (8 if mask&512 else 0)|(64 if mask&256 else 0)
            if authorized(copied):mask|=1024
            if mask&W:mask|=22
            if mask&55==55:mask|=W
            if old==mask:return mask
    def swap(mask):
        answer=mask&~(8|64|128|256|512|1024)
        for a,b in[(8,512),(64,256),(128,1024)]:
            if mask&a:answer|=b
            if mask&b:answer|=a
        return answer
    known={close(t):33*((base[NONEMPTY.index(canonical(t&127))]if t&127 else 0)+int(bool(t&128)and not authorized(t&127)))for t in range(256)}
    assert all(v.denominator==1 for v in known.values());known={t:int(v)for t,v in known.items()}
    free=sorted({close(t)for t in range(full+1)}-known.keys());index={t:i for i,t in enumerate(free)};ub={};eq={}
    def h(t):
        t=close(t)
        return({},known[t])if t in known else({index[t]:1},0)
    def add(terms,label,equality=False):
        row={};constant=0
        for factor,t in terms:
            a,b=h(t);constant+=factor*b
            for j,v in a.items():row[j]=row.get(j,0)-factor*v
        row=tuple(sorted((j,v)for j,v in row.items()if v))
        if equality:
            if row and row[0][1]<0:row=tuple((j,-v)for j,v in row);constant=-constant
            if row or constant:eq.setdefault((row,constant),label)
        elif row or constant<0:ub.setdefault((row,constant),label)
    def mi(a,b,z=0):return[(1,a|z),(1,b|z),(-1,z),(-1,a|b|z)]
    for i in range(12):add([(1,full),(-1,full^1<<i)],['H',i])
    for i,j in combinations(range(12),2):
        rest=full^1<<i^1<<j;z=rest
        while True:
            add(mi(1<<i,1<<j,z),['I',i,j,z])
            if not z:break
            z=(z-1)&rest
    for subset in range(8):
        original=sum(a for j,a in enumerate((64,8,128))if subset>>j&1);copied=sum(a for j,a in enumerate((256,512,1024))if subset>>j&1)
        q=55
        while True:
            add([(1,q|copied),(-1,q|original)],['copy',subset,q],True)
            if not q:break
            q=(q-1)&55
    add(mi(256|512|1024,255,55),['independence'],True)
    for t in range(2048):add([(1,t),(-1,swap(t))],['source_exchange',t],True)
    for t in range(256):add([(1,t|W),(-1,t|22|256),(1,119),(-1,55)],['AK',t],True)
    def matrix(rows):
        items=list(rows);rr=[];cc=[];vv=[]
        for i,(row,_)in enumerate(items):
            for j,v in row:rr.append(i);cc.append(j);vv.append(v)
        return csr_matrix((np.array(vv,dtype=np.int64),(rr,cc)),shape=(len(items),len(free))),np.array([b for _,b in items],dtype=np.int64)
    A,b=matrix(ub);E,d=matrix(eq);print('Built',len(free),len(b),len(d),'seconds',time.monotonic()-started,flush=True)
    sol=linprog(np.ones(len(free)),A_ub=A,b_ub=b,A_eq=E,b_eq=d,bounds=(0,None),method='highs',options={'time_limit':90,'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
    record={'description':__doc__,'base_source':str(source.relative_to(ROOT)),'free_masks':free,'status':int(sol.status),'message':sol.message,'inequalities':len(b),'equalities':len(d),'elapsed':time.monotonic()-started}
    if sol.success:
        exact=False
        for maximum in(1,2,4,8,16,33,66,132,264,1024,4096,1000000):
            values=[F(float(v)).limit_denominator(maximum)for v in sol.x];den=lcm(*(v.denominator for v in values))
            if den>10**9:continue
            nums=np.array([int(v*den)for v in values],dtype=np.int64)
            assert int(np.abs(nums).max())*20<2**62
            if (A@nums<=b*den).all()and(E@nums==d*den).all()and(nums>=0).all():exact=True;break
        record['exact']=bool(exact)
        if exact:record.update(denominator=den,numerators=list(map(int,nums)))
    Path(__file__).with_suffix('.json').write_text(json.dumps(record,indent=2)+'\n');print('Result',sol.status,record.get('exact'),'elapsed',time.monotonic()-started,flush=True)

if __name__=='__main__':run()
