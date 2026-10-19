"""Bounded cutting planes: conditioned atomic ZY on a joint AK chain.

Every added row is an unconditional valid information inequality (ZY
applied conditionally on a literal aggregate). Only original participant
entropies are symmetrized; no symmetry of auxiliary labels is assumed.
"""
import os
os.environ['OMP_NUM_THREADS']='1';os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
from itertools import combinations
from fractions import Fraction as F
from collections import defaultdict
import argparse,json,time,sys
ROOT=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(ROOT/'.deps'),str(ROOT/'robust_round5/entropy')]
import numpy as np
from joint_exact_chain import run
from joint_stage_inequalities import table
from joint_zy_chain import zy

def conditioned(p,q,r,s,z):return [(v,m|z)for v,m in zy(p,q,r,s)]
def key(terms):
    d=defaultdict(int)
    for v,m in terms:d[m]+=v
    return tuple(sorted((m,v)for m,v in d.items()if v))

def separate(path,stages,limit):
    h,scale=table(path,list(range(1,stages+1)));n=8+stages;full=len(h)-1;records={}
    def mi(p,q,z):return h[p|z]+h[q|z]-h[p|q|z]-h[z]
    for p,q in combinations([1<<i for i in range(n)],2):
        for r in [1<<i for i in range(n)if not (p|q)>>i&1]:
            for s in [1<<i for i in range(n)if not (p|q|r)>>i&1]:
                rest=full^(p|q|r|s);zs=[];z=rest
                while True:
                    zs.append(z)
                    if not z:break
                    z=(z-1)&rest
                zs=np.array(zs,dtype=np.int64)
                v=2*mi(p,q,r|zs)+mi(p,q,s|zs)+mi(r,s,zs)-mi(p,q,zs)+mi(p,r,q|zs)+mi(q,r,p|zs)
                for i in np.flatnonzero(v<0):
                    z=int(zs[i]);terms=conditioned(p,q,r,s,z);kk=key(terms)
                    records.setdefault(kk,(int(v[i]),(p,q,r,s,z),terms))
    ordered=sorted(records.values(),key=lambda a:(a[0],a[1]))
    print('Conditioned atomic ZY distinct violations',len(ordered),'worst',str(F(ordered[0][0],scale))if ordered else'none',flush=True)
    return ordered[:limit],len(ordered),scale

def main(args):
    start=time.monotonic();dest=Path(__file__).with_name(f'joint_zy_separation_{args.stages}.json');history=[]
    first=ROOT/f'robust_round6/root/joint_zy_{args.stages}.json';path=first
    data=json.loads(path.read_text());extra=[(r['terms'],r['label'])for r in data['additional_inequalities']];seen={key(t)for t,l in extra}
    for iteration in range(args.rounds):
        if time.monotonic()-start>args.seconds:break
        candidates,count,scale=separate(path,args.stages,args.cuts);history.append(dict(iteration=iteration,bound=data['bound'],violations=count,worst=str(F(candidates[0][0],scale))if candidates else None))
        if not candidates:break
        for value,groups,terms in candidates:
            kk=key(terms)
            if kk not in seen:extra.append((terms,['ZYc',*groups]));seen.add(kk)
        data=run(args.stages,str(dest),False,extra)
        if data is None:break
        path=dest
        if F(data['bound'])>F(50,33):print('IMPROVEMENT CANDIDATE',data['bound'],flush=True)
    Path(__file__).with_name(f'joint_zy_history_{args.stages}.json').write_text(json.dumps(dict(description=__doc__,history=history,seconds=time.monotonic()-start),indent=2)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--stages',type=int,default=4);p.add_argument('--rounds',type=int,default=10);p.add_argument('--cuts',type=int,default=40);p.add_argument('--seconds',type=int,default=180);main(p.parse_args())
