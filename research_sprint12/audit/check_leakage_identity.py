"""Exact Shannon identity and finite-k stress test for the proposed L3 target.

No solver, source distribution, or new unrestricted bound is asserted.
"""
from fractions import Fraction as F
from pathlib import Path
import json

S,U,V,T,W,K=[1<<i for i in range(6)]


def add(*terms):
    result={}
    for scale,term in terms:
        for mask,value in term.items():
            if mask:
                result[mask]=result.get(mask,F(0))+scale*value
    return {mask:value for mask,value in result.items() if value}


def h(mask):
    return {mask:F(1)} if mask else {}


def cond(a,b=0):
    return add((1,h(a|b)),(-1,h(b)))


def info(a,b,c=0):
    return add((1,h(a|c)),(1,h(b|c)),(-1,h(c)),(-1,h(a|b|c)))


def main():
    error=add((1,info(U,T)),(1,info(U,V,S|T)),(1,info(S,W,T)))
    lhs=add((1,cond(K,U)),(1,cond(K,V)),(1,error),(-1,info(K,W)))
    slacks=[info(U,T,K),info(K,S,U|T),info(K,S|T,V),
            info(U,V,K|S|T),cond(K,U|V|S|T),info(K,T,W),
            info(S,W,K|T),cond(K,S|T|W)]
    assert lhs==add(*[(1,term) for term in slacks])

    leakage=add((1,info(U,W,V)),(1,info(V,W,U)))
    delta=add((1,info(U,V)),(-1,info(U,V,W)))
    # The remaining term vanishes for K determined by U,V.
    chain=add((1,delta),(1,leakage),(-1,info(K,W)),
              (-1,info(W,U|V,K)),(1,info(W,K,U|V)))
    assert not chain

    endpoint_delta=F(7);endpoint_leakage=F(2);endpoint_J=F(16)
    def bound(k):
        return F(k-1,2)*endpoint_leakage+endpoint_J/k
    assert bound(4)==endpoint_delta
    # Exact successive differences prove the minimum over ALL positive integers.
    assert all(F(1)-F(16,k*(k+1))<0 for k in range(1,4))
    assert F(1)-F(16,4*5)>0
    # k*(k+1) increases thereafter, so all later differences remain positive.
    assert F(3)*endpoint_leakage==6<endpoint_delta
    out=dict(verified=True,Shannon_terms=len(slacks),
             coefficient_identity='H(K|U)+H(K|V)+I(U;T)+I(U;V|ST)+I(S;W|T)-I(K;W) = sum of eight nonnegative Shannon terms',
             chain_rule_identity_verified=True,
             finite_k_consequence='Delta <= (k-1)*L/2 + J/k under the stated premises',
             endpoint_integer_units=dict(delta=7,L=2,J=16),
             optimal_positive_integer_k=4,endpoint_bound='7',
             all_positive_integer_k_verified_by_successive_difference=True,
             conjectured_L3_RHS='6',
             scope='Exact identity and limitation of the existing extension argument; L3 is NOT proved.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
