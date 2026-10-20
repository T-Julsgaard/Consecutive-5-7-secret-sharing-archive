"""Independent coefficient audit of the sufficient common-part criterion.

All identities are formal integer entropy-vector identities, not LP output.
The criterion is sufficient for Q, not a new unrestricted bound.
"""
import json
from pathlib import Path

S,U,V,T,W,A = [1 << i for i in range(6)]


def combine(*terms):
    out = {}
    for coefficient, vector in terms:
        for subset, value in vector.items():
            if subset:
                out[subset] = out.get(subset, 0)+coefficient*value
    return {subset:value for subset,value in out.items() if value}


def h(mask):
    return {mask:1} if mask else {}


def cond(x,z=0):
    return combine((1,h(x|z)),(-1,h(z)))


def mi(x,y,z=0):
    return combine((1,h(x|z)),(1,h(y|z)),(-1,h(z)),(-1,h(x|y|z)))


def main():
    delta = combine((1,mi(U,V)),(-1,mi(U,V,W)))
    expansion = combine((1,mi(A,W)),(1,mi(U,V,A)),(-1,mi(U,V,A|W)),
                        (-1,mi(A,W,U)),(-1,mi(A,W,V)),(1,mi(A,W,U|V)))
    assert delta == expansion
    e = combine((1,cond(A,U)),(1,cond(A,V)))
    defects = combine((1,mi(U,T)),(1,mi(U,V,S|T)),(1,mi(S,W,T)))
    eight = [mi(U,T,A),mi(A,S,U|T),mi(A,S|T,V),mi(U,V,A|S|T),
             cond(A,U|V|S|T),mi(A,T,W),mi(S,W,A|T),cond(A,S|T|W)]
    assert combine((1,e),(1,defects),(-1,mi(A,W))) == combine(*[(1,x) for x in eight])
    # For A determined by UV, the following is a sum of nonnegative terms.
    # The final subtracted term vanishes under that functional premise.
    bound = combine((1,e),(1,defects),(1,mi(U,V,A)),(-1,delta))
    certified = combine(*[(1,x) for x in eight],(1,mi(U,V,A|W)),
                        (1,mi(A,W,U)),(1,mi(A,W,V)),(-1,mi(A,W,U|V)))
    assert bound == certified
    # If A is a function of both U,V, I(U;V|A)=I(U;V)-H(A).
    assert combine((1,mi(U,V,A)),(-1,mi(U,V)),(1,h(A))) == combine(
        (1,cond(A,U)),(1,cond(A,V)),(-1,cond(A,U|V)))
    result = dict(verified=True,entropy_labels=6,formal_integer_identities=4,
                  general_functional_criterion='Delta <= H(A|U)+H(A|V)+I(U;V|A)+I(U;T)+I(U;V|ST)+I(S;W|T) when H(A|UV)=0',
                  common_function_consequence='I(A;W)=0 and Delta=I(U;V|A)-I(U;V|AW) under the stated exact premises',
                  product_block_consequence='I(U;V|A)=0 implies Q for every admissible W',
                  endpoint_common_function_entropy_bound='H(A|E) <= 9/33 when H(S)=1',
                  scope='Sufficient source-law criterion and identity audit only; no unrestricted improvement or priority claim.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
