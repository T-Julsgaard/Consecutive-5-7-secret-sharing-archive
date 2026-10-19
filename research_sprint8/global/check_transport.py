"""Exact controls for global secret transport. No cyclic endpoint claim.

Only the Python standard library is used. The universal arguments are in
notes/sprint8_global_completion.md; enumeration audits genuine small schemes.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import json


def components(vertices, neighbors):
    unseen = set(vertices)
    answer = []
    while unseen:
        seen = {next(iter(unseen))}
        todo = list(seen)
        while todo:
            for y in neighbors(todo.pop()):
                if y not in seen:
                    seen.add(y)
                    todo.append(y)
        answer.append(frozenset(seen))
        unseen -= seen
    return set(answer)


def audit(name, secret_values, noise_values, coefficients, modulus):
    rows = [(s, tuple((r + c * s) % modulus for c in coefficients))
            for s, r in product(secret_values, noise_values)]
    assert len(set(x for _, x in rows)) == len(rows)
    by_secret = {s: {x for ss, x in rows if ss == s} for s in secret_values}
    secret = {x: s for s, x in rows}
    bases = [(i,) for i in range(len(coefficients))]
    projection = lambda x, u: tuple(x[i] for i in u)
    table = {}
    fibers = []
    for u in bases:
        reference = None
        part = defaultdict(set)
        for s in secret_values:
            projected = {projection(x, u): x for x in by_secret[s]}
            assert len(projected) == len(noise_values)
            assert reference is None or set(projected) == reference
            reference = set(projected)
            for p, x in projected.items():
                table[u, s, p] = x
                part[p].add(x)
        assert all(len(v) == len(secret_values) for v in part.values())
        fibers.append(part)
    # Every pair recovers S and the full row (the actual access rule here).
    for i, j in combinations(range(len(coefficients)), 2):
        assert len({(x[i], x[j]) for _, x in rows}) == len(rows)

    def refresh(u, t, x):
        return table[u, t, projection(x, u)]

    refsecret = secret_values[0]
    refbase = bases[0]
    qset = by_secret[refsecret]
    phi = {(s, q): refresh(refbase, s, q)
           for s in secret_values for q in qset}
    g = {(u, s, q): refresh(u, refsecret, phi[s, q])
         for u in bases for s in secret_values for q in qset}
    inverse = {(u, s, g[u, s, q]): q
               for u in bases for s in secret_values for q in qset}
    checks = 0
    noncommuting = 0
    derangements = 0
    for _, x in rows:
        s = secret[x]
        q = refresh(refbase, refsecret, x)
        for u, v, t, r in product(bases, bases, secret_values, secret_values):
            y = refresh(u, t, x)
            assert refresh(u, s, y) == x  # inverse on the appropriate slice
            assert refresh(u, t, refresh(u, r, x)) == y
            assert refresh(u, t, refresh(v, t, x)) == refresh(v, t, x)
            computed = phi[t, inverse[u, t, g[u, s, q]]]
            assert computed == y
            if refresh(u, t, refresh(v, r, x)) != refresh(v, r, refresh(u, t, x)):
                noncommuting += 1
            if u != v and s != t:
                assert refresh(v, s, y) != x
                derangements += 1
            checks += 1
    assert noncommuting > 0
    allrows = set(secret)
    full_parts = components(allrows, lambda x: (
        refresh(u, t, x) for u in bases for t in secret_values))
    # All two-step secret loops generate all closed paths: insert the
    # reference-base transport to secret 0 between consecutive moves.
    loop_parts = components(qset, lambda q: (
        refresh(v, refsecret, refresh(u, t, q))
        for u in bases for v in bases for t in secret_values))
    assert loop_parts == {frozenset(c & qset) for c in full_parts}
    assert len(full_parts) == 1
    return {
        'name': name, 'scope': 'genuine threshold control, not cyclic(5,7)',
        'rows': len(rows), 'secret_values': len(secret_values),
        'private_bases': len(bases), 'composition_instances': checks,
        'noncommuting_instances': noncommuting,
        'derangement_instances': derangements,
        'normal_form_verified': True, 'component_and_loop_orbits': len(full_parts),
    }


def approximate_label_control(n=64):
    rows = [(s, r, (r + s) % n) for s, r in product((0, 1), range(n))]
    labels = {(s, r, x2): int(r < n // 2) for s, r, x2 in rows}
    mixed = []
    directed_flow = []
    for coordinate in (1, 2):
        parts = defaultdict(list)
        for row in rows:
            parts[row[coordinate]].append(labels[row])
        assert all(len(v) == 2 for v in parts.values())
        mixed_count = sum(len(set(v)) == 2 for v in parts.values())
        mixed.append(F(mixed_count, n))  # mixed fibers carry exactly one bit
        directed_flow.append(sum((F(sum(v), 2) * (1 - F(sum(v), 2))
                                  for v in parts.values()), F(0)) / n)
    assert mixed == [0, F(2, n)]
    assert directed_flow == [0, F(1, 2 * n)]
    assert {((r - 1) % n) for r in range(n)} == set(range(n))
    # The translation generator has one orbit, even though eta tends to 0.
    assert len(components(range(n), lambda r: [(r - 1) % n])) == 1
    return {'noise_symbols': n, 'balanced_label_entropy_bits': 1,
            'conditional_label_entropies_bits': list(map(str, mixed)),
            'directed_cut_flows': list(map(str, directed_flow)),
            'holonomy_transitive': True, 'cyclic_endpoint_profile': False}


def main():
    controls = [
        audit('2-of-2 OTP over F3', list(range(3)), list(range(3)), [0, 1], 3),
        audit('2-of-3 affine threshold over F5', list(range(5)), list(range(5)),
              [0, 1, 2], 5),
    ]
    # Exact polynomial checks supplement the general monotonicity proof.
    for denominator in range(1, 65):
        for numerator in range(denominator + 1):
            a = F(numerator, denominator)
            assert min(a, 1 - a) <= 2 * a * (1 - a) <= F(1, 2)
    assert F(13, 2048) < F(11, 1240)
    report = {'controls': controls, 'approximate_common_label': approximate_label_control(),
              'balanced_cut_flow_endpoint_bound': 'some private U has Q_U > 1/4096',
              'scope': 'exact controls and arithmetic; no cyclic endpoint realization or exclusion'}
    target = Path(__file__).with_suffix('.json')
    target.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
