"""Exact actual-law counterexamples to componentwise independence preservation.

Only stdlib enumeration and rational probabilities are used. The component
graph is constructed from projections, not supplied linear invariants.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path
import json


def marginal(law,coords):
    out=defaultdict(Fraction)
    for row,p in law.items():
        out[tuple(row[i] for i in coords)]+=p
    return dict(out)


def functional(law,given,target):
    values={}
    for row in law:
        a=tuple(row[i] for i in given)
        b=tuple(row[i] for i in target)
        assert a not in values or values[a]==b
        values[a]=b


def independent(law,a,b,c=()):
    ab=marginal(law,a+b+c)
    ac=marginal(law,a+c)
    bc=marginal(law,b+c)
    cc=marginal(law,c)
    for key,p in ab.items():
        x=key[:len(a)];y=key[len(a):len(a)+len(b)];z=key[len(a)+len(b):]
        assert p*cc[z]==ac[x+z]*bc[y+z]


def entropy(law,coords):
    probs=marginal(law,coords)
    assert len(set(probs.values()))==1
    n=len(probs)
    assert n&(n-1)==0
    return n.bit_length()-1


def mi(law,a,b,c=()):
    union=lambda *sets:tuple(sorted(set().union(*map(set,sets))))
    return entropy(law,union(a,c))+entropy(law,union(b,c))-entropy(law,c)-entropy(law,union(a,b,c))


def premises(law,extra_independences=True):
    assert sum(law.values())==1 and all(p>0 for p in law.values())
    ps=marginal(law,(0,))
    assert set(ps.values())=={Fraction(1,2)}
    for mask in range(16):
        given=tuple(i+1 for i in range(4) if mask>>i&1)
        auth=mask&5==5 or mask&6==6 or mask&11==11
        if auth:
            functional(law,given,(0,))
        else:
            independent(law,(0,),given)
    for pair in ((1,2),(1,4),(2,4),(3,4)):
        functional(law,(0,)+pair,(0,1,2,3,4))
    if extra_independences:
        independent(law,(1,),(3,))
        independent(law,(2,),(3,))
        independent(law,(1,),(2,),(0,3))


def component_graph(law):
    rows=list(law)
    parent=list(range(len(rows)))
    def find(i):
        while parent[i]!=i:
            parent[i]=parent[parent[i]]
            i=parent[i]
        return i
    for pair in ((1,2),(1,4),(2,4),(3,4)):
        seen={}
        for i,row in enumerate(rows):
            key=tuple(row[j] for j in pair)
            if key in seen:
                parent[find(i)]=find(seen[key])
            seen[key]=i
    groups=defaultdict(list)
    for i,row in enumerate(rows):
        groups[find(i)].append(row)
    return list(groups.values())


def check(kind):
    law={};invariant={};source_rows={}
    for s,c,k,i,j in product(range(2),repeat=5):
        u=(s^c,i);v=(s^c^k,j);t=(c,k)
        if kind=='ST_Markov':
            w=(i^j,s^k^i);z=i^j
        elif kind=='UT_independence':
            w=(i^k,s^k^j);z=i^k
        elif kind=='VT_independence':
            w=(j^k,s^k^i);z=j^k
        else:
            raise ValueError(kind)
        row=(s,u,v,t,w)
        assert row not in law
        law[row]=Fraction(1,32)
        invariant[row]=z
        source_rows[s,c,k,i,j]=row
    premises(law)
    components=component_graph(law)
    assert len(components)==2
    assert {frozenset(rows) for rows in components}=={
        frozenset(row for row in law if invariant[row]==z) for z in range(2)}
    moves=[]
    for pair in ((1,2),(1,4),(2,4),(3,4)):
        ds=set()
        for source,row in source_rows.items():
            opposite=[a for a,r in source_rows.items() if a[0]!=source[0] and
                      tuple(r[x] for x in pair)==tuple(row[x] for x in pair)]
            assert len(opposite)==1
            ds.add(tuple(x^y for x,y in zip(source,opposite[0])))
        assert len(ds)==1
        moves.append(next(iter(ds)))
    span={(0,)*5}
    for d in moves:
        span|={tuple(x^y for x,y in zip(a,d)) for a in list(span)}
    assert len(span)==16
    checks=[]
    for rows in components:
        component={row:Fraction(1,len(rows)) for row in rows}
        premises(component,False)
        defects=[mi(component,(1,),(3,)),mi(component,(2,),(3,)),mi(component,(1,),(2,),(0,3))]
        expected={'ST_Markov':[0,0,1],'UT_independence':[1,0,0],'VT_independence':[0,1,0]}[kind]
        assert defects==expected
        checks.append(dict(rows=len(rows),component_value=invariant[rows[0]],
                           secret_probabilities=[str(p) for p in marginal(component,(0,)).values()],
                           defects_bits=dict(I_U_T=defects[0],I_V_T=defects[1],I_U_V_given_S_T=defects[2]),
                           all_privacy_recovery_completion_preserved=True))
    # The unconditioned law really has all three extra independences exactly.
    assert [mi(law,(1,),(3,)),mi(law,(2,),(3,)),mi(law,(1,),(2,),(0,3))]==[0,0,0]
    delta=mi(law,(1,),(2,))-mi(law,(1,),(2,),(4,))
    L=mi(law,(1,),(4,),(2,))+mi(law,(2,),(4,),(1,))
    assert delta==-1 and L==2
    return dict(kind=kind,positive_rows=32,all_full_local_premises=True,
                pair_preserving_secret_change_moves=moves,move_span_size=len(span),
                original_Delta=delta,original_L=L,
                components=checks,law_rows=[list(row) for row in law])


def main():
    controls=[check(kind) for kind in ('ST_Markov','UT_independence','VT_independence')]
    result=dict(verified=True,controls=controls,
                scope='Three actual binary linear local schemes. Support-component conditioning '
                'can violate each extra CI separately; no cyclic construction or new complexity bound.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(verified=True,controls=[dict(kind=x['kind'],positive_rows=x['positive_rows'],
        components=x['components']) for x in controls]),indent=2))


if __name__=='__main__':
    main()
