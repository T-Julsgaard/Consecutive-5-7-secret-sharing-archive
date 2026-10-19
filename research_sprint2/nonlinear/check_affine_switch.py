"""Exact verification of secret-dependent affine-support schemes.

This tests a proposed finite scheme, not feasibility of the entire family.
No NumPy, floating-point arithmetic, or source-point enumeration is used.
Schema: prime field; seven share_dims; supports with offset and basis rows.
"""
import argparse
import json
from math import isqrt
from pathlib import Path


def rank(rows, p):
    a = [list(map(lambda x: x % p, row)) for row in rows]
    if not a:
        return 0
    n = len(a[0])
    r = 0
    for j in range(n):
        pivot = next((i for i in range(r, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        c = pow(a[r][j], -1, p)
        a[r] = [(c * x) % p for x in a[r]]
        for i in range(r + 1, len(a)):
            if a[i][j]:
                c = a[i][j]
                a[i] = [(x - c * y) % p for x, y in zip(a[i], a[r])]
        r += 1
        if r == len(a):
            break
    return r


def authorized(mask, n=7):
    return any((mask & (((1 << n) - 1) ^ ((1 << i) | (1 << ((i+1) % n)))))
               == (((1 << n) - 1) ^ ((1 << i) | (1 << ((i+1) % n))))
               for i in range(n))


def verify(data):
    p = data['field']
    assert isinstance(p, int) and p >= 2
    assert all(p % d for d in range(2, isqrt(p) + 1)), 'Prime field required'
    dims = data['share_dims']
    assert len(dims) == 7 and all(isinstance(x, int) and x >= 0 for x in dims)
    n = sum(dims)
    supports = data['supports']
    assert len(supports) >= 2
    for c in supports:
        assert len(c['offset']) == n
        assert all(len(row) == n for row in c['basis'])
        assert all(isinstance(x, int) for row in [c['offset']] + c['basis'] for x in row)
    blocks = []
    start = 0
    for size in dims:
        blocks.append(list(range(start, start + size)))
        start += size
    failures = []
    coalition_ranks = {}
    for mask in range(128):
        cols = [j for i, block in enumerate(blocks) if mask >> i & 1 for j in block]
        b = [[[row[j] % p for j in cols] for row in c['basis']] for c in supports]
        a = [[c['offset'][j] % p for j in cols] for c in supports]
        ranks = [rank(rows, p) for rows in b]
        coalition_ranks[str(mask)] = ranks
        for s in range(len(supports)):
            for t in range(s):
                diff = [(x-y) % p for x, y in zip(a[s], a[t])]
                union_rank = rank(b[s] + b[t], p)
                augmented = rank(b[s] + b[t] + [diff], p)
                if authorized(mask):
                    good = augmented > union_rank
                else:
                    good = (ranks[s] == ranks[t] == union_rank == augmented)
                if not good:
                    failures.append({'mask': mask, 'secrets': [t, s],
                                     'requirement': 'disjoint' if authorized(mask) else 'equal'})
    share_sizes = [p ** coalition_ranks[str(1 << i)][0] for i in range(7)]
    return {'verified': not failures, 'secret_size': len(supports),
            'share_sizes_if_private': share_sizes,
            'source_dimensions': [rank(c['basis'], p) for c in supports],
            'coalitions_checked': 128, 'failed_pair_checks': len(failures),
            'first_failures': failures[:10]}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('candidate', type=Path)
    args = parser.parse_args()
    result = verify(json.loads(args.candidate.read_text(encoding='utf-8')))
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result['verified'] else 1)
