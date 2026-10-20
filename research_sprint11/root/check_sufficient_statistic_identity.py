"""Exact coefficient proof of a quantitative fourth-share obstruction.

Only standard-library rational/integer coefficient maps are used. This checks
an identity in all 63 nonempty entropy coordinates, not a numerical sample.
"""
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import json

U,V,T,W,S,A = (1<<i for i in range(6))
OUT=Path(__file__).with_suffix('.json')


def add(*terms):
    out=defaultdict(F)
    for mult,row in terms:
        for m,c in row.items():
            out[m]+=mult*c
    return {m:c for m,c in out.items() if c and m}


def h(a,c=0):
    return add((1,{a|c:F(1)}),(-1,{c:F(1)}))


def mi(a,b,c=0):
    return add((1,h(a,c)),(1,h(b,c)),(-1,h(a|b,c)))


def main():
    coinfo=add((1,mi(U,V)),(-1,mi(U,V,W)))
    budget=add((1,h(A)),(-1,h(S)),(1,h(S,A|T)),
               (1,mi(S,T|W)),(1,mi(U,V,A)),(1,h(A,U)))
    slacks=[('I(A;T|W)',mi(A,T,W)),
            ('H(A|S,T,W)',h(A,S|T|W)),
            ('I(S;W|A,T)',mi(S,W,A|T)),
            ('I(A;W|V)',mi(A,W,V)),
            ('I(U;V|A,W)',mi(U,V,A|W)),
            ('I(A;V|U)',mi(A,V,U)),
            ('I(A;W|U)',mi(A,W,U)),
            ('H(A|U,V,W)',h(A,U|V|W))]
    left=add((1,budget),(-1,coinfo))
    right=add(*[(1,row) for name,row in slacks])
    assert left==right, (left,right)
    bad=dict(right);bad[63]=bad.get(63,F(0))+1
    assert left!=bad
    record=dict(verified=True,variables=['U','V','T','W','S','A'],
                inequality='I(U;V)-I(U;V|W) <= H(A)-H(S)+H(S|A,T)+I(S;T,W)+I(U;V|A)+H(A|U)',
                scope='Universal Shannon inequality; valid on the closed almost-entropic cone, also with a common conditioner.',
                identity='budget - [I(U;V)-I(U;V|W)] = sum of the eight nonnegative Shannon terms',
                slacks=[name for name,row in slacks],
                coefficients={str(m):str(c) for m,c in sorted(left.items())},
                mutation_rejected=True,
                limitation='Does not assert that a suitable A exists for arbitrary cyclic schemes.')
    OUT.write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps({k:v for k,v in record.items() if k!='coefficients'},indent=2))


if __name__=='__main__':
    main()
