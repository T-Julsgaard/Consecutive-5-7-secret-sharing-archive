"""Exact linear-algebra control for the private-update entropy theorem.

Standard library only. No full support is enumerated. This is an actual
8/5 scheme control, never a realization of the 50/33 numerical entropy face.
The general entropy proof is in notes/sprint9_entropy_expansion.md.
"""
from pathlib import Path
from itertools import combinations
import json

ROOT = Path(__file__).resolve().parents[2]


def reduced(rows, p, width):
    a = [[int(x) % p for x in row] for row in rows]
    pivots = []
    for col in range(width):
        start = len(pivots)
        j = next((j for j in range(start, len(a)) if a[j][col]), None)
        if j is None:
            continue
        a[start], a[j] = a[j], a[start]
        inv = pow(a[start][col], -1, p)
        a[start] = [x * inv % p for x in a[start]]
        for j in range(len(a)):
            if j != start and a[j][col]:
                mul = a[j][col]
                a[j] = [(x - mul * y) % p for x, y in zip(a[j], a[start])]
        pivots.append(col)
        if len(pivots) == len(a):
            break
    return a[:len(pivots)], pivots


def rank(rows, p, width):
    return len(reduced(rows, p, width)[1])


def kernel(rows, p, width):
    a, pivots = reduced(rows, p, width)
    result = []
    for free in range(width):
        if free in pivots:
            continue
        v = [0] * width
        v[free] = 1
        for row, pivot in zip(a, pivots):
            v[pivot] = -row[free] % p
        assert all(sum(x * y for x, y in zip(row, v)) % p == 0 for row in rows)
        result.append(v)
    return result


def main():
    scheme = json.loads((ROOT / 'constructions/cyclic_5_7_8_5.json').read_text())
    p, d, r = (scheme[k] for k in ('field', 'secret_dim', 'random_dim'))
    n = d + r
    assert (p, d, r) == (17, 5, 38)
    shares = scheme['shares']
    def rows(mask):
        return [v for i in range(7) if mask >> i & 1 for v in shares[i]]
    authorized = [127 ^ ((1 << i) | (1 << ((i + 1) % 7))) for i in range(7)]
    private = [127 ^ ((1 << i) | (1 << j)) for i, j in combinations(range(7), 2)
               if (j - i) % 7 not in (1, 6)]
    assert len(private) == 14
    assert rank(rows(127), p, n) == n
    for mask in range(128):
        raw = rows(mask)
        leaked = rank(raw, p, n) - rank([v[d:] for v in raw], p, r)
        assert leaked == (d if any(mask & a == a for a in authorized) else 0)
    assert all(rank(rows(a), p, n) == 40 for a in authorized)
    assert all(rank(rows(127 ^ (1 << i)), p, n) == n for i in range(7))
    kernels = {u: kernel(rows(u), p, n) for u in private}
    assert all(len(vs) == d for vs in kernels.values())
    all_directions = [v for vs in kernels.values() for v in vs]
    assert rank(all_directions, p, n) == n

    # One deterministic gain-greedy order, not a minimal-cardinality search.
    chosen, basis, grouped_basis = [], [], {}
    remaining = set(private)
    while rank(basis, p, n) < n:
        u = max(sorted(remaining), key=lambda u: rank(basis + kernels[u], p, n))
        chosen.append(u)
        remaining.remove(u)
        grouped_basis[u] = []
        for v in kernels[u]:
            if rank(basis + [v], p, n) > len(basis):
                basis.append(v)
                grouped_basis[u].append(v)
    assert len(basis) == n
    assert sum(map(len, grouped_basis.values())) == n
    for u, vs in grouped_basis.items():
        assert all(all(sum(x * y for x, y in zip(row, v)) % p == 0
                       for row in rows(u)) for v in vs)
    result = {
        'field': p, 'secret_dimension': d, 'source_dimension': n,
        'actual_ratio': '8/5', 'all_coalitions_verified': 128,
        'all_authorized_fives_independent': True,
        'all_private_completions_deterministic': True,
        'all_six_share_tuples_determine_full': True,
        'private_kernel_dimensions': {str(u): len(vs) for u, vs in kernels.items()},
        'private_kernel_joint_span': n,
        'greedy_spanning_private_masks': chosen,
        'group_dimensions': {str(u): len(vs) for u, vs in grouped_basis.items()},
        'grouped_basis': {str(u): vs for u, vs in grouped_basis.items()},
        'entropy_constant_maximum': len(chosen),
        'tensor_power_uniform': True,
        'scope': 'Actual F17 control; qualitative endpoint properties only. '
                 'Not the forced 50/33 numerical entropy profile or a new bound.'}
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'grouped_basis'}, indent=2))


if __name__ == '__main__':
    main()
