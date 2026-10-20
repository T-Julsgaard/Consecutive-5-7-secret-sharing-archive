"""Independent direct decoder-cell audit of the specified C6 W-first lift.

Uses Latin-square conditional patterns and develops actual rows, avoiding
the discovery code's side-filter difference-multiset calculation.
"""
from collections import Counter,defaultdict
from itertools import permutations,combinations,product
from pathlib import Path
from fractions import Fraction
import json,time

ROOT=Path(__file__).resolve().parents[2]


def main():
    started=time.monotonic()
    identity=tuple(range(4));perms=list(permutations(range(4)))
    squares=[]
    def grow(rows):
        if len(rows)==4:
            squares.append(tuple(rows));return
        for row in perms:
            if all(row[t] not in [old[t] for old in rows] for t in range(4)):
                grow(rows+[row])
    grow([identity])
    partial=sorted({square[:3] for square in squares})
    patterns=[(u,v) for u,v in product(partial,repeat=2)
              if len({(u[s][t],v[s][t]) for s in range(3) for t in range(4)})==12]
    assert len(patterns)==48
    injections=list(permutations(range(6),4))
    stage=Counter();cell_distinct_types=Counter();markov_defects=Counter()
    for ts in combinations(range(6),4):
        sides={}
        for p in partial:
            accepted=[]
            for inject in injections:
                # Build the ENTIRE developed S,U,T projection. UT must be
                # full independent product with one valid decoded secret.
                cells={}
                valid=True
                for s,i,w in product(range(3),range(4),range(6)):
                    key=((inject[p[s][i]]+w)%6,(ts[i]+w)%6)
                    secret=(s+w)%3
                    if key in cells and cells[key]!=secret:
                        valid=False;break
                    cells[key]=secret
                if not valid or len(cells)!=36:continue
                # Each fixed T has two U values decoded as each secret.
                if any(Counter(cells[u,t] for u in range(6))!={0:2,1:2,2:2}
                       for t in range(6)):continue
                accepted.append(inject)
            sides[p]=accepted
        for up,vp in patterns:
            stage['T_pattern_pairs']+=1
            stage['U_candidates']+=len(sides[up]);stage['V_candidates']+=len(sides[vp])
            for ui,vi in product(sides[up],sides[vp]):
                stage['separately_filtered_joins']+=1
                developed=[]
                for s,i,w in product(range(3),range(4),range(6)):
                    developed.append(((s+w)%3,(ui[up[s][i]]+w)%6,
                                      (vi[vp[s][i]]+w)%6,(ts[i]+w)%6,w))
                assert len(set(developed))==72
                suv_labels=defaultdict(set)
                for s,u,v,t,w in developed:suv_labels[s,u,v].add(w)
                assert any(len(labels)>1 for labels in suv_labels.values())
                stage['SUV_completion_failure']+=1
                cells=defaultdict(list)
                for s,u,v,t,w in developed:cells[s,t].append((u,v))
                assert len(cells)==18 and all(len(rows)==4 for rows in cells.values())
                signature=tuple(sorted(Counter(len(set(rows)) for rows in cells.values()).items()))
                cell_distinct_types[signature]+=1
                cartesian=True
                for rows in cells.values():
                    uc,vc=Counter(u for u,v in rows),Counter(v for u,v in rows)
                    assert sorted(uc.values())==[2,2] and sorted(vc.values())==[2,2]
                    assert sorted(Counter(rows).values()) in ([1,1,1,1],[2,2])
                    if len(set(rows))!=4:cartesian=False
                # All ST cells have probability1/18. A two-pair cell is a
                # perfect binary matching with uniform margins (one MI bit);
                # a four-pair cell is the independent binary product.
                bad_cells=sum(len(set(rows))==2 for rows in cells.values())
                markov_defects[str(Fraction(bad_cells,18))]+=1
                if cartesian:stage['cartesian_rectangle_pass']+=1
        assert time.monotonic()-started<25,'bounded independent check exceeded25sec'
    assert stage['T_pattern_pairs']==720
    assert stage['U_candidates']==stage['V_candidates']==864
    assert stage['separately_filtered_joins']==3888
    assert stage['SUV_completion_failure']==3888
    assert stage['cartesian_rectangle_pass']==0
    assert markov_defects=={'1':2592,'1/3':1296}
    result=dict(verified=True,method='Independent complete Latin patterns; direct developed UT decoder cells and all eighteen ST probability cells.',
        stages=dict(stage),ST_distinct_pair_count_types={str(k):v for k,v in cell_distinct_types.items()},
        conditional_U_V_mutual_information_bits=dict(markov_defects),
        elapsed_seconds=time.monotonic()-started,
        scope='One specified C6 additive development with increasing T palettes; not all W-first mechanisms or arbitrary nonlinear schemes.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
