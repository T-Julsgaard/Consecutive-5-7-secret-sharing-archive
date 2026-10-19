"""Exploratory Shannon test for shared fresh-secret resampling.

Every refreshed scheme has the original marginal. Fresh secrets are shared
between bases, independently of the entire original tuple. At the forced
endpoint all missing shares are functions of their private base and secret.
No numerical result is accepted as a mathematical certificate.
"""
from pathlib import Path
from itertools import combinations
from fractions import Fraction
from collections import defaultdict
import argparse
import json
import os
import sys
import time

os.environ['OMP_NUM_THREADS'] = '1'
os.environ['OPENBLAS_NUM_THREADS'] = '1'
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / '.deps'))

REPS = [1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127]
VALUES = [50,100,100,150,100,150,200,150,150,200,200,250,192,234,234,267,267]


def authorized(mask):
    return any(all(mask >> ((start+j) % 7) & 1 for j in range(5))
               for start in range(7))


def orbit(mask):
    return min(sum(1 << ((s+d*i) % 7) for i in range(7) if mask >> i & 1)
               for s in range(7) for d in (-1, 1))


def h(mask):
    shares = mask & 127
    return (VALUES[REPS.index(orbit(shares))] if shares else 0) + (
        33 if mask & 128 and not authorized(shares) else 0)


def build(pairs):
    maps = [list(range(8))]
    next_bit = 9  # bit 8 is the single shared fresh secret T
    for pair in pairs:
        mapping = list(range(7)) + [8]
        for i in pair:
            mapping[i] = next_bit
            next_bit += 1
        maps.append(mapping)
    n = next_bit

    def remap(mask, mapping):
        return sum(1 << mapping[i] for i in range(8) if mask >> i & 1)

    # Exact zero conditional entropies imply Horn functional dependencies.
    rules = set()
    for mapping in maps:
        for a in range(256):
            determined = sum(1 << i for i in range(8) if h(a | (1 << i)) == h(a))
            if determined & ~a:
                rules.add((remap(a, mapping), remap(determined, mapping)))
    closures = []
    for a in range(1 << n):
        c = a
        while True:
            old = c
            for premise, conclusion in rules:
                if c & premise == premise:
                    c |= conclusion
            if c == old:
                break
        closures.append(c)

    fixed = {}
    def set_fixed(a, value):
        c = closures[a]
        if c in fixed and fixed[c] != value:
            raise ValueError(('inconsistent deterministic marginal', a, fixed[c], value))
        fixed[c] = value
    for mapping in maps:
        for a in range(256):
            set_fixed(remap(a, mapping), h(a))
    for a in range(256):
        set_fixed(a | 256, h(a) + 33)

    free = sorted(set(closures) - set(fixed))
    index = {a:i for i,a in enumerate(free)}
    rows = {}
    def add(terms):
        row = defaultdict(int)
        const = 0
        for coeff, a in terms:
            c = closures[a]
            if c in fixed:
                const += coeff * fixed[c]
            else:
                row[index[c]] += coeff
        key = tuple(sorted((i,-v) for i,v in row.items() if v))
        if key or const < 0:
            rows[(key,const)] = None

    full = (1 << n) - 1
    for i in range(n):
        add([(1,full),(-1,full ^ (1 << i))])
    for i,j in combinations(range(n),2):
        ij = (1 << i) | (1 << j)
        for a in range(1 << n):
            if not a & ij:
                add([(1,a | (1 << i)),(1,a | (1 << j)),(-1,a),(-1,a | ij)])
    return n, maps, closures, fixed, free, list(rows)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--pairs', default='0,2;0,3')
    parser.add_argument('--seconds', type=float, default=30)
    parser.add_argument('--method', choices=['highs-ds','highs-ipm'], default='highs-ds')
    parser.add_argument('--feasibility-only', action='store_true')
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    pairs = [tuple(map(int,p.split(','))) for p in args.pairs.split(';')]
    assert len(pairs) <= 2 and all(len(p)==2 and len(set(p))==2 and
        all(0 <= i < 7 for i in p) and (p[0]-p[1]) % 7 not in (1,6) for p in pairs)
    start = time.monotonic()
    n, maps, closures, fixed, free, rows = build(pairs)
    print('Variables',n,'free entropies',len(free),'Shannon rows',len(rows),flush=True)
    import numpy as np
    from scipy.optimize import linprog
    from scipy.sparse import coo_matrix
    rr,cc,vv = [],[],[]
    for i,(row,b) in enumerate(rows):
        for j,v in row:
            rr.append(i);cc.append(j);vv.append(v)
    matrix = coo_matrix((vv,(rr,cc)),shape=(len(rows),len(free))).tocsr()
    objective = np.zeros(len(free)) if args.feasibility_only else np.ones(len(free))
    sol = linprog(objective, A_ub=matrix,
        b_ub=np.array([b for row,b in rows],dtype=float), bounds=(0,None),
        method=args.method, options={'time_limit':args.seconds,'threads':1,
            'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
    out = dict(pairs=pairs, atomic_variables=n, free_entropies=free,
        shannon_rows=len(rows), status=int(sol.status), message=sol.message,
        scale=33, method=args.method, feasibility_only=args.feasibility_only,
        exact=False, scope='Fixed symmetric 50/33 face; finite shared-secret refresh Shannon relaxation')
    if sol.success:
        out['float_free_scaled'] = sol.x.tolist()
        for denominator in (1000,1000000,1000000000):
            x = [Fraction(float(v)).limit_denominator(denominator) for v in sol.x]
            if all(sum(v*x[j] for j,v in row) <= b for row,b in rows):
                out['exact'] = True
                break
        free_index = {c:i for i,c in enumerate(free)}
        out['profile_scaled'] = [str(fixed[c]) if c in fixed else str(x[free_index[c]]) for c in closures]
    out['seconds'] = time.monotonic()-start
    Path(args.output).write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print('Status',out['status'],'exact rational primal',out['exact'],'seconds',out['seconds'],flush=True)


if __name__ == '__main__':
    main()
