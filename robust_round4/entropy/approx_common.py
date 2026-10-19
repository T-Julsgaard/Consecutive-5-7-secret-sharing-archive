"""Quantitative LP bounds allowing leakage from approximate common information."""
from fractions import Fraction as F
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import vstack,coo_matrix
from robust_dm import build

def main():
    A,b,labels,free,expr=build(common=False);n=A.shape[1]
    screen=[(1,86|256),(1,55|256),(-1,256),(-1,119|256)]
    leakage=[(1,23|256),(1,54|256),(-1,23),(-1,54)]
    certs=[]
    for lam in [F(1,2),F(1),F(3,2),F(2),F(3),F(4),F(8)]:
        terms=screen+[(lam*v,s) for v,s in leakage];obj,constant=expr(terms);q=np.zeros(n)
        for j,v in obj.items():q[j]=-float(v)
        sol=linprog(-q,A_ub=A,b_ub=list(map(float,b)),bounds=(0,None),method='highs');assert sol.success
        target=float(-sol.fun)
        ys=linprog(np.r_[np.zeros(len(b)-1),1],A_ub=vstack([-A.T,coo_matrix(np.array(list(map(float,b))).reshape(1,-1))]),
            b_ub=np.r_[-q,target+1e-8],bounds=(0,None),method='highs');assert ys.success
        y=[F(float(v)).limit_denominator(100000) for v in ys.x];x=[F(float(v)).limit_denominator(100000) for v in sol.x]
        assert all(v>=0 for v in x+y)
        assert all(sum(int(A.data[t])*x[int(A.indices[t])] for t in range(A.indptr[i],A.indptr[i+1]))<=bb for i,bb in enumerate(b))
        aty=[F(0)]*n
        for i,v in enumerate(y):
            if v:
                for t in range(A.indptr[i],A.indptr[i+1]):aty[int(A.indices[t])]+=int(A.data[t])*v
        assert all(aty[j]>=-obj.get(j,0) for j in range(n))
        bound=sum(F(bb)*v for bb,v in zip(b,y));assert -sum(v*x[j] for j,v in obj.items())==bound
        record={'lambda':str(lam),'intercept':str(-bound+constant),'epsilon_coefficient':str(-y[-1]),
            'primal':list(map(str,x)),'dual':[[labels[i],str(v)] for i,v in enumerate(y) if v]}
        certs.append(record);print('screen +',lam,'leakage >=',record['intercept'],'+',record['epsilon_coefficient'],'epsilon',flush=True)
    data={'description':'Robust screening/leakage tradeoff; U determined byBC and containsE, no exact B/C commonfunction assumption',
        'free_auxiliary_sets':free,'certificates':certs}
    Path(__file__).with_name('approx_common_certificates.json').write_text(json.dumps(data,indent=2)+'\n')

if __name__=='__main__':main()
