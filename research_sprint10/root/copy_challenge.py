"""Bounded copy-lemma challenge to the conditioned endpoint profile.

Discovery uses scipy; exact checking uses only Fraction and the standard library.
This tests one specified auxiliary design, not the entire entropy cone.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse
import json
import sys
from itertools import permutations

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).with_suffix('.json')


def constraints():
    # Original labels U,V,T,W,S; new U',V' copy (U,V) over (S,T).
    n = 7
    old = json.loads((ROOT/'research_sprint10/candidates/local_profile.json').read_text())['profile']
    original = {int(k): F(v)*33 for k,v in old.items()}
    eq = []
    for m,v in original.items():
        if m:
            eq.append(({m: F(1)},v))
    old_scope = 1|2|4|16
    for m in range(1,32):
        if m & ~old_scope:
            continue
        new = (m & (4|16)) | (32 if m&1 else 0) | (64 if m&2 else 0)
        row = {new:F(1)}
        row[m] = row.get(m,F(0))-1
        row = {k:v for k,v in row.items() if v}
        if row:
            eq.append((row,F(0)))
    # I((U',V'); (U,V,W) | (S,T))=0.
    eq.append(({116:F(1),31:F(1),20:F(-1),127:F(-1)},F(0)))
    ge = []
    full = (1<<n)-1
    for i in range(n):
        ge.append({full:F(1),full^(1<<i):F(-1)})
    for i in range(n):
        for j in range(i):
            for c in range(1<<n):
                if c & ((1<<i)|(1<<j)):
                    continue
                row = {}
                for m,v in [(c|(1<<i),1),(c|(1<<j),1),(c,-1),(c|(1<<i)|(1<<j),-1)]:
                    if m:
                        row[m] = row.get(m,F(0))+v
                ge.append({m:v for m,v in row.items() if v})
    return n,eq,ge


def evaluate(row,h):
    return sum((v*h[m] for m,v in row.items()),F(0))


def zy_rows():
    """All distinct atomic ZY substitutions, all remaining-label conditioners."""
    def mi(a,b,c):
        out={}
        for m,v in [(a|c,1),(b|c,1),(c,-1),(a|b|c,-1)]:
            if m:
                out[m]=out.get(m,F(0))+v
        return out
    for a,b,c,d in permutations([1<<i for i in range(7)],4):
        if a>b:
            continue
        for z in range(128):
            if z&(a|b|c|d):
                continue
            row={}
            for p,q,r,k in [(a,b,z|c,2),(a,b,z|d,1),(c,d,z,1),
                            (a,b,z,-1),(a,c,z|b,1),(b,c,z|a,1)]:
                for m,v in mi(p,q,r).items():
                    row[m]=row.get(m,F(0))+k*v
            yield {m:v for m,v in row.items() if v}


def exact_check(h):
    n,eq,ge = constraints()
    assert set(h) == set(range(1<<n)) and h[0] == 0
    assert all(evaluate(row,h)==v for row,v in eq), 'copy or original equality'
    values = [evaluate(row,h) for row in ge]
    assert min(values)>=0, 'negative Shannon row'
    zy=[evaluate(row,h) for row in zy_rows()]
    assert min(zy)>=0, 'negative atomic conditioned Zhang-Yeung row'
    return dict(variables=n,equalities=len(eq),shannon_rows=len(ge),minimum_slack=str(min(values)),
                conditioned_atomic_ZY_rows=len(zy),minimum_ZY_slack=str(min(zy)))


def discover():
    sys.path.insert(0,str(ROOT/'.deps'))
    import numpy as np
    from scipy.optimize import linprog
    n,eq,ge = constraints()
    ge += list(zy_rows())
    def vector(row):
        return [float(row.get(m,0)) for m in range(1,1<<n)]
    result = linprog(np.zeros((1<<n)-1),A_ub=[vector({m:-v for m,v in row.items()}) for row in ge],
        b_ub=np.zeros(len(ge)),A_eq=[vector(row) for row,v in eq],
        b_eq=[float(v) for row,v in eq],bounds=[(None,None)]*((1<<n)-1),
        method='highs',options={'time_limit':20})
    assert result.success, result.message
    h = {0:F(0),**{m:F(float(result.x[m-1])).limit_denominator(1000000) for m in range(1,1<<n)}}
    checked = exact_check(h)
    record = dict(design="(U',V') is a joint copy of (U,V) over (S,T), retaining W",
        scale='entropies in units 1/33',check=checked,
        profile={str(m):str(v) for m,v in h.items()},
        scope='Exact Shannon plus conditioned atomic Zhang-Yeung feasibility of this specified copy design; neither an entropy distribution nor a secret-sharing construction.')
    OUT.write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps(checked))


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--discover',action='store_true')
    args=p.parse_args()
    if args.discover:
        discover()
    else:
        h={int(m):F(v) for m,v in json.loads(OUT.read_text())['profile'].items()}
        print(json.dumps(exact_check(h)))


if __name__=='__main__':
    main()
