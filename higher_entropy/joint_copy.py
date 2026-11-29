"""Bounded joint grouped-copy entropy-extension searches.

Original variables 0..6 are participants; bit7 is the secret. New variables
8.. are separately labeled components of ONE joint conditional copy.
All subsets of the conditioner and copied components have matching entropies,
and the entire copy is independent of the entire original tuple given K.
This is stronger than replacing the copied tuple by one aggregate variable.
"""
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import argparse
import json
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / '.deps'))
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix


def move(mask, shift, sign):
    return (mask & 128) | sum(1 << ((shift + sign*i) % 7)
                              for i in range(7) if mask >> i & 1)


MOVES = [[move(m, s, r) for m in range(256)]
         for s in range(7) for r in (-1, 1)]


def orbit(mask):
    return min(t[mask] for t in MOVES)


def authorized(mask):
    return any(all(mask & (1 << ((start+j) % 7)) for j in range(5))
               for start in range(7))


BASE_REPS = sorted({orbit(m) for m in range(1, 128)})


class Model:
    def __init__(self, copies):
        self.copies = copies
        self.n = 8 + copies
        self.full = (1 << self.n)-1
        self.variables = 17 + (1 << self.n)-256
        self.affines = []
        for mask in range(1 << self.n):
            if mask >= 256:
                self.affines.append(({17+mask-256: 1}, 0))
            else:
                participants = mask & 127
                row = {BASE_REPS.index(orbit(participants)): 1} if participants else {}
                constant = int(bool(mask & 128) and not authorized(participants))
                self.affines.append((row, constant))
        constraints = {}
        def add(terms, label):
            row, offset = self.expression(terms)
            key = (tuple(sorted((j, -a) for j, a in row.items())), offset)
            if row or offset < 0:
                constraints.setdefault(key, label)
        for i in range(self.n):
            add([(1, self.full), (-1, self.full ^ (1 << i))], f'H({i}|rest)')
        for i, j in combinations(range(self.n), 2):
            rest = self.full ^ (1 << i) ^ (1 << j)
            k = rest
            while True:
                add([(1, k | 1 << i), (1, k | 1 << j),
                     (-1, k), (-1, k | 1 << i | 1 << j)], f'I({i};{j}|{k})')
                if not k:
                    break
                k = (k-1) & rest
        self.rows = sorted(constraints)
        self.labels = [constraints[row] for row in self.rows]
        rr, cc, vv = [], [], []
        for i, (row, _) in enumerate(self.rows):
            for j, a in row:
                rr.append(i); cc.append(j); vv.append(a)
        self.A = csr_matrix((vv, (rr, cc)), shape=(len(self.rows), self.variables))
        self.b = np.array([bound for _, bound in self.rows], dtype=float)

    def expression(self, terms):
        row, offset = {}, 0
        for mult, mask in terms:
            coefficients, constant = self.affines[mask]
            offset += mult * constant
            for j, a in coefficients.items():
                row[j] = row.get(j, 0) + mult*a
        return {j: a for j, a in row.items() if a}, offset

    def step_equations(self, groups, conditioner, first_aux=8):
        q = len(groups)
        previous = (1 << first_aux)-1
        extended = (1 << (first_aux+q))-1
        assert extended <= self.full
        assert conditioner and 0 < conditioner <= previous
        union = conditioner
        for group in groups:
            assert group and group <= previous and not group & union
            union |= group
        equalities = []
        for subset in range(1, 1 << q):
            copied = sum(1 << (first_aux+i) for i in range(q) if subset >> i & 1)
            original = 0
            for i, group in enumerate(groups):
                if subset >> i & 1:
                    original |= group
            k = conditioner
            while True:
                equalities.append(self.expression([(1, copied | k), (-1, original | k)]))
                if not k:
                    break
                k = (k-1) & conditioner
        # H(copy,original)+H(K)-H(original)-H(copy-source,K)=0.
        equalities.append(self.expression([(1, extended), (1, conditioner),
                                          (-1, previous), (-1, union)]))
        # Duplicate identities add no information.
        return sorted(set((tuple(sorted(row.items())), -offset)
                          for row, offset in equalities))

    def copy_equations(self, groups, conditioner):
        assert len(groups) == self.copies
        return self.step_equations(groups, conditioner, 8)

    def solve(self, groups, conditioner, fixed_base, seconds, method='highs', steps=None):
        equations = self.copy_equations(groups, conditioner) if steps is None else sorted(set(
            equation for step in steps for equation in self.step_equations(
                step['groups'], step['conditioner'], step['first_aux'])))
        rr, cc, vv = [], [], []
        for i, (row, _) in enumerate(equations):
            for j, a in row:
                rr.append(i); cc.append(j); vv.append(a)
        E = csr_matrix((vv, (rr, cc)), shape=(len(equations), self.variables))
        rhs = [bound for _, bound in equations]
        bounds = [(0, None)]*self.variables
        if fixed_base is not None:
            bounds[:17] = [(float(x), float(x)) for x in fixed_base]
        objective = np.ones(self.variables) if fixed_base is not None else np.zeros(self.variables)
        if fixed_base is None:
            objective[0] = 1
        result = linprog(objective, A_ub=self.A, b_ub=self.b, A_eq=E, b_eq=rhs,
                         bounds=bounds, method=method, options={
                             'time_limit': seconds,
                             'primal_feasibility_tolerance': 1e-9,
                             'dual_feasibility_tolerance': 1e-9})
        record = dict(groups=groups, conditioner=conditioner, status=int(result.status),
                      message=result.message, original_fixed=fixed_base is not None)
        if steps is not None:
            record['copy_steps'] = steps
        if not result.success:
            return record
        # Prefer simple exact rationals; a huge denominator can overfit IPM
        # roundoff and destroy a tight identity even when quarters are correct.
        x = None
        for maximum_denominator in [4, 8, 16, 32, 64, 128, 256, 1024, 4096, 65536, 1000000]:
            trial = [F(float(v)).limit_denominator(maximum_denominator) for v in result.x]
            if not all(v >= 0 for v in trial):
                continue
            if fixed_base is not None and trial[:17] != fixed_base:
                continue
            if not all(sum(F(a)*trial[j] for j, a in row) == bound
                       for row, bound in equations):
                continue
            if not all(sum(F(a)*trial[j] for j, a in row) <= bound
                       for row, bound in self.rows):
                continue
            x = trial
            record['rationalization_max_denominator'] = maximum_denominator
            break
        if x is None:
            record['exact_primal_checked'] = False
            record['numerical_primal'] = list(map(float, result.x))
            record['verification_failure'] = 'No tried denominator reconstructs an exact feasible witness'
            return record
        record['bound'] = str(x[0])
        record['primal'] = list(map(str, x))
        record['exact_primal_checked'] = True
        if fixed_base is None:
            # A*x<=b, E*x=f. Dual for max(-objective*x) is y>=0,z free.
            y = [F(float(-v)).limit_denominator(1000000)
                 for v in result.ineqlin.marginals]
            z = [F(float(-v)).limit_denominator(1000000)
                 for v in result.eqlin.marginals]
            residual = [F(0)]*self.variables
            for (row, _), mult in zip(self.rows, y):
                for j, a in row:
                    residual[j] += a*mult
            for (row, _), mult in zip(equations, z):
                for j, a in row:
                    residual[j] += a*mult
            residual[0] += 1
            assert all(v >= 0 for v in y) and all(v >= 0 for v in residual)
            dual = sum(F(bound)*mult for (_, bound), mult in zip(self.rows, y))
            dual += sum(F(bound)*mult for (_, bound), mult in zip(equations, z))
            assert -dual == x[0]
            record['exact_dual_checked'] = True
            record['dual_inequalities'] = [[i, str(v)] for i, v in enumerate(y) if v]
            record['dual_equalities'] = [[i, str(v)] for i, v in enumerate(z) if v]
        return record


