"""Bounded one-copy extension feasibility tests on the exact Shannon 3/2 face.

Z is a conditional copy of the grouped variable X_C over X_K, C and K disjoint.
All nine-variable elemental Shannon inequalities are imposed. This is a
numerical search: feasibility is not a proof; infeasibility needs exact dual
extraction in an unrestricted entropy LP before improving the infimum bound.
"""
import argparse
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path
import sys
import time
from math import lcm

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / '.deps'))
sys.path.insert(0, str(ROOT / 'entropy'))
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, vstack
from shannon import canonical, authorized, transform


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--seconds', type=float, default=180)
    parser.add_argument('--max-cases', type=int, default=1000)
    parser.add_argument('--certify', action='store_true', help='Save and check rational extension witnesses')
    parser.add_argument('--fix-t', type=Fraction, help='Fix orbit43 entropy, e.g. 23/4 or 6')
    parser.add_argument('--output', type=Path, default=Path(__file__).with_name('results.json'))
    args = parser.parse_args()
    cert = json.loads((ROOT / 'entropy' / 'shannon_certificate.json').read_text())
    values = dict(zip(cert['representatives'], map(Fraction, cert['primal'])))
    values[0] = Fraction(0)
    # Variable 0 is h(orbit43); variable 1+B is H(Z,X_B), B a subset of8base variables.
    def affine(mask):
        if mask & 256:
            return {1 + (mask & 255): 1}, Fraction(0)
        participants = mask & 127
        rep = canonical(participants)
        constant = int(bool(mask & 128) and not authorized(participants))
        return ({0: 1}, Fraction(constant)) if rep == 43 else ({}, values[rep] + constant)
    def expression(terms):
        row = {}; constant = Fraction(0)
        for scale, mask in terms:
            coeff, offset = affine(mask)
            constant += scale * offset
            for j, value in coeff.items():
                row[j] = row.get(j, 0) + scale * value
        return {j: x for j, x in row.items() if x}, constant
    constraints = {}
    def add(terms):
        row, constant = expression(terms) # >=0
        key = (tuple(sorted((j, -x) for j, x in row.items())), constant)
        if row or constant < 0:
            constraints[key] = None
    for i in range(9):
        add([(1, 511), (-1, 511 ^ (1 << i))])
    for i, j in combinations(range(9), 2):
        rest = 511 ^ (1 << i) ^ (1 << j)
        k = rest
        while True:
            add([(1, k | (1 << i)), (1, k | (1 << j)),
                 (-1, k), (-1, k | (1 << i) | (1 << j))])
            if k == 0:
                break
            k = (k - 1) & rest
    rr, cc, vv, bounds = [], [], [], []
    for i, (row, bound) in enumerate(constraints):
        for j, value in row:
            rr.append(i); cc.append(j); vv.append(value)
        bounds.append(float(bound))
    aub = csr_matrix((vv, (rr, cc)), shape=(len(bounds), 257))
    # Enumerate all ordered disjoint grouped variable pairs modulo D7.
    cases = set()
    def move(mask, s, r):
        return transform(mask & 127, s, r) | (mask & 128)
    for c in range(1, 256):
        remaining = 255 ^ c
        k = remaining
        while True:
            if k:
                cases.add(min((move(c, s, r), move(k, s, r))
                              for s in range(7) for r in (-1, 1)))
            if k == 0:
                break
            k = (k - 1) & remaining
    cases = sorted(cases, key=lambda ck: (ck[0].bit_count() + ck[1].bit_count(),
                                         ck[0].bit_count(), ck))
    result = dict(description=__doc__, original='cyclic(5,7)',
                  objective='feasibility at symmetric3/2 Shannon face',
                  free_original_orbit43_interval=['23/4', '6'],
                  candidate_orbits=len(cases), shannon_rows=len(bounds),
                  cases=[], numerical_only=True)
    result['fixed_t'] = str(args.fix_t) if args.fix_t is not None else None
    if args.output.exists():
        prior = json.loads(args.output.read_text())
        result['cases'] = [x for x in prior['cases'] if not args.certify or 'witness' in x]
    tested = {(x['C'], x['K']) for x in result['cases']}
    start = time.monotonic()
    for c, k in cases:
        if (c, k) in tested:
            continue
        if time.monotonic() - start >= args.seconds or len(tested) >= args.max_cases:
            break
        equalities = []
        b = k
        while True:
            equalities.append(expression([(1, 256 | b), (-1, c | b)]))
            if b == 0:
                break
            b = (b - 1) & k
        # H(Z,all)+H(K)-H(all)-H(C,K)=0 encodes I(Z;all|K)=0.
        equalities.append(expression([(1, 511), (1, k), (-1, 255), (-1, c | k)]))
        eq = np.zeros((len(equalities), 257)); beq = []
        for i, (row, constant) in enumerate(equalities):
            for j, value in row.items():
                eq[i, j] = value
            beq.append(-float(constant))
        t_bounds = (float(args.fix_t), float(args.fix_t)) if args.fix_t is not None else (5.75, 6)
        solution = linprog(np.ones(257), A_ub=aub, b_ub=bounds, A_eq=eq, b_eq=beq,
                           bounds=[t_bounds] + [(0, None)] * 256,
                           method='highs', options={'time_limit': 10,
                                                   'primal_feasibility_tolerance': 1e-9,
                                                   'dual_feasibility_tolerance': 1e-9})
        case = dict(C=c, K=k, status=int(solution.status), message=solution.message,
                    h43=float(solution.x[0]) if solution.success else None)
        if args.certify and solution.success:
            witness = [Fraction(float(x)).limit_denominator(4096) for x in solution.x]
            assert all(sum(Fraction(a) * witness[j] for j, a in row) <= bound
                       for row, bound in constraints), f'Rationalized Shannon violation C={c},K={k}'
            assert all(sum(Fraction(a) * witness[j] for j, a in row.items()) + const == 0
                       for row, const in equalities), 'Rationalized copy identity violation'
            denominator = lcm(*(x.denominator for x in witness))
            case['witness'] = dict(denominator=denominator,
                                   numerators=[int(x * denominator) for x in witness])
        result['cases'].append(case)
        tested.add((c, k))
        if len(tested) % 25 == 0 or not solution.success:
            print(f'{len(tested)}/{len(cases)} cases; C={c},K={k},status={solution.status}', flush=True)
            result['seconds_this_run'] = time.monotonic() - start
            args.output.write_text(json.dumps(result, indent=2) + '\n')
        if solution.status == 2:
            print('INFEASIBLE candidate: needs exact and full-LP verification', flush=True)
            break
    result['seconds_this_run'] = time.monotonic() - start
    result['numerical_only'] = not args.certify
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(f'Finished {len(result["cases"])} cases in {result["seconds_this_run"]:.2f}s', flush=True)


if __name__ == '__main__':
    main()
