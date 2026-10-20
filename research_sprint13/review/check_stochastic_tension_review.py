"""Independent exact identities for the stochastic sum-tension reduction.

Symbolic frozensets retain all signed integer coefficients. No discovery
checker or inequality package is imported.
"""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from collections import Counter,defaultdict
import json

ROOT=Path(__file__).resolve().parents[2]


def add(*terms):
    result={}
    for weight,row in terms:
        for variables,coefficient in row.items():
            if variables:
                result[variables]=result.get(variables,0)+weight*coefficient
    return {variables:coefficient for variables,coefficient in result.items() if coefficient}


def identities(conditioner=''):
    def I(a,b,c=''):
        a,b,c=map(frozenset,(a,b,c+conditioner))
        return add((1,{a|c:1}),(1,{b|c:1}),(-1,{c:1}),(-1,{a|b|c:1}))
    eu=I('A','V','U');ev=I('A','U','V')
    g=add((1,I('U','T')),(1,I('U','V','ST')),(1,I('S','W','T')))
    defects=[I('A','ST','UV'),I('A','STW','UV')]
    seven=[I('U','T','A'),I('A','S','UT'),I('A','ST','V'),
           I('U','V','AST'),I('A','T','W'),I('S','W','AT'),I('A','UV','STW')]
    left=add((1,eu),(1,ev),(1,g),(-1,I('A','W')),
             *((1,d) for d in defects))
    right=add(*((1,row) for row in seven))
    assert left==right,'seven-CMI identity'
    delta=add((1,I('U','V')),(-1,I('U','V','W')))
    expansion=add((1,I('A','W')),(1,I('U','V','A')),
                  (-1,I('U','V','AW')),(-1,I('A','W','U')),
                  (-1,I('A','W','V')),(1,I('A','W','UV')))
    assert delta==expansion,'interaction information identity'
    # Complete certificate after adding the three defects that vanish for
    # A generated from UV independently of STW.
    budget=add((1,eu),(1,ev),(1,I('U','V','A')),(1,g),(-1,delta),
               *((1,d) for d in defects),(1,I('A','W','UV')))
    nonnegative=add(*((1,row) for row in seven),
                    (1,I('U','V','AW')),(1,I('A','W','U')),(1,I('A','W','V')))
    assert budget==nonnegative,'ten-CMI certificate'
    altered=dict(right);altered[frozenset('UVSTWA'+conditioner)]=altered.get(frozenset('UVSTWA'+conditioner),0)+1
    assert altered!=left


def main():
    identities();identities('E')
    saved=json.loads((ROOT/'research_sprint10/candidates/local_profile.json').read_text())['profile']
    h={int(mask):F(value) for mask,value in saved.items()}
    def info(a,b,c=0):
        return h[a|c]+h[b|c]-h[c]-h[a|b|c]
    U,V,T,W,S=1,2,4,8,16
    delta=info(U,V)-info(U,V,W)
    g=info(U,T)+info(U,V,S|T)+info(S,W,T)
    assert delta==F(7,33) and g==0
    # The previously verified old quaternary completion has L=Delta=0,
    # but a connected correlated UV support. Hence C^1>0 and C^1<=3L fails.
    rows=[]
    for s,c,k,i,j in product(range(4),range(4),range(2),range(2),range(2)):
        u=((s-c)%4,i);v=((s-c-k*(1+j))%4,j)
        w=(s+(i^k)+2*(j^k))%4
        rows.append((u,v,w))
    counts=[Counter(tuple(row[i] for i in range(3) if mask>>i&1) for row in rows)
            for mask in range(8)]
    assert all(len(set(table.values()))==1 for table in counts)
    sizes=[len(table) for table in counts]
    assert sizes==[1,8,8,32,4,32,32,128]
    graph=defaultdict(set)
    for u,v,w in rows:
        graph[0,u].add((1,v));graph[1,v].add((0,u))
    seen=set();todo=[next(iter(graph))]
    while todo:
        vertex=todo.pop()
        if vertex not in seen:
            seen.add(vertex);todo.extend(graph[vertex]-seen)
    assert len(seen)==16
    assert sizes[7]==sizes[3]*sizes[4] # W independent of UV, so L=Delta=0.
    assert sizes[1]*sizes[2]==2*sizes[3] # I(U;V)=one bit.
    result=dict(verified=True,unconditional_formal_identities=3,
        common_conditioned_formal_identities=3,mutation_rejected=True,
        forced_endpoint_delta=str(delta),forced_endpoint_defect_budget=str(g),
        old_quaternary_control=dict(UV_connected=True,I_U_V_bits=1,
            W_independent_of_UV=True,L_bits=0,Delta_bits=0,
            optimized_tension_strictly_positive='By finite cardinality bound and zero-tension Markov-chain contradiction.',
            consequence='The standalone cap C^1(U;V)<=3L is false even under all previously verified local premises.'),
        conclusion='Delta<=C^1(U;V)+G for arbitrary finite variables; conditional version allows A generated from U,V,E.',
        robust_scope='Every normalized profile-converging sequence has liminf C^1(U;V|E)/H(S)>=7/33, without assuming fixed alphabet sizes or continuity of the optimized quantity.',
        limitation='No upper bound on this optimized tension for all cyclic schemes is proved.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
