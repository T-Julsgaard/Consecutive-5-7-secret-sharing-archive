"""Polynomial-size local Shannon cones for the Csirmaz conditional time chain.

Original17 entropies are shared; each U_i gets its own full9-variable cone.
Cross-time joint entropies are omitted, so this is a valid outer relaxation.
U_0=E. All U_i containE and are functions ofBC. Source recurrence:
I(B;C|U_i)=I(B;C|A,U_(i-1)); individual leakage<=i*Markovdefect.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse,json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from robust_dm import build

def run(stages,output):
    A,b,labels,free,expr=build(common=False);A=A[:-1];b=b[:-1];labels=labels[:-1];local=A.shape[1]-17;n=17+stages*local
    def index(j,stage):return j if j<17 else 17+(stage-1)*local+j-17
    entries=[];bounds=[];sources=[]
    def add(row,bound,label,stage=None):
        if stage is not None:row={index(j,stage):v for j,v in row.items()}
        entries.append(row);bounds.append(F(bound));sources.append(label)
    for stage in range(1,stages+1):
        for i,label in enumerate(labels):
            row={int(A.indices[t]):F(int(A.data[t])) for t in range(A.indptr[i],A.indptr[i+1])}
            add(row,b[i],[stage]+label,stage)
    def mi(a,b,c=0):return[(1,a|c),(1,b|c),(-1,a|b|c),(-1,c)]
    def mapped(terms,stage):
        if stage==0:terms=[(v,(mask&255)|22 if mask&256 else mask) for v,mask in terms]
        row,const=expr(terms)
        return {index(j,stage):v for j,v in row.items()},const
    for stage in range(1,stages+1):
        for other,given in[(23,54),(54,23)]:
            # H(U_i|given) <= i*I(A;other|given).
            terms=[(1,256|given),(-1,given)]+[(-stage*v,s) for v,s in mi(86,other,given)]
            row,c=mapped(terms,stage);add(row,-c,[stage,'leak',other,given])
        left,lc=mapped(mi(23,54,256),stage);right,rc=mapped(mi(23,54,86|256),stage-1)
        row=dict(left)
        for j,v in right.items():row[j]=row.get(j,F(0))-v
        row={j:v for j,v in row.items() if v};c=lc-rc
        add(row,-c,[stage,'recurrence+']);add({j:-v for j,v in row.items()},c,[stage,'recurrence-'])
    rr=[];cc=[];vv=[]
    for i,row in enumerate(entries):
        for j,v in row.items():rr.append(i);cc.append(j);vv.append(float(v))
    matrix=coo_matrix((vv,(rr,cc)),shape=(len(entries),n)).tocsr();objective=np.zeros(n);objective[0]=1
    sol=linprog(objective,A_ub=matrix,b_ub=list(map(float,bounds)),bounds=(0,None),method='highs',options={'time_limit':90})
    if not sol.success:raise RuntimeError(sol.message)
    x=[F(float(v)).limit_denominator(10000000) for v in sol.x];y=[F(float(-v)).limit_denominator(10000000) for v in sol.ineqlin.marginals]
    exact=all(v>=0 for v in x+y) and all(sum(v*x[j] for j,v in row.items())<=bb for row,bb in zip(entries,bounds))
    aty=[F(0)]*n
    for row,v in zip(entries,y):
        if v:
            for j,a in row.items():aty[j]+=a*v
    exact &= all(v>=(-1 if j==0 else 0) for j,v in enumerate(aty)) and sum(a*v for a,v in zip(bounds,y))==-x[0]
    data={'description':__doc__,'stages':stages,'local_auxiliary_coordinates':local,'free_auxiliary_sets':free,'bound':str(x[0]),'exact':bool(exact),
        'primal':list(map(str,x)),'dual':[[sources[i],str(v)] for i,v in enumerate(y) if v]}
    Path(output).write_text(json.dumps(data,indent=2)+'\n');print('localchain',stages,'bound',x[0],float(x[0]),'exact',exact,'terms',len(data['dual']),flush=True)
    return data

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--stages',type=int,default=4);p.add_argument('--output');args=p.parse_args()
    run(args.stages,args.output or str(Path(__file__).with_name(f'local_chain_{args.stages}.json')))
