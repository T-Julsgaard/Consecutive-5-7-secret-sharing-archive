"""Independent integer checker for separate-component joint-copy witnesses.

Uses no search, LP-builder, NumPy, or SciPy imports. Checks full monotonicity,
all elemental submodular inequalities, perfectness and joint-copy identities.
"""
from fractions import Fraction as F
from itertools import combinations
from math import lcm
from pathlib import Path
import argparse
import json


def transform(mask, shift, sign):
    result = mask & 128
    for i in range(7):
        if mask & (1 << i):
            result |= 1 << ((shift+sign*i) % 7)
    return result


def canonical(mask):
    return min(transform(mask, s, r) for s in range(7) for r in (-1, 1))


def authorized(mask):
    missing = [i for i in range(7) if not mask & (1 << i)]
    return len(missing) <= 1 or (len(missing) == 2 and (missing[1]-missing[0]) in (1, 6))


def singleton_candidates(copies):
    expected = set()
    for selected in combinations(range(8), copies):
        original = [1 << i for i in selected]
        rest = 255 ^ sum(original)
        k = rest
        while k:
            expected.add(min((tuple(sorted(transform(g, s, r) for g in original)),
                              transform(k, s, r)) for s in range(7) for r in (-1, 1)))
            k = (k-1) & rest
    return expected


def check(path):
    data = json.loads(Path(path).read_text())
    reps = sorted({canonical(m) for m in range(1, 128)})
    q = data['copies']
    n = 8+q
    full = (1 << n)-1
    expected_length = 17+(1 << n)-256
    verified = set()
    attempted = set()
    statuses = {}
    for case in data['cases']:
        groups, k = case['groups'], case['conditioner']
        steps = case.get('copy_steps', [dict(groups=groups, conditioner=k, first_aux=8)])
        key = json.dumps(steps, sort_keys=True) if 'copy_steps' in case else (tuple(groups), k)
        assert key not in attempted
        attempted.add(key)
        statuses[case['status']] = statuses.get(case['status'], 0)+1
        next_aux = 8
        for step in steps:
            assert step['first_aux'] == next_aux
            previous = (1 << next_aux)-1
            used = step['conditioner']
            assert 0 < used <= previous
            for group in step['groups']:
                assert 0 < group <= previous and not used & group
                used |= group
            next_aux += len(step['groups'])
        assert next_aux == n
        if case['status'] != 0 or not case.get('exact_primal_checked'):
            continue
        x = list(map(F, case['primal']))
        assert len(x) == expected_length and all(v >= 0 for v in x)
        if data['fixed_base'] is not None:
            assert x[:17] == list(map(F, data['fixed_base']))
        scale = lcm(*(v.denominator for v in x))
        xi = [int(v*scale) for v in x]
        h = []
        for mask in range(256):
            p = mask & 127
            value = xi[reps.index(canonical(p))] if p else 0
            h.append(value+scale*int(bool(mask & 128) and not authorized(p)))
        h.extend(xi[17:])
        assert len(h) == 1 << n and h[0] == 0 and h[128] == scale
        for mask in range(1 << n):
            for i in range(n):
                assert h[mask | 1 << i] >= h[mask], ('monotonicity', key, mask, i)
        for i, j in combinations(range(n), 2):
            rest = full ^ (1 << i) ^ (1 << j)
            b = rest
            while True:
                assert h[b | 1 << i]+h[b | 1 << j] >= h[b]+h[b | 1 << i | 1 << j], ('submodularity', key, b, i, j)
                if not b:
                    break
                b = (b-1) & rest
        for step in steps:
            groups, k, first = step['groups'], step['conditioner'], step['first_aux']
            used = k
            for group in groups:
                used |= group
            for subset in range(1, 1 << len(groups)):
                copied, original = 0, 0
                for i in range(len(groups)):
                    if subset >> i & 1:
                        copied |= 1 << (first+i)
                        original |= groups[i]
                b = k
                while True:
                    assert h[copied | b] == h[original | b], ('marginal', key, subset, b)
                    if not b:
                        break
                    b = (b-1) & k
            extended = (1 << (first+len(groups)))-1
            previous = (1 << first)-1
            assert h[extended]+h[k] == h[previous]+h[used], ('independence', key)
        verified.add(key)
    if data['mode'] == 'singletons' and not data.get('explicit_case'):
        expected = singleton_candidates(q)
        assert attempted <= expected
        assert len(expected) == data['candidate_orbits']
        complete = verified == expected
    else:
        complete = False
    print(json.dumps(dict(path=str(path), variables=n, attempted=len(attempted),
                          exact_feasible_witnesses=len(verified), statuses=statuses,
                          complete_singleton_orbit_coverage=complete)))


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('path', type=Path)
    check(p.parse_args().path)
