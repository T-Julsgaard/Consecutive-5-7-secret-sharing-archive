"""Check the complete q=2 conditional local permutation normal form.

This is not a construction of seven shares. It checks the elementary affine
classification and one 16-word fiber conditional on four consecutive shares.
All calculations are exact integers and the standard library suffices.
"""

from itertools import permutations, product
import json
from pathlib import Path


def vector(symbol):
    return symbol & 1, (symbol >> 1) & 1


def symbol(bits):
    return bits[0] + 2 * bits[1]


def main():
    representations = {}
    invertible_count = 0
    for flat in product(range(2), repeat=4):
        a, b, c, d = flat
        if (a * d - b * c) % 2 != 1:
            continue
        invertible_count += 1
        for offset in product(range(2), repeat=2):
            outputs = []
            for x in range(4):
                u, v = vector(x)
                outputs.append(symbol(((a * u + b * v + offset[0]) % 2,
                                       (c * u + d * v + offset[1]) % 2)))
            perm = tuple(outputs)
            assert len(set(perm)) == 4
            assert perm not in representations
            representations[perm] = {
                "matrix": [[a, b], [c, d]],
                "translation": list(offset),
                "permutation": list(perm),
            }
    assert invertible_count == 6
    assert set(representations) == set(permutations(range(4)))

    # Adjacent authorized-fiber swaps are the two grid flips. Check every
    # possible middle-variable permutation, not merely the example below.
    for perm in representations:
        square = [(u, perm[u + 2 * v], v)
                  for u, v in product(range(2), repeat=2)]
        assert len(set(square)) == 4
        for u, v in product(range(2), repeat=2):
            current = (u, perm[u + 2 * v], v)
            flip_u = (u ^ 1, perm[(u ^ 1) + 2 * v], v)
            flip_v = (u, perm[u + 2 * (v ^ 1)], v ^ 1)
            assert [i for i in range(3) if current[i] != flip_u[i]] == [0, 1]
            assert [i for i in range(3) if current[i] != flip_v[i]] == [1, 2]
            assert (u ^ 1, perm[(u ^ 1) + 2 * (v ^ 1)], v ^ 1) in square

    # Four different secret keys. The two endpoint shares have alphabets of
    # size eight. The middle variable has a conditional alphabet of size four.
    keyed = sorted(representations)[::6]
    assert len(keyed) == 4
    rows = [(s, 2 * s + u, keyed[s][u + 2 * v], 2 * s + v)
            for s, u, v in product(range(4), range(2), range(2))]
    assert len(rows) == len(set(rows)) == 16
    counts = {}
    for columns in [(0,), (1,), (2,), (3,), (0, 2), (1, 3), (1, 2), (2, 3)]:
        multiplicities = {}
        for row in rows:
            image = tuple(row[j] for j in columns)
            multiplicities[image] = multiplicities.get(image, 0) + 1
        counts[",".join(map(str, columns))] = {
            "support": len(multiplicities),
            "multiplicities": sorted(set(multiplicities.values())),
        }
    assert counts["0"] == {"support": 4, "multiplicities": [4]}
    assert counts["1"] == counts["3"] == {
        "support": 8, "multiplicities": [2]}
    assert counts["2"] == {"support": 4, "multiplicities": [4]}
    for key in ["0,2", "1,3", "1,2", "2,3"]:
        assert counts[key] == {"support": 16, "multiplicities": [1]}
    assert all(s == y // 2 == w // 2 for s, y, z, w in rows)

    certificate = {
        "scope": "All 24 permutations of four symbols; one conditional fiber only.",
        "not_a_seven_share_scheme": True,
        "field": 2,
        "invertible_matrix_count": invertible_count,
        "affine_permutation_count": len(representations),
        "all_four_symbol_permutations_covered": True,
        "adjacent_swap_commuting_squares_checked": 24,
        "representations": [representations[p] for p in sorted(representations)],
        "example_keyed_permutations": [list(p) for p in keyed],
        "example_rows_S_Y_Z_W": [list(row) for row in rows],
        "projection_counts": counts,
    }
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(certificate, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "passed", "affine_permutations": 24,
                      "conditional_example_rows": 16,
                      "certificate": str(target)}, indent=2))


if __name__ == "__main__":
    main()
