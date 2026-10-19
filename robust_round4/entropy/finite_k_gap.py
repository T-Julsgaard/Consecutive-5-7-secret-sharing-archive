"""Uniform arbitrary-scheme lower bounds via Csirmaz's finite-k AE extension.

Construction2, arXiv2607.16773: for d=I(B;A|C)+I(C;A|B), J=I(B;C),
some U determined byBC, containingE, has e<= (k-1)d and r<=kd+J/k.
Original entropy coordinates are only symmetrized, not fixed to the endpoint.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse,json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import vstack,coo_matrix
from robust_dm import build

SCREEN=[(1,86|256),(1,55|256),(-1,256),(-1,119|256)]
LEAK=[(1,23|256),(1,54|256),(-1,23),(-1,54)]
DEFECT=[(1,86|54),(1,23|54),(-1,54),(-1,86|23|54),(1,86|23),(1,54|23),(-1,23),(-1,86|23|54)]
JOINT=[(1,23),(1,54),(-1,55)]

def run(k,output,combined=False,lam=F(1),conditioned=False,sharpened=False):
    A,b,labels,free,expr=build(common=False);A=A[:-1];b=b[:-1];labels=labels[:-1];n=A.shape[1]
    conditions=[('extension_leak',LEAK+[((1-k)*v,s) for v,s in DEFECT]),
        ('extension_screen',SCREEN+[(-k*v,s) for v,s in DEFECT]+[(-F(v,k),s) for v,s in JOINT])]
    if combined:
        coefficient=1+(1+lam)*F(k-1,2)
        if sharpened:coefficient=1+lam*F(k-1,2)
        joint=JOINT+[(-1,22)] if conditioned else JOINT
        conditions=[('extension_combined',SCREEN+[(lam*v,s) for v,s in LEAK]+[(-coefficient*v,s) for v,s in DEFECT]+[(-F(v,k),s) for v,s in joint])]
    for name,terms in conditions:
        row,constant=expr(terms);dense=np.zeros(n)
        for j,v in row.items():dense[j]=float(v)
        A=vstack([A,coo_matrix(dense.reshape(1,-1))]).tocsr();b.append(-constant);labels.append([name,k,str(lam)] if combined else [name,k])
    objective=np.zeros(n);objective[0]=1
    sol=linprog(objective,A_ub=A,b_ub=list(map(float,b)),bounds=(0,None),method='highs');assert sol.success,sol.message
    x=[F(float(v)).limit_denominator(10000000) for v in sol.x];y=[F(float(-v)).limit_denominator(10000000) for v in sol.ineqlin.marginals]
    exact=all(v>=0 for v in x+y)
    # The matrix rows from extension conditions may have rational denominators.
    def exactrow(i):
        if i<len(b)-len(conditions):return {int(A.indices[t]):F(int(A.data[t])) for t in range(A.indptr[i],A.indptr[i+1])}
        return expr(conditions[i-(len(b)-len(conditions))][1])[0]
    rows=[exactrow(i) for i in range(len(b))]
    exact &= all(sum(v*x[j] for j,v in row.items())<=bb for row,bb in zip(rows,b))
    aty=[F(0)]*n
    for row,v in zip(rows,y):
        if v:
            for j,a in row.items():aty[j]+=v*a
    exact &= all(v>=(-1 if j==0 else 0) for j,v in enumerate(aty)) and sum(F(a)*v for a,v in zip(b,y))==-x[0]
    data={'description':__doc__,'k':k,'combined':combined,'conditioned':conditioned,'sharpened':sharpened,'lambda':str(lam),'bound':str(x[0]),'float_bound':float(sol.fun),'exact':bool(exact),
        'free_auxiliary_sets':free,'primal':list(map(str,x)),'dual':[[labels[i],str(v)] for i,v in enumerate(y) if v]}
    Path(output).write_text(json.dumps(data,indent=2)+'\n');print('k',k,'bound',x[0],float(x[0]),'exact',exact,'terms',len(data['dual']),flush=True)
    return data

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--k',type=int,default=32);p.add_argument('--output');p.add_argument('--combined',action='store_true');p.add_argument('--conditioned',action='store_true');p.add_argument('--sharpened',action='store_true');p.add_argument('--lambda',dest='lam',default='1');args=p.parse_args()
    run(args.k,args.output or str(Path(__file__).with_name(f'finite_k_{args.k}.json')),args.combined,F(args.lam),args.conditioned,args.sharpened)
