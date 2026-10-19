"""A nested source chain derived by individual-coordinate AE tightening.

Source theorem and independent review are in notes/sprint1_chain_audit.md.
This model adds actual H(U_i|U_(i+1))=0 identities, unlike the older chain
whose separately reduced aggregate variables were not known to be nested.
Any improved bound remains provisional until the source proof and exact
certificate have been independently checked.
"""
import os
os.environ['OMP_NUM_THREADS']='1';os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
import sys,argparse
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT/'.deps'),str(ROOT/'robust_round5/entropy')]
from joint_exact_chain import run

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--stages',type=int,default=3);args=p.parse_args()
    extra=[]
    for i in range(1,args.stages):
        first=1<<(7+i);second=1<<(8+i)
        extra.append(([(1,second),(-1,first|second)],['nested',i,i+1]))
    run(args.stages,str(Path(__file__).with_name(f'nested_{args.stages}.json')),False,extra)
