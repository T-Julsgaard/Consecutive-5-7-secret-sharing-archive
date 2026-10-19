"""Exact auxiliary checks; no solver or discovery-module imports.

The proof is in notes/sprint4_affine_structure.md. Finite checks here do not
replace the general hyperplane argument or assert a global construction.
"""
from itertools import combinations, product
import json


def rank(rows):
    rows = [list(r) for r in rows]
    pivot = 0
    for j in range(3):
        found = next((i for i in range(pivot, len(rows)) if rows[i][j] % 3), None)
        if found is None:
            continue
        rows[pivot], rows[found] = rows[found], rows[pivot]
        a = pow(rows[pivot][j], -1, 3)
        rows[pivot] = [(a * x) % 3 for x in rows[pivot]]
        for i in range(len(rows)):
            if i != pivot:
                a = rows[i][j]
                rows[i] = [(x - a * y) % 3 for x, y in zip(rows[i], rows[pivot])]
        pivot += 1
    return pivot


def main():
    # All affine subspaces of a two-dimensional ternary fiber.
    points = list(product(range(3), repeat=2))
    flats = {frozenset([a]) for a in points}
    for a in points:
        for direction in points[1:]:
            flats.add(frozenset(((a[0] + t * direction[0]) % 3,
                                 (a[1] + t * direction[1]) % 3) for t in range(3)))
    flats.add(frozenset(points))
    assert len(flats) == 22
    disjoint_fours = 0
    for chosen in combinations(flats, 4):
        if any(a & b for a, b in combinations(chosen, 2)):
            continue
        disjoint_fours += 1
        sizes = [len(x) for x in chosen]
        assert max(sizes) <= 3 and sizes.count(3) <= 2
        lines = [x for x in chosen if len(x) == 3]
        if len(lines) == 2:
            def line_direction(line):
                a = next(iter(line))
                return frozenset(((b[0]-a[0]) % 3, (b[1]-a[1]) % 3) for b in line)
            assert line_direction(lines[0]) == line_direction(lines[1])

    # Enumerate all 1,800 elemental eight-variable Shannon rows. This check
    # confirms the access-indicator coefficient bounds, including secret rows.
    minimal = [127 ^ (1 << i) ^ (1 << ((i + 1) % 7)) for i in range(7)]
    def auth(t):
        return any(t & a == a for a in minimal)
    def w(k):
        return int(bool(k & 128) or auth(k & 127))
    coefficients = {-1: 0, 0: 0, 1: 0}
    for i, j in combinations(range(8), 2):
        for z in range(256):
            if z & ((1 << i) | (1 << j)):
                continue
            c = w(z | (1 << i)) + w(z | (1 << j)) - w(z) - w(z | (1 << i) | (1 << j))
            assert c in coefficients
            coefficients[c] += 1
    for i in range(8):
        assert w(255) - w(255 ^ (1 << i)) in (0, 1)
    assert sum(coefficients.values()) == 1792
    assert 4 ** 4 > 3 ** 5  # log_3(4) > 5/4, without numerical logarithms.

    # Four local affine graphs, with no common direction-annihilating check.
    us = [(0, 0), (1, 0), (0, 1), (1, 1)]
    images = []
    for u, v in us:
        images.append({(b, (2 * v + b * u) % 3, (u + b * v) % 3) for b in range(3)})
    assert all(not (a & b) for a, b in combinations(images, 2))
    assert all({row[0] for row in image} == {0, 1, 2} for image in images)
    assert rank([(1, u, v) for u, v in us]) == 3
    print(json.dumps(dict(verified=True, disjoint_fiber_quadruples=disjoint_fours,
                          elemental_cmi_access_coefficients=coefficients,
                          local_counterexample_direction_rank=3,
                          claim="restricted target obstruction; no unrestricted bound improvement"), indent=2))


if __name__ == "__main__":
    main()
