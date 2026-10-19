"""Optimize a valid joint time chain with additional unconditional ZY rows.

Unlike the earlier selected-one-auxiliary catalogue test, these rows involve
four simultaneous source reductions. All are ordinary Zhang--Yeung rows
on aggregate labels and therefore remain valid for almost-entropic tuples.
"""
import os
os.environ['OMP_NUM_THREADS']='1';os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
import sys,json,argparse
ROOT=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(ROOT/'.deps'),str(ROOT/'robust_round5/entropy')]
from joint_exact_chain import run

def mi(a,b,c=0):return [(1,a|c),(1,b|c),(-1,a|b|c),(-1,c)]
def zy(p,q,r,s):
    return mi(p,q,r)+mi(p,q,s)+mi(r,s)+[(-v,m)for v,m in mi(p,q)]+mi(p,q,r)+mi(p,r,q)+mi(q,r,p)

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--stages',type=int,default=4);ap.add_argument('--stationary',action='store_true');ap.add_argument('--output');args=ap.parse_args()
    source=json.loads((ROOT/'robust_round6/stability/higher_joint_matus.json').read_text());extra=[];seen=set()
    for row in source['cuts']:
        p,q=row['pair'];r=row['conditioner'];s=row['other_conditioner']
        if max(p,q,r,s)>=1<<(8+args.stages):continue
        terms=zy(p,q,r,s);key=tuple(terms)
        if key in seen:continue
        seen.add(key);extra.append((terms,['ZY',p,q,r,s]))
    print('Additional valid ZY rows',len(extra),flush=True)
    run(args.stages,args.output or str(Path(__file__).with_name(f'joint_zy_{args.stages}'+('_stationary'if args.stationary else'')+'.json')),args.stationary,extra)
