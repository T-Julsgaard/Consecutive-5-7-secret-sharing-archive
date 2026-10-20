"""Independent Latin-square route to normalized ternary four-symbol trades.

Build complete four-by-four Latin squares with identity first row, then
truncate to three secret rows. No classification module is imported.
"""
from itertools import permutations,product
from collections import Counter
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[2]


def main():
    n=4
    identity=tuple(range(n));perms=list(permutations(range(n)))
    latin=[]
    def grow(rows):
        if len(rows)==n:
            latin.append(tuple(rows));return
        for row in perms:
            if all(row[t] not in {old[t] for old in rows} for t in range(n)):
                grow(rows+[row])
    grow([identity])
    assert len(latin)==24
    partial=sorted({square[:3] for square in latin})
    assert len(partial)==24
    fibers=[];extends=0;commutes=0
    for u,v in product(partial,repeat=2):
        pairs={(u[s][t],v[s][t]) for s in range(3) for t in range(4)}
        if len(pairs)!=12:continue
        fibers.append((u,v))
        missing_u=tuple(next(a for a in range(4) if all(u[s][t]!=a for s in range(3))) for t in range(4))
        missing_v=tuple(next(a for a in range(4) if all(v[s][t]!=a for s in range(3))) for t in range(4))
        extends+=all(pair not in pairs for pair in zip(missing_u,missing_v))
        commutes+=all(rows[1][rows[2][t]]==rows[2][rows[1][t]]
                      for rows in (u,v) for t in range(4))
    assert len(fibers)==48 and extends==12 and commutes==48
    # Full coordinate relabeling: choose a first secret, permute T, then
    # uniquely relabel U,V so that that secret's rows become the identity.
    orbits=Counter()
    for u,v in fibers:
        representatives=[]
        for secret_order in permutations(range(3)):
            for time_order in perms:
                normalized=[]
                for rows in (u,v):
                    rename={rows[secret_order[0]][time_order[t]]:t for t in range(4)}
                    normalized.extend(rename[rows[s][time_order[t]]]
                                      for s in secret_order[1:] for t in range(4))
                representatives.append(tuple(normalized))
        orbits[min(representatives)]+=1
    assert sorted(orbits.values())==[12,36]
    saved=json.loads((ROOT/'research_sprint14/labels/classify_three_four_trades.json').read_text())
    assert saved['normalized_fibers']==len(fibers)
    assert saved['fibers_extending_to_four_secret_OA']==extends
    assert saved['fibers_with_commuting_normalized_U_and_V_permutations']==commutes
    assert sorted(saved['coordinate_relabeling_orbits'].values())==sorted(orbits.values())
    result=dict(verified=True,normalized_complete_Latin_squares=24,
        normalized_three_secret_fibers=len(fibers),four_secret_extensions=extends,
        commuting_normalized_rows=commutes,coordinate_relabeling_orbit_sizes=sorted(orbits.values()),
        method='Complete Latin-square generation, truncation, paired orthogonality, and explicit coordinate relabelings.',
        scope='Conditional three-secret four-symbol trade classification only; no simultaneous decoder rectangles or cyclic scheme asserted.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
