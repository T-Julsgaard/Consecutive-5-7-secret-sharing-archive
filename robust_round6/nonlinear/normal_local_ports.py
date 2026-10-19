"""Exact GF4 audits of local S4 sign-secret ports and one relative-S3 edge."""
from itertools import permutations, product
from collections import Counter
from pathlib import Path
import json


def multiply(a, b):
    value = 0
    while b:
        if b & 1:
            value ^= a
        b >>= 1
        a <<= 1
        if a & 4:
            a ^= 7
    return value


def rank(rows):
    rows = [list(row) for row in rows if any(row)]
    if not rows:
        return 0
    pivot = 0
    for column in range(len(rows[0])):
        chosen = next((i for i in range(pivot, len(rows)) if rows[i][column]), None)
        if chosen is None:
            continue
        rows[pivot], rows[chosen] = rows[chosen], rows[pivot]
        inverse = next(x for x in (1, 2, 3)
                       if multiply(rows[pivot][column], x) == 1)
        rows[pivot] = [multiply(x, inverse) for x in rows[pivot]]
        for i in range(len(rows)):
            if i != pivot and rows[i][column]:
                scale = rows[i][column]
                rows[i] = [x ^ multiply(scale, y)
                           for x, y in zip(rows[i], rows[pivot])]
        pivot += 1
        if pivot == len(rows):
            break
    return pivot


def add(a, b):
    return tuple(x ^ y for x, y in zip(a, b))


def main():
    group = tuple(permutations(range(4)))
    index = {g: i for i, g in enumerate(group)}
    identity = index[(0, 1, 2, 3)]
    table = [[index[tuple(g[h[x]] for x in range(4))]
              for h in group] for g in group]
    parity = [sum(g[i] > g[j] for i in range(4) for j in range(i + 1, 4)) % 2
              for g in group]
    partitions = [frozenset((frozenset((0, 1)), frozenset((2, 3)))),
                  frozenset((frozenset((0, 2)), frozenset((1, 3)))),
                  frozenset((frozenset((0, 3)), frozenset((1, 2))))]
    actions = [tuple(partitions.index(frozenset(
        frozenset(g[x] for x in pair) for pair in p)) for p in partitions)
        for g in group]
    subgroups = [frozenset(i for i, g in enumerate(group) if g[x] == x)
                 for x in range(4)]
    subgroups += [frozenset(i for i in range(24) if actions[i][x] == x)
                  for x in range(3)]
    rows = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1),
            (1, 1, 0), (1, 0, 1), (0, 1, 1)]
    secret = (1, 2, 3)
    plane_basis = [rows[4], rows[5]]
    local = []
    states = Counter()
    for mask in range(128):
        h = set(range(24))
        observed = []
        for i in range(7):
            if mask >> i & 1:
                h.intersection_update(subgroups[i])
                observed.append(rows[i])
        authorized = all(parity[g] == 0 for g in h)
        assert authorized == (rank(observed + [secret]) == rank(observed))
        projection = frozenset(actions[g] for g in h)
        intersection_dimension = rank(observed) + 2 - rank(observed + plane_basis)
        assert (len(projection), intersection_dimension) in [(6, 0), (2, 1), (1, 2)]
        if len(projection) == 2:
            fixed = next(x for x in range(3) if all(p[x] == x for p in projection))
            assert rank(observed + [rows[4 + fixed]]) == rank(observed)
        states[(len(projection), intersection_dimension)] += 1
        local.append((h, observed, projection))

    # Relative S3 subgroup: equality of the two quotient permutations.
    # It has two GF4 rows identifying the two partition planes.
    z = (0, 0, 0)
    glue = [p + p for p in plane_basis]
    first_secret = secret + z
    second_secret = z + secret
    relative_tests = 0
    for left in local:
        for right in local:
            common = left[2] & right[2]
            odd = any(sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3)) % 2
                      for p in common)
            expected_information_dimension = 1 if odd else 2
            observed = glue + [r + z for r in left[1]] + [z + r for r in right[1]]
            actual = rank(observed) + 2 - rank(observed + [first_secret, second_secret])
            assert actual == expected_information_dimension
            assert rank(observed + [add(first_secret, second_secret)]) == rank(observed)
            relative_tests += 1

    # Single-coordinate order-four subgroups: regular V4 reveals sign;
    # nonregular V4 has the same sign port as its partition observation;
    # cyclic C4 has the port of a 2D external line through that partition row.
    local_complex = 0
    for p in range(3):
        d8 = subgroups[4 + p]
        for kind in ("C4", "nonregular_V4"):
            if kind == "C4":
                generator = next(g for g in d8 if parity[g] and
                                 all(group[g][x] != x for x in range(4)))
                h = {identity}
                value = identity
                for _ in range(3):
                    value = table[value][generator]
                    h.add(value)
                assert len(h) == 4
                # Select an external line through the partition point.
                candidates = [r for r in product(range(4), repeat=3)
                              if rank([rows[4 + p], r]) == 2
                              and rank([rows[4 + p], r, secret]) == 3
                              and all(rank([rows[4 + p], r, q]) == 3 for q in rows[:4])]
                assert candidates
                extra = [rows[4 + p], candidates[0]]
            else:
                odd_involutions = [g for g in d8 if parity[g] and table[g][g] == identity]
                assert len(odd_involutions) == 2
                h = {identity, *odd_involutions,
                     table[odd_involutions[0]][odd_involutions[1]]}
                assert len(h) == 4
                extra = [rows[4 + p]]
            for original_h, observed, _ in local:
                allowed = original_h & h
                authorized = all(parity[g] == 0 for g in allowed)
                assert authorized == (rank(observed + extra + [secret]) == rank(observed + extra))
                local_complex += 1

    # At most one index<=6 is possible under the proved 50/33 average bound:
    # (6^2*9^5)^33 < 4^(350), equivalently 3^198 < 2^317.
    assert 3 ** 198 < 2 ** 317
    # With one index6, three index8 shares already violate that bound.
    assert (6 * 8 ** 3 * 9 ** 3) ** 33 < 4 ** 350
    result = {
        "status": "PASS",
        "local_coalitions": len(local),
        "local_projection_dimensions": {str(k): v for k, v in states.items()},
        "relative_S3_two_factor_checks": relative_tests,
        "single_coordinate_C4_and_nonregular_V4_checks": local_complex,
        "at_most_one_small_share_integer_comparison": True,
        "one_index6_implies_at_most_two_index8_integer_comparison": True,
        "unresolved": "One twisted D8-character share coupled to other coordinate parities",
    }
    Path(__file__).with_name("normal_local_ports_checks.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
