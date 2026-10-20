"""Independent matching audit of the fixed 72-row ternary rectangle core.

Enumerates decoder-compatible perfect matchings T->U,T->V, not subsets of
source rows. No construction/discovery implementation is imported.
"""
from collections import Counter,defaultdict
from itertools import combinations,permutations,product
from pathlib import Path
import json
import time

ROOT=Path(__file__).resolve().parents[2]


def marginal(rows,coordinates):
    return Counter(tuple(row[i] for i in coordinates) for row in rows)


def independent(rows,a,b,c=()):
    ma,mb,mc=(marginal(rows,x) for x in (a,b,c))
    mac,mbc,mabc=(marginal(rows,x) for x in (a+c,b+c,a+b+c))
    for av,bv,cv in product(ma,mb,mc):
        assert mabc[av+bv+cv]*mc[cv]==mac[av+cv]*mbc[bv+cv]


def deterministic(rows,given,target):
    seen={}
    for row in rows:
        key=tuple(row[i] for i in given);value=tuple(row[i] for i in target)
        assert key not in seen or seen[key]==value
        seen[key]=value


def main():
    start=time.monotonic()
    data=json.loads((ROOT/'research_sprint14/design/build_rectangle_core.json').read_text())
    f,g=data['U_decoder'],data['V_decoder']
    assert len(f)==len(g)==6
    assert all(Counter(row)=={0:2,1:2,2:2} for row in f+g)
    rows=[(s,u,v,t) for s,t,u,v in product(range(3),range(6),range(6),range(6))
          if f[t][u]==g[t][v]==s]
    assert len(rows)==72 and set(rows)==set(map(tuple,data['rows']))
    assert marginal(rows,(0,))=={(s,):24 for s in range(3)}
    assert all(marginal(rows,(j,))=={(i,):12 for i in range(6)} for j in (1,2,3))
    independent(rows,(1,),(3,));independent(rows,(2,),(3,))
    independent(rows,(1,),(2,),(0,3));independent(rows,(0,),(1,2))
    deterministic(rows,(1,3),(0,));deterministic(rows,(2,3),(0,))
    deterministic(rows,(0,1,2),(0,1,2,3))
    graph=set(marginal(rows,(1,2)))
    assert graph=={(u,v) for u,v in product(range(6),repeat=2)
                  if v!=u and v!=(u+1)%6}
    assert not any(all((u,v) in graph for u in us for v in vs)
                   for us in combinations(range(6),3) for vs in combinations(range(6),3))

    reports=[]
    for n in range(1,7):
        # For each T palette and secret, list compatible U/V bijections.
        matching_keys=0;tested=0;admissible=0;best=0
        for ts in combinations(range(6),n):
            matches=[]
            for decoder in (f,g):
                bysecret=[]
                for s in range(3):
                    palettes=defaultdict(list)
                    for symbols in permutations(range(6),n):
                        if all(decoder[t][a]==s for t,a in zip(ts,symbols)):
                            palettes[tuple(sorted(symbols))].append(symbols)
                    bysecret.append(palettes)
                common=set.intersection(*(set(palettes) for palettes in bysecret))
                matches.append({palette:tuple(bysecret[s][palette] for s in range(3))
                                for palette in common})
            for us,vs in product(matches[0],matches[1]):
                matching_keys+=1
                secret_choices=[]
                for s in range(3):
                    choices=[]
                    for up,vp in product(matches[0][us][s],matches[1][vs][s]):
                        choices.append(frozenset(zip(up,vp)))
                    secret_choices.append(choices)
                for secret_edges in product(*secret_choices):
                    tested+=1
                    distinct=len(set.union(*(set(edges) for edges in secret_edges)))
                    best=max(best,distinct)
                    if distinct==3*n:admissible+=1
            assert time.monotonic()-start<20,'bounded checker exceeded 20 seconds'
        assert admissible==0
        reports.append(dict(palette_size=n,common_palette_triples=matching_keys,
                            matching_triples_tested=tested,
                            maximum_distinct_UV_edges=best,admissible_W_fibers=admissible))
    expected=json.loads((ROOT/'research_sprint14/design/check_rectangle_core.json').read_text())
    assert [r['common_palette_triples'] for r in reports]==[r['common_keys'] for r in expected['fiber_report']]
    result=dict(verified=True,uniform_source_rows=72,secret_values=3,
        U_V_T_values=6,all_three_share_premises=True,UV_graph='K6,6 minus a 12-cycle',
        contains_K3_3=False,method='Decoder-compatible T-to-U and T-to-V bijections; no source-row subset enumeration.',
        fiber_reports=reports,admissible_W_fibers=0,
        scope='One fixed uniform three-share core. No admissible W even before exact-cover assembly; not a cyclic scheme or universal bound.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
