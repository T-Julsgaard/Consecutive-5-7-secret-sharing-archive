"""Seven jointly compatible FIRST-stage source AK auxiliaries, bounded LP.

These are AK(M55,A86), not the older AK(43,212) family or the selected
weighted-error auxiliaries that can all collapse to literal E tuples.
The first-stage source equations fix H(U_i)=H(A_i)-H(A_i|M_i), and all
subset conditional entropies, while retaining every original spectator.
"""
from pathlib import Path
from fractions import Fraction as Q
import sys,json,argparse
ROOT=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(ROOT/'.deps'),str(ROOT/'unrestricted_round3'),str(ROOT/'entropy')]
import joint_ak
from shannon import transform

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--count',type=int,default=7);p.add_argument('--free-base',action='store_true');a=p.parse_args()
    current=json.loads((ROOT/'robust_round4/entropy/sharpened_k_4.json').read_text())
    joint_ak.BASE=list(map(Q,current['primal'][:17]))
    pairs=[[transform(55,i,1),transform(86,i,1)]for i in range(a.count)]
    target=Path(__file__).with_name(f'rotated_source_{a.count}{"_free"if a.free_base else""}.json')
    joint_ak.solve(pairs,str(target),limit=90,cyclic=a.count==7,free_base=a.free_base)
