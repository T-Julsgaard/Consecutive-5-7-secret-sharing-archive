"""Exact control: a Markov mediator need not contain a deterministic common part."""
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
import json


def main():
    p=defaultdict(F)
    for t,n1,n2 in product(range(2), repeat=3):
        p[t,t^n1,t^n2] += F(1,2)*([F(3,4),F(1,4)][n1])*([F(3,4),F(1,4)][n2])
    assert sum(p.values())==1
    for t,u,v in product(range(2), repeat=3):
        pt=sum(q for (a,b,c),q in p.items() if a==t)
        ptu=sum(q for (a,b,c),q in p.items() if a==t and b==u)
        ptv=sum(q for (a,b,c),q in p.items() if a==t and c==v)
        assert p[t,u,v]*pt==ptu*ptv
    uv={ (u,v):sum(q for (t,a,b),q in p.items() if (a,b)==(u,v))
         for u,v in product(range(2),repeat=2)}
    assert all(q>0 for q in uv.values())
    # Connected complete bipartite support forces any deterministic function
    # simultaneously of U and V to be constant.
    assert uv[1,1]==F(5,16)
    pu=sum(q for (u,v),q in uv.items() if u==1)
    pv=sum(q for (u,v),q in uv.items() if v==1)
    assert pu==pv==F(1,2) and uv[1,1]!=pu*pv
    out=dict(verified=True,conditional_independence='U independent V given T',
        joint_uv={str(k):str(v) for k,v in uv.items()},
        common_deterministic_functions='constant only',
        nonzero_mutual_information_witness=dict(p11=str(uv[1,1]),product=str(pu*pv)),
        scope='This is not a secret-sharing construction or endpoint realization.')
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
