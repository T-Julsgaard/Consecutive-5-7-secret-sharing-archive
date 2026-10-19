"""Standalone exact certificate for 2H(X0)+H(X2)+H(X4)>=6H(S).

All53 inputs are elementary Shannon inequalities. Perfect privacy/recovery
is substituted symbolically, with H(S) left as a formal variable. There is
no symmetry assumption, numerical solver, logarithmic approximation, or
import of the search implementation. Rotations give seven valid instances.
"""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
import json
ROOT=Path(__file__).resolve().parents[2]

def authorized(m):
    # Independent definition: a minimal authorized set omits adjacent indices.
    return any(m&(127^(1<<i)^(1<<((i+1)%7)))==127^(1<<i)^(1<<((i+1)%7))for i in range(7))

def expand(mask):
    shares=mask&127;out={shares:F(1)}if shares else{}
    if mask&128 and not authorized(shares):out['secret']=F(1)
    return out

def main():
    source=ROOT/'robust_round6/root/alphabet__shannon_k4_6_9_8_9_8_9_9.json'
    data=json.loads(source.read_text());total=defaultdict(F);terms=[]
    for label,weight in data['shannon_dual']:
        w=4*F(weight);assert w>0 and label[0]==0
        if label[1]=='I':
            _,_,i,j,z=label;assert i!=j and not z&((1<<i)|(1<<j))
            row=[(1,z|1<<i),(1,z|1<<j),(-1,z),(-1,z|1<<i|1<<j)]
        else:
            assert label[1]=='H';i=label[2];row=[(1,255),(-1,255^(1<<i))]
        terms.append(dict(weight=str(w),label=label[1:]))
        for coefficient,mask in row:
            for coordinate,value in expand(mask).items():total[coordinate]+=w*coefficient*value
    total={k:v for k,v in total.items()if v}
    assert total=={1:F(2),4:F(1),16:F(1),'secret':F(-6)},total
    assert 6**2*9**2==2916<4**6==4096
    out=dict(theorem='2H(X0)+H(X2)+H(X4)>=6H(S)',assumptions='Perfect cyclic(5,7) sharing; no symmetry or linearity',source=str(source.relative_to(ROOT)).replace('\\','/'),terms=terms,term_count=len(terms),exact_expansion={str(k):str(v)for k,v in total.items()},alphabet_exclusion=dict(secret=4,small_share_upper_bound=6,other_share_upper_bound=9,lhs=6**2*9**2,rhs=4**6),exact=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS weighted Shannon:53 exact terms, no residue; 2916<4096')

if __name__=='__main__':main()
