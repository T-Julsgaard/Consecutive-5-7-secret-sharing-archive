"""Exact aggregate Double Markov saturation test on a joint-stage marginal.

This is a fixed rational polymatroid test, not an entropy-realizability claim.
All labels, all functional closures, and all unordered pair/target triples
are considered. A zero defect with positive residual needs a genuinely new
common part and is a candidate for a subsequent extension LP.
"""
from pathlib import Path
from itertools import combinations
from fractions import Fraction as Q
import json,argparse,time
from joint_stage_inequalities import table
import numpy as np
ROOT=Path(__file__).resolve().parents[2]

def main(args):
    stages=list(map(int,args.stages.split(',')));started=time.monotonic()
    h,scale=table(ROOT/'robust_round5/entropy/joint_exact_6_stationary.json',stages);n=8+len(stages)
    cl=[m|sum(1<<i for i in range(n)if h[m|1<<i]==h[m])for m in range(len(h))]
    groups=np.array(sorted(set(cl)),dtype=np.int64);zero=0;nontrivial=[];tests=0
    for x,y in combinations(groups,2):
        e=x&y;xy=x|y
        defects=h[groups|y]+h[xy]-h[y]-h[groups|xy]+h[groups|x]+h[xy]-h[x]-h[groups|xy]
        assert (defects>=0).all()
        indices=np.flatnonzero(defects==0);zero+=len(indices);tests+=len(groups)
        residuals=h[groups[indices]|e]+h[xy|e]-h[e]-h[groups[indices]|xy|e]
        for k in np.flatnonzero(residuals>0):
            nontrivial.append(dict(x=int(x),y=int(y),a=int(groups[indices[k]]),E=int(e),residual=str(Q(int(residuals[k]),scale))))
    out=dict(description=__doc__,stages=stages,source='robust_round5/entropy/joint_exact_6_stationary.json',closed_groups=len(groups),triples=tests,zero_defects=zero,nontrivial=nontrivial,seconds=time.monotonic()-started)
    Path(__file__).with_name('joint_dm_'+args.stages.replace(',','_')+'.json').write_text(json.dumps(out,indent=2)+'\n')
    print('stages',stages,'groups',len(groups),'triples',tests,'zero',zero,'nontrivial',len(nontrivial),'seconds',round(out['seconds'],2),flush=True)
    if nontrivial:print(nontrivial[:12],flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--stages',default='1,2');main(p.parse_args())
