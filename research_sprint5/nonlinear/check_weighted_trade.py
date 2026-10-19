"""Exact finite probability-law checks and interaction-support audit.

This is a construction verifier, not a search and not an existence proof.
Only Python's standard library is used. Integer multiplicities represent
uniform dealer microstates; repeated rows need not have equal weights.
"""
import json
from collections import defaultdict
from fractions import Fraction
from itertools import combinations


def projected_law(rows, mask, n):
    total = sum(weight for _, weight in rows)
    assert total > 0 and all(weight > 0 for _, weight in rows)
    out = defaultdict(Fraction)
    for row, weight in rows:
        assert len(row) == n
        key = tuple(row[i] for i in range(n) if mask >> i & 1)
        out[key] += Fraction(weight, total)
    return dict(out)


def check_laws(laws, n, authorized):
    failures = []
    for mask in range(1 << n):
        projections = [projected_law(rows, mask, n) for rows in laws]
        if authorized(mask):
            for s, t in combinations(range(len(laws)), 2):
                if projections[s].keys() & projections[t].keys():
                    failures.append([mask, 'recovery', s, t])
        elif any(p != projections[0] for p in projections[1:]):
            failures.append([mask, 'privacy'])
    return failures


def audit_interaction_patterns():
    n, full = 7, 127
    edges = [(1 << i) | (1 << ((i + 1) % n)) for i in range(n)]
    authorized_fives = {full ^ edge for edge in edges}
    private_fives = [full ^ ((1 << i) | (1 << j))
                     for i, j in combinations(range(n), 2)
                     if ((1 << i) | (1 << j)) not in edges]
    allowed = {t for t in range(1 << n)
               if all(t & u != t for u in private_fives)}
    explicit = authorized_fives | {full ^ (1 << i) for i in range(n)} | {full}
    assert allowed == explicit and len(allowed) == 15
    # Marginalizing any allowed component onto A kills all but A itself.
    for a in authorized_fives:
        assert {t for t in allowed if t & a == t} == {a}
    return {str(k): sum(t.bit_count() == k for t in allowed) for k in (5, 6, 7)}


def main():
    # Two alternating 4-cycles sharing the red (0,0) edge.
    weighted = [
        [([0, 0], 2), ([1, 1], 1), ([2, 2], 1)],
        [([0, 1], 1), ([1, 0], 1), ([0, 2], 1), ([2, 0], 1)],
    ]
    failures = check_laws(weighted, 2, lambda mask: mask == 3)
    assert not failures
    uniform_distinct = [[(row, 1) for row, _ in rows] for rows in weighted]
    rejected = check_laws(uniform_distinct, 2, lambda mask: mask == 3)
    assert rejected == [[1, 'privacy'], [2, 'privacy']]
    collision = [[([0, 0], 1)], [([0, 0], 1)]]
    assert [3, 'recovery', 0, 1] in check_laws(collision, 2, lambda m: m == 3)
    print(json.dumps({
        'verified': True,
        'gamma57_allowed_interaction_sets_by_order': audit_interaction_patterns(),
        'weighted_two_of_two_all_coalitions_verified': 4,
        'uniform_distinct_support_privacy_failures': len(rejected),
        'gamma57_construction_found': False,
    }, indent=2))


if __name__ == '__main__':
    main()
