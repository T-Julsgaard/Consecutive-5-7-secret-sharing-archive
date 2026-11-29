"""Seeded, bounded two-copy Shannon-extension search on the original3/2 face.

This is numerical exploration. No failure or feasibility is a global statement.
The second copy may copy/condition on the first auxiliary variable. Any
infeasibility must be independently verified and converted to a full entropy
LP certificate before a uniform lower bound is claimed.
"""
import argparse
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import json
import random
import sys
import time
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / '.deps'))
sys.path.insert(0, str(ROOT / 'entropy'))
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from shannon import canonical, authorized


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--seconds', type=float, default=180)
    p.add_argument('--seed', type=int, default=20261019)
    p.add_argument('--cases', type=int, default=1000)
    p.add_argument('--joint-pair', action='store_true', help='Jointly copy two separate original singleton variables')
    p.add_argument('--output', type=Path, default=Path(__file__).with_name('two_copy_results.json'))
    args = p.parse_args()
    base = json.loads((ROOT / 'entropy/shannon_certificate.json').read_text())
    vals = dict(zip(base['representatives'], map(Fraction, base['primal'])))
    vals[0] = Fraction(0)
    def affine(mask):
        if mask >= 256:
            return {mask - 255: 1}, Fraction(0)
        rep = canonical(mask & 127)
        const = int(bool(mask & 128) and not authorized(mask & 127))
        return ({0: 1}, Fraction(const)) if rep == 43 else ({}, vals[rep] + const)
    def expr(terms):
        row = {}; offset = Fraction(0)
        for mult, mask in terms:
            coeff, const = affine(mask); offset += mult * const
            for j, value in coeff.items():
                row[j] = row.get(j, 0) + mult * value
        return {j: v for j, v in row.items() if v}, offset
    constraints = set()
    def add(terms):
        row, const = expr(terms)
        if row or const < 0:
            constraints.add((tuple(sorted((j, -v) for j, v in row.items())), const))
    for i in range(10):
        add([(1, 1023), (-1, 1023 ^ (1 << i))])
    for i, j in combinations(range(10), 2):
        rest = 1023 ^ (1 << i) ^ (1 << j); b = rest
        while True:
            add([(1, b | (1 << i)), (1, b | (1 << j)), (-1, b),
                 (-1, b | (1 << i) | (1 << j))])
            if b == 0: break
            b = (b - 1) & rest
    rr, cc, vv, bounds = [], [], [], []
    for i, (row, bound) in enumerate(sorted(constraints)):
        for j, v in row: rr.append(i); cc.append(j); vv.append(v)
        bounds.append(float(bound))
    matrix = csr_matrix((vv, (rr, cc)), shape=(len(bounds), 769))
    rng = random.Random(args.seed)
    results = dict(description=__doc__, seed=args.seed, row_count=len(bounds), cases=[])
    pair_cases = set()
    if args.joint_pair:
        def move(mask, s, r):
            return sum(1 << ((s + r * i) % 7) for i in range(7) if mask >> i & 1) | (mask & 128)
        for i, j in combinations(range(8), 2):
            rest = 255 ^ (1 << i) ^ (1 << j); k = rest
            while k:
                orbit = []
                for s in range(7):
                    for r in (-1, 1):
                        c, d = sorted((move(1 << i, s, r), move(1 << j, s, r)))
                        orbit.append((c, d, move(k, s, r)))
                pair_cases.add(min(orbit))
                k = (k - 1) & rest
        pair_cases = sorted(pair_cases)
        results['mode'] = 'joint copy of two separate singleton variables over a disjoint nonempty conditioner'
        results['candidate_orbits'] = len(pair_cases)
    def random_groups(universe, include_aux=False):
        while True:
            c = k = 0
            for i in range(universe):
                which = rng.randrange(3)
                if which == 0: c |= 1 << i
                elif which == 1: k |= 1 << i
            if c and k and (not include_aux or (c | k) & 256):
                return c, k
    started = time.monotonic()
    for number in range(args.cases):
        if time.monotonic() - started > args.seconds: break
        equalities = []
        if args.joint_pair:
            if number >= len(pair_cases): break
            c1, c2, k1 = pair_cases[number]; k2 = k1
            for copies, originals in [(256, c1), (512, c2), (768, c1 | c2)]:
                b = k1
                while True:
                    equalities.append(expr([(1, copies | b), (-1, originals | b)]))
                    if b == 0: break
                    b = (b - 1) & k1
            equalities.append(expr([(1, 1023), (1, k1), (-1, 255), (-1, c1 | c2 | k1)]))
        else:
            c1, k1 = random_groups(8)
            c2, k2 = random_groups(9, include_aux=True)
            for aux, prev, c, k in [(256, 255, c1, k1), (512, 511, c2, k2)]:
                b = k
                while True:
                    equalities.append(expr([(1, aux | b), (-1, c | b)]))
                    if b == 0: break
                    b = (b - 1) & k
                equalities.append(expr([(1, aux | prev), (1, k), (-1, prev), (-1, c | k)]))
        eq = np.zeros((len(equalities), 769)); beq = []
        for i, (row, offset) in enumerate(equalities):
            for j, v in row.items(): eq[i, j] = v
            beq.append(-float(offset))
        result = linprog(np.zeros(769), A_ub=matrix, b_ub=bounds, A_eq=eq, b_eq=beq,
                         bounds=[(5.75, 6)] + [(0, None)] * 768, method='highs',
                         options={'time_limit': 10, 'primal_feasibility_tolerance': 1e-9,
                                  'dual_feasibility_tolerance': 1e-9})
        results['cases'].append(dict(C1=c1, K1=k1, C2=c2, K2=k2, status=int(result.status),
                                      h43=float(result.x[0]) if result.success else None,
                                      message=result.message))
        if number % 25 == 0 or result.status != 0:
            results['seconds'] = time.monotonic() - started
            args.output.write_text(json.dumps(results, indent=2) + '\n')
            print(f'{number+1}two-copy cases, status{result.status}, {results["seconds"]:.1f}s', flush=True)
        if result.status == 2:
            print('Candidate obstruction; exact independent audit required', flush=True)
            break
    results['seconds'] = time.monotonic() - started
    args.output.write_text(json.dumps(results, indent=2) + '\n')
    print(f'Finished {len(results["cases"])}cases in {results["seconds"]:.1f}s', flush=True)


if __name__ == '__main__': main()
