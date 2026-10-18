"""Exact equality classification for additive ideal-block decompositions.

Enumerate every ideal pair-profile component independently, classify tight
pieces, and supply a rational left inverse proving unique optimal weights.
"""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json


def rotate(parts, shift):
    return tuple(sorted(tuple(sorted((v + shift) % 7 for v in part)) for part in parts))


def pieces():
    def visit(labels, maximum):
        if len(labels) == 7:
            if maximum >= 2:
                yield tuple(tuple(i for i, x in enumerate(labels) if x == j)
                            for j in range(1, maximum + 1))
            return
        for label in range(maximum + 2):
            yield from visit(labels + [label], max(maximum, label))
    yield from visit([], 0)


def edges(parts):
    return {tuple(sorted((u, v))) for a, b in combinations(parts, 2) for u in a for v in b}


def main():
    tight = set(); count = 0
    for parts in pieces():
        count += 1
        counts = [0, 0, 0]
        for u, v in edges(parts):
            counts[min((u - v) % 7, (v - u) % 7) - 1] += 1
        cost = sum(map(len, parts))
        slack = 8 * cost - 6 * counts[1] - 7 * counts[2] + 13 * counts[0]
        assert slack >= 0
        if slack == 0:
            assert counts[0] == 0
            tight.add(min(rotate(parts, s) for s in range(7)))
    assert count == 4012 and len(tight) == 2
    or_slacks = []
    for mask in range(1, 128):
        counts = [0, 0, 0]
        for u, v in combinations(range(7), 2):
            if mask & ((1 << u) | (1 << v)):
                counts[min((u - v) % 7, (v - u) % 7) - 1] += 1
        or_slacks.append(8 * mask.bit_count() - 6 * counts[1] - 7 * counts[2] + 13 * counts[0])
    assert min(or_slacks) > 0
    types = sorted(tight)
    blocks = [rotate(parts, s) for parts in types for s in range(7)]
    graph_edges = [(u, v) for u, v in combinations(range(7), 2) if v - u not in (1, 6)]
    A = [[int(edge in edges(block)) for block in blocks] for edge in graph_edges]
    A += [[int(any(i in part for part in block)) for block in blocks] for i in range(7)]
    b = [F(1)] * 14 + [F(13, 8)] * 7
    expected = [F(1, 4) if len(parts) == 3 else F(1, 8) for parts in blocks]
    assert all(sum(F(a) * x for a, x in zip(row, expected)) == rhs for row, rhs in zip(A, b))
    # Track row operations to construct L with L*A=I_14.
    augmented = [[F(v) for v in row] + [F(i == j) for j in range(21)]
                 for i, row in enumerate(A)]
    pivots = []
    for col in range(14):
        pivot = next((i for i in range(len(pivots), 21) if augmented[i][col]), None)
        if pivot is None: continue
        row = len(pivots)
        augmented[row], augmented[pivot] = augmented[pivot], augmented[row]
        scale = augmented[row][col]
        augmented[row] = [x / scale for x in augmented[row]]
        for i in range(21):
            if i != row and augmented[i][col]:
                scale = augmented[i][col]
                augmented[i] = [x - scale * y for x, y in zip(augmented[i], augmented[row])]
        pivots.append(col)
    assert pivots == list(range(14)), 'Optimal weights may not be unique'
    L = [row[14:] for row in augmented[:14]]
    # Direct checks of the certificate, independent of the elimination history.
    assert all(sum(L[i][k] * A[k][j] for k in range(21)) == int(i == j)
               for i in range(14) for j in range(14))
    assert [sum(x * y for x, y in zip(row, b)) for row in L] == expected
    result = dict(description=__doc__, labeled_components_checked=count,
                  singleton_OR_pieces_checked=127, minimum_OR_slack=min(or_slacks),
                  tight_rotation_types=types, blocks=blocks, A=A, b=list(map(str, b)),
                  rank=14, left_inverse=[list(map(str, row)) for row in L],
                  unique_weights=list(map(str, expected)))
    Path(__file__).with_name('optimal_cover_rigidity_certificate.json').write_text(json.dumps(result, indent=2) + '\n')
    print(f'PASS: {count} components; exactly2 tight rotation types; rational left inverse proves14 unique weights {expected}')


if __name__ == '__main__': main()
