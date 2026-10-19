"""Exact, independent tensor-spectrum audit of the ternary obstruction.

All arithmetic is integral. No entropy, group, solver, or project module is
used. This checks the support combinatorics, one-coordinate eigenspaces,
every tensor frequency, and an independent combinatorial spectrum formula.
"""
from itertools import product
from pathlib import Path
import json


def authorized(indices):
    return any(all((start + d) % 7 in indices for d in range(5))
               for start in range(7))


def main():
    all_people = set(range(7))
    edges = [{i, (i + 1) % 7} for i in range(7)]
    maximal_private = [all_people - {i, j}
                       for i in range(7) for j in range(i + 1, 7)
                       if {i, j} not in edges]
    assert len(maximal_private) == 14

    basis = [(1, 1, 1), (1, -1, 0), (1, 1, -2)]
    local_eigen = [2, -1, -1]
    for i, v in enumerate(basis):
        assert sum(x * x for x in v) > 0
        for j, w in enumerate(basis):
            assert sum(x * y for x, y in zip(v, w)) == 0 or i == j
        assert tuple(sum(v[b] for b in range(3) if b != a) for a in range(3)) == tuple(local_eigen[i] * x for x in v)

    masks = []
    allowed = []
    dimension = 0
    for mask in range(128):
        active = {i for i in range(7) if mask & (1 << i)}
        privacy_kills = any(active <= private for private in maximal_private)
        assert privacy_kills != authorized(active)
        a = [(-1 if i in active else 2) for i in range(7)]
        eigen = 5 * sum(a) + sum(a[i] * a[(i + 1) % 7] for i in range(7))
        # A separate cardinality/edge-count expansion of the same operator.
        interior_edges = sum(edge <= active for edge in edges)
        alternative = 98 - 27 * len(active) + 9 * interior_edges
        assert eigen == alternative
        record = {"mask": mask, "active": sorted(active),
                  "privacy_kills": privacy_kills, "eigenvalue": eigen,
                  "multiplicity": 2 ** len(active)}
        masks.append(record)
        if not privacy_kills:
            assert eigen < 0
            allowed.append(record)
            dimension += 2 ** len(active)
    assert len(allowed) == 15
    assert {r["eigenvalue"] for r in allowed} == {-1, -19, -28}
    assert dimension == 7 * 32 + 7 * 64 + 128 == 800

    # Independently run through the actual 3^7 tensor eigenvectors by labels.
    tensor_histogram = {}
    for labels in product(range(3), repeat=7):
        active = {i for i, label in enumerate(labels) if label}
        if authorized(active):
            one = [local_eigen[label] for label in labels]
            eigen = 5 * sum(one) + sum(one[i] * one[(i + 1) % 7] for i in range(7))
            assert eigen < 0
            tensor_histogram[eigen] = tensor_histogram.get(eigen, 0) + 1
    assert tensor_histogram == {-1: 224, -19: 448, -28: 128}

    # Direct matrix-action spot checks use actual neighbors of tensor values,
    # rather than the diagonal formula used above.
    direct_checks = 0
    words = tuple(product(range(3), repeat=7))
    samples = [words[i] for i in [0, 1, 2, 3, 14, 42, 128, 729, 1458, 2186]]
    for record in allowed:
        labels = [(1 + (i % 2) if i in record["active"] else 0) for i in range(7)]

        def value(word):
            result = 1
            for label, symbol in zip(labels, word):
                result *= basis[label][symbol]
            return result

        for word in samples:
            actual = 0
            for i in range(7):
                for symbol in range(3):
                    if symbol != word[i]:
                        changed = list(word)
                        changed[i] = symbol
                        actual += 5 * value(changed)
            for i in range(7):
                j = (i + 1) % 7
                for left in range(3):
                    for right in range(3):
                        if left != word[i] and right != word[j]:
                            changed = list(word)
                            changed[i], changed[j] = left, right
                            actual += value(changed)
            assert actual == record["eigenvalue"] * value(word)
            direct_checks += 1
    assert direct_checks == 150

    # Any pair with positive off-diagonal operator entry agrees on a minimal
    # authorized set, which forbids opposite secrets at that pair of words.
    differences = [{i} for i in range(7)] + edges
    for difference in differences:
        agreement = all_people - difference
        assert authorized(agreement)
    row_degree = 5 * 7 * 2 + 7 * 4
    assert row_degree == 98
    output = {"status": "all exact spectral checks passed",
              "space_dimension": 3 ** 7,
              "privacy_allowed_dimension": dimension,
              "maximal_private_sets": [sorted(s) for s in maximal_private],
              "operator": "5 sum_i M_i + sum_i M_i M_(i+1), M_i=K3 adjacency",
              "operator_degree": row_degree,
              "direct_matrix_tensor_spotchecks": direct_checks,
              "allowed_eigenvalue_multiplicities": tensor_histogram,
              "allowed_frequency_masks": allowed,
              "all_frequency_masks": masks,
              "scope": "Written proof applies to every real secret-conditioned distribution; no uniformity or group hypothesis."}
    target = Path(__file__).with_name("ternary_spectral_certificate.json")
    target.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in output.items()
                      if k not in {"all_frequency_masks", "allowed_frequency_masks", "maximal_private_sets"}}, indent=2))


if __name__ == "__main__":
    main()
