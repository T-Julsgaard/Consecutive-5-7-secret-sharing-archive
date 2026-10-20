"""Independent exact finite audit of the core and ALL possible W fibers.

No generator, optimizer, NumPy, or shared probability-checker imports.
"""
from itertools import combinations, product
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent


def projection(rows,indices):
    return Counter(tuple(row[i] for i in indices) for row in rows)


def independent(rows,A,B,C=()):
    # Exact conditional independence by integer probability identities.
    AC,BC,ABC=projection(rows,A+C),projection(rows,B+C),projection(rows,A+B+C)
    CC=projection(rows,C)
    for values in product(*(sorted({r[i] for r in rows}) for i in A+B+C)):
        a=values[:len(A)];b=values[len(A):len(A)+len(B)];c=values[len(A)+len(B):]
        if ABC[a+b+c]*CC[c]!=AC[a+c]*BC[b+c]:return False
    return True


def determines(rows,A,B):
    functions={}
    for row in rows:
        a=tuple(row[i] for i in A);b=tuple(row[i] for i in B)
        if a in functions and functions[a]!=b:return False
        functions[a]=b
    return True


def main():
    data=json.loads((HERE/'build_rectangle_core.json').read_text())
    f,g=data['U_decoder'],data['V_decoder']
    rows=[(f[t][u],u,v,t) for t,u,v in product(range(6),repeat=3)
          if f[t][u]==g[t][v]]
    assert sorted(rows)==sorted(map(tuple,data['rows']))
    assert len(rows)==72 and len(set(rows))==72
    assert all(set(projection(rows,(j,)).values())=={12} for j in (1,2,3))
    assert set(projection(rows,(0,)).values())=={24}
    assert independent(rows,(1,),(3,))
    assert independent(rows,(2,),(3,))
    assert independent(rows,(1,),(2,),(0,3))
    assert independent(rows,(0,),(1,2))
    assert determines(rows,(1,3),(0,)) and determines(rows,(2,3),(0,))
    assert determines(rows,(0,1,2),(3,))
    graph=set(projection(rows,(1,2)))
    assert graph=={(u,v) for u,v in product(range(6),repeat=2)
                   if v not in (u,(u+1)%6)}
    graph_palettes=[]
    for U in combinations(range(6),4):
        for V in combinations(range(6),4):
            edges={(u,v) for u in U for v in V}&graph
            if all(sum((u,v) in edges for v in V)>=3 for u in U) and all(
                    sum((u,v) in edges for u in U)>=3 for v in V):
                assert len(edges)==12
                graph_palettes.append([list(U),list(V)])
    assert len(graph_palettes)==3
    fiber_report=[]
    for n in range(1,7):
        groups=[]
        for s in range(3):
            group=defaultdict(list)
            source=[i for i,r in enumerate(rows) if r[0]==s]
            for choice in combinations(source,n):
                pal=tuple(tuple(sorted(rows[i][j] for i in choice)) for j in (1,2,3))
                if any(len(set(p))!=n for p in pal):continue
                uv=frozenset((rows[i][1],rows[i][2]) for i in choice)
                group[pal].append(uv)
            groups.append(group)
        common=set.intersection(*(set(g) for g in groups))
        descriptions=[];valid=0
        for key in sorted(common):
            tested=0;max_union=0
            for a,b,c in product(*(g[key] for g in groups)):
                tested+=1
                distinct=len(a|b|c)
                max_union=max(max_union,distinct)
                if distinct==3*n:valid+=1
            descriptions.append({"U":key[0],"V":key[1],"T":key[2],
                                 "matching_counts":[len(g[key]) for g in groups],
                                 "tested":tested,"maximum_distinct_UV":max_union})
        assert valid==0
        fiber_report.append({"n":n,"palette_keys_by_secret":[len(g) for g in groups],
                             "common_keys":len(common),"valid_fibers":valid,
                             "common_key_certificates":descriptions})
    result={"core_rows":len(rows),"all_three_share_premises":True,
            "n4_graph_only_UV_palettes":graph_palettes,
            "fiber_report":fiber_report,"admissible_W_fibers":0,
            "scope":"same positive 72-row support under any strictly positive reweighting; arbitrary W labels cannot repair it; dropping rows or tensor powers not covered"}
    (HERE/'check_rectangle_core.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({"rows":len(rows),"all_core_premises":True,
                      "common_keys_by_n":[r['common_keys'] for r in fiber_report],
                      "admissible_W_fibers":0}))


if __name__=='__main__':main()
