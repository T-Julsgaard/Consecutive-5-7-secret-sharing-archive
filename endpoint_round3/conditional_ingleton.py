"""Bounded scan of endpoint-identically-zero Double-Markov premises.

These conditional Ingleton implications are valid for almost-entropic points;
Ingleton itself is NOT imposed on arbitrary schemes. The purpose is endpoint
face refinement, not improving the known uniform 3/2 lower bound.
"""
from pathlib import Path
from fractions import Fraction as F
import sys,json,time
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'nonlinear_round3'))
from check_zy_endpoint import endpoint,rotate,mutual
import numpy as np

def main():
    start=time.monotonic()
    h0=np.array([int(v*4) for v in endpoint(F(23,4))],dtype=np.int64)
    h1=np.array([int(v*4) for v in endpoint(F(6))],dtype=np.int64)
    conditioners=[e for e in range(256) if min(rotate(e,t,s) for t in range(7) for s in (-1,1))==e]
    minimum=0;witness=None;count=0
    for e in conditioners:
        groups=np.array([m for m in range(256) if not m&e],dtype=np.int64)
        actions=[[rotate(int(m),t,s) for m in groups] for t in range(7) for s in (-1,1) if rotate(e,t,s)==e]
        seen=set();c=groups[:,None];d=groups[None,:];cd=c|d
        for ai,a in enumerate(groups):
            for bi in range(ai,len(groups)):
                b=groups[bi]
                if (int(a),int(b)) in seen:continue
                seen.update(tuple(sorted((act[ai],act[bi]))) for act in actions)
                slack=mutual(h1,c,d,a|e)+mutual(h1,c,d,b|e)+mutual(h1,a,b,e)-mutual(h1,c,d,e)
                if slack.min()>=0:continue
                valid=np.zeros_like(slack,dtype=bool)
                for anchor in (a,b):
                    zero=np.ones_like(slack,dtype=bool)
                    for h in (h0,h1):
                        zero &= mutual(h,anchor,d,c|e)==0
                        zero &= mutual(h,anchor,c,d|e)==0
                    valid |= zero
                count+=int(valid.sum())
                candidate=np.where(valid,slack,0)
                low=int(candidate.min())
                if low<minimum:
                    minimum=low;ci,di=np.unravel_index(candidate.argmin(),candidate.shape)
                    witness=[int(a),int(b),int(groups[ci]),int(groups[di]),int(e)]
    result=dict(description=__doc__,minimum_slack_at_t6=str(F(minimum,4)),witness=witness,
                conditioned_AB_orbits=15255,CD_tests=276376329,
                tested_premises='For either A or B, I(A;D|C,E)=I(A;C|D,E)=0 identically on the symmetric endpoint line',
                eligible_tests_in_negative_AB_blocks=count,seconds=time.monotonic()-start)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()
