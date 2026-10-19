"""Exact affine near-endpoint bounds without assuming approximate Double Markov.

U is ANY common function of X23 and X54 containing X22. This exists for all
distributions (take their support-component common part), but its residual
screening defect is not assumed controlled by the two Markov defects.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import argparse,json,sys
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'entropy'))
from shannon import canonical,NONEMPTY,authorized

def build(common=True):
    def closure(mask):
        while True:
            old=mask
            if authorized(mask&127):mask|=128
            if mask&256:mask|=22
            if common:
                if mask&23==23 or mask&54==54:mask|=256
            elif mask&55==55:mask|=256
            if mask==old:return mask
    known={}
    for mask in range(256):
        p=mask&127;row={NONEMPTY.index(canonical(p)):1} if p else {}
        value=(row,int(bool(mask&128) and not authorized(p)));key=closure(mask)
        if key in known:assert known[key]==value
        known[key]=value
    free=sorted({closure(mask) for mask in range(512)}-set(known));index={s:17+i for i,s in enumerate(free)}
    def h(mask):
        key=closure(mask)
        return known[key] if key in known else ({index[key]:1},0)
    def expression(terms):
        row=defaultdict(int);constant=0
        for factor,mask in terms:
            a,b=h(mask);constant+=factor*b
            for j,v in a.items():row[j]+=factor*v
        return {j:v for j,v in row.items() if v},constant
    rows={}
    def add(terms,label):
        a,b=expression(terms);key=tuple(sorted((j,-v) for j,v in a.items())),b
        if a or b<0:rows.setdefault(key,label)
    for i in range(9):add([(1,511),(-1,511^(1<<i))],['H',i])
    for i,j in combinations(range(9),2):
        rest=511^(1<<i)^(1<<j);k=rest
        while True:
            add([(1,k|1<<i),(1,k|1<<j),(-1,k),(-1,k|1<<i|1<<j)],['I',i,j,k])
            if k==0:break
            k=(k-1)&rest
    items=list(rows);labels=[rows[k] for k in items]
    items.append((((0,1),),F(3,2)));labels.append(['cap'])
    rr=[];cc=[];vv=[]
    for i,(row,b) in enumerate(items):
        for j,v in row:rr.append(i);cc.append(j);vv.append(v)
    n=17+len(free);A=coo_matrix((vv,(rr,cc)),shape=(len(items),n)).tocsr()
    return A,[k[1] for k in items],labels,free,expression

def main(output):
    A,b,labels,free,expr=build();n=A.shape[1]
    objectives={
        'screening_defect':[(1,86|256),(1,55|256),(-1,256),(-1,119|256)],
        'markov_defect_B_given_C':[(1,86|54),(1,23|54),(-1,54),(-1,86|23|54)],
        'markov_defect_C_given_B':[(1,86|23),(1,54|23),(-1,23),(-1,86|23|54)],
        'markov_defect_sum':[(1,86|54),(1,23|54),(-1,54),(-1,86|23|54),(1,86|23),(1,54|23),(-1,23),(-1,86|23|54)],
        'conditional_joint_information':[(1,23),(1,54),(-1,55),(-1,22)],
    }
    certificates=[]
    for name,terms in objectives.items():
        obj,constant=expr(terms);sign=-1 if name=='screening_defect' else 1
        q=np.zeros(n)
        for j,v in obj.items():q[j]=sign*v
        solution=linprog(-q,A_ub=A,b_ub=list(map(float,b)),bounds=(0,None),method='highs')
        assert solution.success,solution.message
        # Among exact endpoint-optimal duals, minimize the cap coefficient.
        target=float(-solution.fun)
        from scipy.sparse import vstack
        ysol=linprog(np.array([0]*(len(b)-1)+[1]),A_ub=vstack([-A.T,coo_matrix(np.array(list(map(float,b))).reshape(1,-1))]),
            b_ub=np.r_[-q,target+1e-8],bounds=(0,None),method='highs')
        assert ysol.success
        y=[F(float(v)).limit_denominator(100000) for v in ysol.x];x=[F(float(v)).limit_denominator(100000) for v in solution.x]
        assert all(v>=0 for v in x+y)
        assert all(sum(int(A.data[t])*x[int(A.indices[t])] for t in range(A.indptr[i],A.indptr[i+1]))<=bb for i,bb in enumerate(b))
        aty=[F(0)]*n
        for i,v in enumerate(y):
            if v:
                for t in range(A.indptr[i],A.indptr[i+1]):aty[int(A.indices[t])]+=int(A.data[t])*v
        assert all(aty[j]>=F(int(q[j])) for j in range(n))
        bound=sum(F(bb)*v for bb,v in zip(b,y));primal=sum(F(int(q[j]))*v for j,v in enumerate(x))
        assert primal==bound
        intercept=sign*bound+constant;slope=sign*y[-1]
        cert={'name':name,'sense':'lower' if sign==-1 else 'upper','terms':terms,'sign':sign,'intercept':str(intercept),
            'epsilon_coefficient':str(slope),'primal':list(map(str,x)),'dual':[[labels[i],str(v)] for i,v in enumerate(y) if v]}
        certificates.append(cert);print(name,cert['sense'],f'{intercept} + ({slope}) epsilon',flush=True)
    data={'description':__doc__,'original_orbit_representatives':NONEMPTY,'free_auxiliary_sets':free,'certificates':certificates}
    Path(output).write_text(json.dumps(data,indent=2)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',default=str(Path(__file__).with_name('near_endpoint_certificates.json')));main(p.parse_args().output)
