"""Independent, standard-library-only exact checker of prime-field schemes.

This file intentionally imports no construction-side linear algebra.
JSON: field prime p, secret_dim d, random_dim r, shares[i] a row matrix
with d+r columns (secret first), minimal_authorized integer bit masks.
"""
import argparse
import json
from fractions import Fraction
from pathlib import Path


def rank(matrix, prime):
    """Incremental row-space basis, reducing each new vector against old pivots."""
    basis = {}
    for vector in matrix:
        v = [int(x) % prime for x in vector]
        for pivot in sorted(basis):
            if v[pivot]:
                multiplier = v[pivot]
                v = [(x - multiplier * y) % prime for x, y in zip(v, basis[pivot])]
        if any(v):
            pivot = next(i for i, x in enumerate(v) if x)
            inverse = pow(v[pivot], -1, prime)
            basis[pivot] = [(x * inverse) % prime for x in v]
    return len(basis)


def validate(scheme):
    p, d, r = scheme['field'], scheme['secret_dim'], scheme['random_dim']
    assert isinstance(p, int) and p >= 2
    assert all(p % j for j in range(2, int(p**0.5) + 1)), 'Only prime fields supported'
    assert isinstance(d, int) and d > 0 and isinstance(r, int) and r >= 0
    blocks = scheme['shares']
    n = len(blocks)
    minima = scheme['minimal_authorized']
    assert minima and all(isinstance(a, int) and 0 < a < (1 << n) for a in minima)
    assert len(set(minima)) == len(minima)
    assert all(a == b or (a & b) != a for a in minima for b in minima)
    for block in blocks:
        assert all(len(row) == d + r for row in block)
        assert all(isinstance(x, int) for row in block for x in row)
    failures, profile = [], []
    for a in range(1 << n):
        rows = [row for i, block in enumerate(blocks) if (a >> i) & 1 for row in block]
        full_rank = rank(rows, p)
        random_rank = rank([row[d:] for row in rows], p)
        leaked_dimension = full_rank - random_rank
        authorized = any((a & b) == b for b in minima)
        expected = d if authorized else 0
        profile.append(leaked_dimension)
        if leaked_dimension != expected:
            failures.append(dict(coalition=a, expected=expected, actual=leaked_dimension))
    return dict(name=scheme.get('name'), valid=not failures, field=p, secret_dim=d,
                random_dim=r, share_lengths=[len(b) for b in blocks],
                share_ranks=[rank(b, p) for b in blocks],
                ratio=str(Fraction(max(map(len, blocks)), d)),
                coalitions_checked=1 << n, failures=failures, leakage_profile=profile)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('files', nargs='+', type=Path)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    results = [validate(json.loads(path.read_text(encoding='utf-8'))) for path in args.files]
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(results, indent=2) + '\n', encoding='utf-8')
    for result in results:
        print(json.dumps({k: v for k, v in result.items() if k != 'leakage_profile'}))
    raise SystemExit(0 if all(result['valid'] for result in results) else 1)


if __name__ == '__main__':
    main()

