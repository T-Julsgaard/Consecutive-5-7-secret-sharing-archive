"""Independent exact checks of parameter minimization and a local CI pitfall."""
from fractions import Fraction as Q
from math import isqrt
from itertools import product
import json


def check_parameters():
    checked=0
    for j in range(101):
        for d in range(1,101):
            q=isqrt(j//d)
            candidates={max(1,q),max(1,q+1)}
            candidate=min(Q(j,k)+(k-1)*d for k in candidates)
            brute=min(Q(j,k)+(k-1)*d for k in range(1,102))
            assert candidate==brute,(j,d,candidates)
            # All larger k exceed k=1, since (k-1)d >= 101 > j.
            assert 101*d>j
            checked+=1
    return checked


def check_common_part():
    # X,Y independent fair bits, E=X xor Y xor N, P(N=1)=1/4.
    law={}
    for x,y,e in product(range(2),repeat=3):
        law[e,x,y]=Q(3 if e==x^y else 1,16)
    assert sum(law.values())==1
    for i,j in ((0,1),(0,2),(1,2)):
        for a,b in product(range(2),repeat=2):
            assert sum(p for row,p in law.items() if row[i]==a and row[j]==b)==Q(1,4)
    # B=(E,X), C=(E,Y) support graph: two connected K_{2,2}s.
    graph={}
    for (e,x,y),p in law.items():
        assert p>0
        b=('B',e,x);c=('C',e,y)
        graph.setdefault(b,set()).add(c);graph.setdefault(c,set()).add(b)
    unseen=set(graph);components=[]
    while unseen:
        seed=unseen.pop();component={seed};stack=[seed]
        while stack:
            for nxt in graph[stack.pop()]:
                if nxt not in component:
                    component.add(nxt);unseen.discard(nxt);stack.append(nxt)
        components.append(component)
    assert len(components)==2 and all(len(c)==4 for c in components)
    assert all(len({v[1] for v in c})==1 for c in components)
    # Conditional dependence is strict, proved with rational probabilities.
    assert law[0,0,0]/Q(1,2)==Q(3,8)!=Q(1,4)
    return dict(exact_pairwise_independence=True,support_components=2,
                maximal_common_function='E (up to deterministic relabeling)',
                conditional_independence_failure='P(X=0,Y=0|E=0)=3/8, product=1/4',
                conclusion='B,C have no common information of entropy I(B;C): their maximal common part is E and I(B;C)>H(E).',
                limitation='Local counterexample only; does not satisfy the seven-person secret-sharing constraints.')


if __name__=='__main__':
    print(json.dumps(dict(parameter_tests=check_parameters(),local_common_part=check_common_part()),indent=2))
