"""Exact finite audits for the A4-product obstruction, without group packages.

The proof is dimension-independent. Here we check its module decomposition
and every codimension-one invariant hyperplane case through three factors.
"""
from itertools import product, permutations
from collections import Counter
from pathlib import Path
import json


def rotate(value, exponent=1):
    # Basis 1,w of F4, with w^2=w+1; bit zero is coefficient of 1.
    for _ in range(exponent % 3):
        a, b = value & 1, value >> 1
        value = b | ((a ^ b) << 1)
    return value


def action(word, t):
    return sum(rotate((word >> (2 * i)) & 3, exponent) << (2 * i)
               for i, exponent in enumerate(t))


def dot_binary(left, right):
    return (left & right).bit_count() % 2


def main():
    projection_tests = 0
    hyperplane_tests = 0
    invariant_tests = 0
    for m in range(1, 4):
        vectors = range(1 << (2 * m))
        t_group = tuple(product(range(3), repeat=m))
        # R_i+R_i^2 is precisely the projection onto coordinate i.
        for i in range(m):
            first = tuple(1 if j == i else 0 for j in range(m))
            second = tuple(2 if j == i else 0 for j in range(m))
            for word in vectors:
                actual = action(word, first) ^ action(word, second)
                assert actual == (word & (3 << (2 * i)))
                projection_tests += 1

        # All T-hyperplanes, not just coordinate ones; normals up to nonzero
        # scalar are normalized to have first nonzero coordinate one.
        normals = [a for a in t_group if any(a)
                   and next(x for x in a if x) == 1]
        assert len(normals) == (3 ** m - 1) // 2
        for normal in normals:
            subgroup = [t for t in t_group
                        if sum(x * y for x, y in zip(normal, t)) % 3 == 0]
            assert len(subgroup) == 3 ** (m - 1)
            for functional in range(1, 1 << (2 * m)):
                invariant = all(
                    all(dot_binary(functional, action(1 << bit, t))
                        == dot_binary(functional, 1 << bit)
                        for bit in range(2 * m))
                    for t in subgroup)
                hyperplane_tests += 1
                if not invariant:
                    continue
                invariant_tests += 1
                # U=kernel(functional). If its secret-coordinate projection
                # is full, U must contain the entire secret coordinate.
                kernel = [v for v in vectors if not dot_binary(functional, v)]
                for secret_coordinate in range(m):
                    full_projection = {((v >> (2 * secret_coordinate)) & 3)
                                       for v in kernel} == {0, 1, 2, 3}
                    contains_coordinate = all((v << (2 * secret_coordinate))
                                              in kernel for v in range(4))
                    assert not full_projection or contains_coordinate

    # Sharpness for the general class (not our seven-person access rule):
    # an explicit two-out-of-two scheme on A4 x A4 with share size twelve.
    a4 = [p for p in permutations(range(4))
          if sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4)) % 2 == 0]

    def compose(left, right):
        return tuple(left[right[i]] for i in range(4))

    def inverse(p):
        return tuple(p.index(i) for i in range(4))

    def multiply(left, right):
        return tuple(compose(x, y) for x, y in zip(left, right))

    t = (0, 2, 3, 1)
    group = list(product(a4, repeat=2))
    secret_subgroup = [(a, b) for a, b in group if a[0] == 0]
    h1 = [(a, a) for a in a4]
    h2 = [(a, compose(compose(t, a), inverse(t))) for a in a4]

    def labels(subgroup):
        return {g: min(multiply(g, h) for h in subgroup) for g in group}

    s, x, y = (labels(h) for h in [secret_subgroup, h1, h2])
    assert len(set(s.values())) == 4
    assert len(set(x.values())) == len(set(y.values())) == 12
    assert set(Counter((s[g], x[g]) for g in group).values()) == {3}
    assert set(Counter((s[g], y[g]) for g in group).values()) == {3}
    decodes = {}
    for g in group:
        observed = (x[g], y[g])
        if observed in decodes:
            assert decodes[observed] == s[g]
        decodes[observed] = s[g]
    result = {"status": "all A4-product module checks passed",
              "coordinate_projection_tests": projection_tests,
              "hyperplane_and_functional_tests": hyperplane_tests,
              "invariant_hyperplanes_encountered": invariant_tests,
              "sharpness_two_participant_source_points": len(group),
              "sharpness_secret_alphabet": len(set(s.values())),
              "sharpness_share_alphabets": [len(set(x.values())), len(set(y.values()))],
              "scope": "Every finite A4 power is addressed by the written proof; finite audit uses m=1,2,3."}
    Path(__file__).with_name("A4_product_checks.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
