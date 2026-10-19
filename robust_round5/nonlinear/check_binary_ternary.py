"""Independent finite audits for the binary/ternary group obstruction.

No project modules, group lists, numerical optimization, or prior certificates
are imported. The unbounded group reduction is a proof in the accompanying
note; this program checks its finite access-structure and local algebra steps.
"""
from itertools import combinations, product
import json
from pathlib import Path


def partitions(items):
    if not items:
        yield ()
        return
    head, *tail = items
    for part in partitions(tail):
        yield ((head,),) + part
        for j in range(len(part)):
            yield part[:j] + ((head,) + part[j],) + part[j + 1:]


def span(generators, m):
    answer = {(0,) * m}
    for row in generators:
        answer = {tuple((x + c * y) % 3 for x, y in zip(v, row))
                  for v in answer for c in range(3)}
    return frozenset(answer)


def all_subspaces(m):
    # Breadth-first closure by adjoining each vector; dimensions at most three.
    vectors = tuple(product(range(3), repeat=m))
    spaces = {span([], m)}
    frontier = set(spaces)
    while frontier:
        following = set()
        for space in frontier:
            for v in vectors:
                if v not in space:
                    extension = span(list(space) + [v], m)
                    if extension not in spaces:
                        following.add(extension)
        spaces.update(following)
        frontier = following
    return vectors, spaces


def main():
    people = frozenset(range(7))
    minimal = tuple(people - {j, (j + 1) % 7} for j in range(7))
    assert len(set(minimal)) == 7
    assert all(not (a < b) for a in minimal for b in minimal)
    assert all(any(i in a for a in minimal) for i in people)
    witnesses = []
    for size in range(2, 7):
        for raw in combinations(range(7), size):
            block = frozenset(raw)
            pair = next(((i, j) for i, a in enumerate(minimal)
                         for j, b in enumerate(minimal)
                         if set() < (a & block) < (b & block)), None)
            assert pair is not None, raw
            i, j = pair
            witnesses.append({"block": sorted(block), "minimal_indices": [i, j],
                              "smaller": sorted(minimal[i] & block),
                              "larger": sorted(minimal[j] & block)})
    assert len(witnesses) == 119
    bad = {tuple(w["block"]) for w in witnesses}
    count = 0
    survivors = []
    for part in partitions(list(range(7))):
        count += 1
        canonical = tuple(sorted(tuple(sorted(b)) for b in part))
        if not any(b in bad for b in canonical):
            survivors.append(canonical)
    assert count == 877
    assert set(survivors) == {tuple((i,) for i in range(7)),
                              (tuple(range(7)),)}

    # Check all local linear coset experiments through three coordinates.
    local_tests = 0
    subspace_counts = []
    for m in range(1, 4):
        vectors, spaces = all_subspaces(m)
        subspace_counts.append(len(spaces))
        for space in spaces:
            for p in vectors:
                plus = {tuple((a + b) % 3 for a, b in zip(p, v)) for v in space}
                minus = {tuple((-a + b) % 3 for a, b in zip(p, v)) for v in space}
                equal = plus == minus
                disjoint = not (plus & minus)
                assert equal != disjoint
                assert equal == (p in space)
                # Three secret symbols give one equal or three disjoint cosets.
                cosets = [{tuple((c * a + b) % 3 for a, b in zip(p, v))
                           for v in space} for c in range(3)]
                assert all(cosets[i] == cosets[j] if p in space
                           else not cosets[i] & cosets[j]
                           for i in range(3) for j in range(i))
                local_tests += 1
    assert subspace_counts == [2, 6, 28]

    # Character projectors modulo three for every elementary abelian 2-group
    # of rank at most seven. Orthogonality is checked without floating point.
    projector_tests = 0
    for rank in range(8):
        order = 1 << rank
        inverse = pow(order % 3, -1, 3)
        for a in range(order):
            for b in range(order):
                value = inverse * sum((-1 if ((a ^ b) & t).bit_count() % 2 else 1)
                                      for t in range(order)) % 3
                assert value == (a == b)
                projector_tests += 1

    result = {"status": "all finite checks passed",
              "proper_nonsingleton_blocks": len(witnesses),
              "set_partitions": count,
              "surviving_partitions": survivors,
              "subspace_counts_F3_dimensions_1_2_3": subspace_counts,
              "local_coset_tests": local_tests,
              "character_projector_tests": projector_tests,
              "block_witnesses": witnesses,
              "scope": "Finite lemmas only; arbitrary finite groups are covered by the written proof."}
    target = Path(__file__).with_name("binary_ternary_checks.json")
    target.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in result.items() if k != "block_witnesses"}, indent=2))


if __name__ == "__main__":
    main()
