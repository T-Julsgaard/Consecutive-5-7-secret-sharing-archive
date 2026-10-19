"""A robust DM auxiliary on top of a four-stage source chain.

This is a second, genuinely recursive application of the conditional
extension theorem. Every original variable and all four Wi are spectators.
The new V is not incorrectly assumed a function of the original M55.
"""
import os
os.environ['OMP_NUM_THREADS']='1';os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
import json,argparse,sys
ROOT=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(ROOT/'.deps'),str(ROOT/'robust_round5/entropy')]
from joint_exact_chain import run
from joint_zy_chain import mi

def extension_row(x,y,a,e,v,k):
    # Multiply the valid alpha=(k+1)/2,lambda=1 bound by 2k.
    defect=mi(a,x,y)+mi(a,y,x)
    residual=mi(a,x|y,v)
    leaks=[(1,x|v),(-1,x),(1,y|v),(-1,y)]
    return [(k*(k+1)*coef,m)for coef,m in defect]+[(2*coef,m)for coef,m in mi(x,y,e)]+[(-2*k*coef,m)for coef,m in residual+leaks]

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--k',type=int,default=16);args=p.parse_args();assert args.k>=1
    data=json.loads((ROOT/'robust_round6/root/joint_zy_4.json').read_text());extra=[(r['terms'],r['label'])for r in data['additional_inequalities']]
    x,y,a,e,v=1822,1878,3862,1814,4096
    extra.append((extension_row(x,y,a,e,v,args.k),['recursive_robust',x,y,a,e,v,args.k]))
    run(4,str(Path(__file__).with_name(f'joint_recursive_robust_k{args.k}.json')),False,extra,[(x|y,e)])