def candidates(mode, copies):
    cases = set()
    if mode == 'singletons':
        for singleton_indices in combinations(range(8), copies):
            originals = tuple(1 << i for i in singleton_indices)
            remaining = 255 ^ sum(originals)
            k = remaining
            while k:
                cases.add(min((tuple(sorted(t[g] for g in originals)), t[k])
                              for t in MOVES))
                k = (k-1) & remaining
    else:
        assert copies == 2
        for colors in product(range(4), repeat=8):
            masks = [0]*4
            for i, color in enumerate(colors):
                masks[color] |= 1 << i
            _, a, b, k = masks
            if not a or not b or not k or (a | b).bit_count() < 3:
                continue
            cases.add(min((tuple(sorted((t[a], t[b]))), t[k]) for t in MOVES))
    return sorted(cases, key=lambda p: (-p[1].bit_count(),
                                       -sum(g.bit_count() for g in p[0]), p))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--copies', type=int, default=3)
    p.add_argument('--mode', choices=['singletons', 'grouped-pair'], default='singletons')
    p.add_argument('--seconds', type=float, default=150)
    p.add_argument('--per-case-seconds', type=float, default=12)
    p.add_argument('--max-cases', type=int, default=1000)
    p.add_argument('--unrestricted', action='store_true')
    p.add_argument('--method', choices=['highs', 'highs-ds', 'highs-ipm'], default='highs')
    p.add_argument('--groups', help='One explicit comma-separated tuple of disjoint original masks')
    p.add_argument('--conditioner', type=int, help='Original conditioning mask for --groups')
    p.add_argument('--output', type=Path)
    args = p.parse_args()
    target = args.output or Path(__file__).with_name(f'{args.mode}_{args.copies}_results.json')
    base = json.loads((ROOT/'entropy/shannon_certificate.json').read_text())
    assert base['representatives'] == BASE_REPS
    fixed = None if args.unrestricted else list(map(F, base['primal']))
    model = Model(args.copies)
    if args.groups:
        assert args.conditioner is not None
        cases = [(tuple(map(int, args.groups.split(','))), args.conditioner)]
    else:
        cases = candidates(args.mode, args.copies)
    data = dict(description=__doc__, copies=args.copies, mode=args.mode,
                explicit_case=bool(args.groups),
                fixed_base=list(map(str, fixed)) if fixed is not None else None,
                variables=model.variables, shannon_rows=len(model.rows),
                candidate_orbits=len(cases), cases=[])
    if target.exists():
        prior = json.loads(target.read_text())
        assert prior['copies'] == data['copies'] and prior['mode'] == data['mode']
        assert prior['fixed_base'] == data['fixed_base'], 'Cannot mix fixed and unrestricted searches'
        data['cases'] = prior['cases']
    completed = {(tuple(case['groups']), case['conditioner']) for case in data['cases']}
    start = time.monotonic()
    for groups, k in cases:
        if (groups, k) in completed:
            continue
        if time.monotonic()-start > args.seconds or len(completed) >= args.max_cases:
            break
        case_start = time.monotonic()
        record = model.solve(list(groups), k, fixed, args.per_case_seconds, args.method)
        record['seconds'] = time.monotonic()-case_start
        data['cases'].append(record)
        completed.add((groups, k))
        data['seconds_this_run'] = time.monotonic()-start
        target.write_text(json.dumps(data, separators=(',', ':'))+'\n')
        print(f'{len(completed)}/{len(cases)}: groups={groups},K={k},'
              f'status={record["status"]},seconds={record["seconds"]:.2f}', flush=True)
        if record['status'] == 2:
            print('Endpoint-face obstruction: lift to unrestricted LP and independently audit!', flush=True)
            break
    print(f'Checkpoint {len(completed)}/{len(cases)} cases saved to {target}', flush=True)


if __name__ == '__main__':
    main()
