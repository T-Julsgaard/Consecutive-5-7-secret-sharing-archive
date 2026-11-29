"""Recover an exact rational Farkas certificate for an endpoint DM model."""
from fractions import Fraction as F
from pathlib import Path
import argparse
import json

from double_markov import build, np, linprog
from scipy.sparse import vstack, csr_matrix


def run(families,scope,output,lower=F(23,4),upper=F(47,8)):
    A,b,rows,labels,free,triples,scopes=build(families,scope)
    width=A.shape[1]
    rows += [(((0,1),),upper),(((0,-1),),-lower)]
    labels += [['t_upper'],['t_lower']]
    extra=np.zeros((2,width));extra[0,0]=1;extra[1,0]=-1
    matrix=vstack([A,csr_matrix(extra)]).tocsr()
    rhs=np.array([float(bound) for _,bound in rows])
    result=linprog(np.ones(len(rows)),A_ub=-matrix.transpose(),b_ub=np.zeros(width),
                   A_eq=rhs.reshape(1,-1),b_eq=[-1],bounds=(0,None),method='highs',
                   options={'time_limit':30})
    assert result.success,result.message
    exact=None
    for denominator in [4,8,16,32,64,128,256,1024,4096,1000000]:
        multipliers=[F(float(v)).limit_denominator(denominator) for v in result.x]
        if min(multipliers)<0:continue
        coefficients=[F(0)]*width;constant=F(0)
        for (row,bound),mult in zip(rows,multipliers):
            constant += mult*bound
            for j,value in row:coefficients[j]+=mult*value
        if min(coefficients)>=0 and constant<0:
            exact=(multipliers,coefficients,constant);break
    assert exact is not None,'Cannot reconstruct rational Farkas certificate'
    y,coefficients,constant=exact
    record={
        'scope':'Exact endpoint-only contradiction, not a uniform lower bound',
        'families':families,'scope_kind':scope,'scopes':scopes,'triples':triples,
        'free':[[k,j] for k,j in free.items()],
        't_bounds':[str(lower),str(upper)],
        'dual':[[label,str(mult)] for label,mult in zip(labels,y) if mult],
        'residual_coefficients':list(map(str,coefficients)),
        'weighted_right_hand_side':str(constant),
        'exact_farkas_checked':True,
    }
    Path(output).write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps(record,indent=2))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--families',type=int,default=1)
    p.add_argument('--scope',default='single')
    p.add_argument('--output',default=str(Path(__file__).with_name('dm_single_farkas.json')))
    args=p.parse_args()
    run(args.families,args.scope,args.output)
