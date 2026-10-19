"""Bounded exact non-Shannon challenge of the new refresh certificate.

The Zhang--Yeung row is tested on distinct atomic substitutions, with all
disjoint conditioners. This challenges a point, not an entire feasible face.
"""
from fractions import Fraction
from itertools import permutations
from math import lcm
from pathlib import Path
import argparse
import json
import time


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('profile')
    parser.add_argument('--seconds',type=float,default=20)
    parser.add_argument('--output',required=True)
    args=parser.parse_args()
    start=time.monotonic()
    data=json.loads(Path(args.profile).read_text())
    assert data['exact']
    values=[Fraction(v)/data['scale'] for v in data['profile_scaled']]
    den=lcm(*(v.denominator for v in values))
    h=[int(v*den) for v in values]
    n=data['atomic_variables'];full=(1<<n)-1
    count=0;minimum=None;negative=[];complete=True
    for atoms in permutations(range(n),4):
        a,b,c,d=[1<<i for i in atoms]
        # The row is symmetric under a,b; avoid duplicate cases.
        if a>b:
            continue
        terms={}
        def mi(x,y,z=0,w=1):
            for coeff,mask in [(1,x|z),(1,y|z),(-1,z),(-1,x|y|z)]:
                terms[mask]=terms.get(mask,0)+w*coeff
        mi(a,b,c,2);mi(a,b,d);mi(c,d);mi(a,b,w=-1);mi(a,c,b);mi(b,c,a)
        terms=[(mask,coeff) for mask,coeff in terms.items() if coeff]
        rem=full^(a|b|c|d);z=rem
        while True:
            slack=sum(coeff*h[mask|z] for mask,coeff in terms)
            count+=1
            if minimum is None or slack<minimum:
                minimum=slack
                best=dict(atoms=list(atoms),conditioner=z,slack=str(Fraction(slack,den)))
            if slack<0 and len(negative)<20:
                negative.append(dict(atoms=list(atoms),conditioner=z,slack=str(Fraction(slack,den))))
            if not z:
                break
            z=(z-1)&rem
        if time.monotonic()-start>args.seconds:
            complete=False
            break
    out=dict(source=args.profile,complete=complete,ordered_atomic_rows_modulo_ab_symmetry=count,
        common_denominator=str(den),minimum=best,violations_saved=negative,
        seconds=time.monotonic()-start,
        scope='Zhang-Yeung: four distinct atoms and all disjoint conditioners only. Rejecting a point does not exclude its endpoint face; passing does not establish almost-entropic realization.')
    Path(args.output).write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
