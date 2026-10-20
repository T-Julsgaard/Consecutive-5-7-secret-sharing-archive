"""Exact stochastic-auxiliary leakage/tension identity audit.

No source optimizer, asymptotic assumption, or numerical inequality is used.
"""
import json
from pathlib import Path

S,U,V,T,W,A = [1 << i for i in range(6)]


def add(*terms):
    out = {}
    for scale, term in terms:
        for mask, coefficient in term.items():
            if mask:
                out[mask] = out.get(mask,0)+scale*coefficient
    return {mask:coefficient for mask,coefficient in out.items() if coefficient}


def h(mask):
    return {mask:1} if mask else {}


def mi(x,y,z=0):
    return add((1,h(x|z)),(1,h(y|z)),(-1,h(z)),(-1,h(x|y|z)))


def main():
    e = add((1,mi(A,V,U)),(1,mi(A,U,V)))
    G = add((1,mi(U,T)),(1,mi(U,V,S|T)),(1,mi(S,W,T)))
    markov_defects = add((1,mi(A,S|T,U|V)),(1,mi(A,S|T|W,U|V)))
    seven = [mi(U,T,A),mi(A,S,U|T),mi(A,S|T,V),mi(U,V,A|S|T),
             mi(A,T,W),mi(S,W,A|T),mi(A,U|V,S|T|W)]
    assert add((1,e),(1,G),(-1,mi(A,W)),(1,markov_defects)) == add(*[(1,x) for x in seven])
    delta = add((1,mi(U,V)),(-1,mi(U,V,W)))
    tension = add((1,e),(1,mi(U,V,A)))
    # An unconditional exact identity with explicit auxiliary-Markov defects.
    ten = seven+[mi(U,V,A|W),mi(A,W,U),mi(A,W,V)]
    assert add((1,tension),(1,G),(-1,delta),(1,markov_defects),
               (1,mi(A,W,U|V))) == add(*[(1,x) for x in ten])
    result = dict(verified=True,formal_integer_identities=2,
                  auxiliary_markov='A independent of S,T,W given U,V',
                  leakage_terms=len(seven),tension_terms=len(ten),
                  inequality='Delta <= I(A;V|U)+I(A;U|V)+I(U;V|A)+G',
                  G='I(U;T)+I(U;V|S,T)+I(S;W|T)',
                  optimized_consequence='Delta <= C1(U;V)+G for finite source laws',
                  scope='Reduction to an established source functional, not a new lower bound; a universal C1<=3L cap is refuted by the separate old-core control.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
