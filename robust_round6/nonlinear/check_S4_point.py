"""Independent, exact local checks for the S4-product point-secret obstruction.

The unbounded direct-power theorem is proved in the companion note.  This
standard-library implementation enumerates every subgroup of S4, all normal
subgroups of those groups, and the finite low-index cases used in that proof.
It neither searches a restricted list of S4^m subgroups nor extrapolates a
theorem from testing a few direct powers.
"""
from itertools import permutations, combinations
from collections import Counter
from pathlib import Path
import json


def main():
    elements = tuple(permutations(range(4)))
    number = {g: i for i, g in enumerate(elements)}
    identity = number[tuple(range(4))]
    mul = [[number[tuple(g[h[x]] for x in range(4))]
            for h in elements] for g in elements]
    inverse = [next(j for j in range(24)
                    if mul[i][j] == identity and mul[j][i] == identity)
               for i in range(24)]

    def close(generators):
        found = {identity}
        frontier = [identity]
        generators = tuple(generators)
        while frontier:
            old = frontier.pop()
            for generator in generators:
                new = mul[old][generator]
                if new not in found:
                    found.add(new)
                    frontier.append(new)
        return frozenset(found)

    # Breadth first adjoining an arbitrary new group element reaches every
    # subgroup: any proper generated subgroup has a missing generator.
    subgroups = {frozenset({identity})}
    frontier = list(subgroups)
    while frontier:
        subgroup = frontier.pop()
        for generator in range(24):
            if generator not in subgroup:
                larger = close((*subgroup, generator))
                if larger not in subgroups:
                    subgroups.add(larger)
                    frontier.append(larger)
    subgroups = sorted(subgroups, key=lambda h: (len(h), tuple(sorted(h))))
    assert len(subgroups) == 30
    assert Counter(map(len, subgroups)) == {
        1: 1, 2: 9, 3: 4, 4: 7, 6: 4, 8: 3, 12: 1, 24: 1}

    full = frozenset(range(24))
    secret_stabilizer = frozenset(i for i, g in enumerate(elements) if g[0] == 0)
    translations = frozenset(i for i, g in enumerate(elements)
                            if i == identity or
                            (all(g[x] != x for x in range(4)) and
                             mul[i][i] == identity))
    assert len(translations) == 4

    def normal(n, l):
        return n <= l and all(mul[mul[g][x]][inverse[g]] in n
                              for g in l for x in n)

    def transitive(h):
        return {elements[g][0] for g in h} == set(range(4))

    def independent(h):
        # For uniform cosets, independence is KH=G.
        return {mul[k][g] for k in secret_stabilizer for g in h} == set(full)

    assert all(transitive(h) == independent(h) for h in subgroups)
    transitive_subgroups = [h for h in subgroups if transitive(h)]
    assert Counter(map(len, transitive_subgroups)) == {
        4: 4, 8: 3, 12: 1, 24: 1}
    normal_full = [n for n in subgroups if normal(n, full)]
    assert sorted(map(len, normal_full)) == [1, 4, 12, 24]
    order_six = [h for h in subgroups if len(h) == 6]
    for h in order_six:
        assert any(all(elements[g][x] == x for g in h) for x in range(4))
        assert {g for g in full if all(mul[g][x] == mul[x][g] for x in h)} == {identity}
    transitive_elementary_abelian = [
        h for h in transitive_subgroups
        if all(mul[g][g] == identity for g in h)
        and all(mul[g][x] == mul[x][g] for g in h for x in h)]
    assert transitive_elementary_abelian == [translations]
    # No homomorphism S4 -> C3: all commutators generate A4, and its
    # abelianization has order two. Products inherit this obstruction.
    commutators = [mul[mul[mul[x][y]][inverse[x]]][inverse[y]]
                   for x in full for y in full]
    derived = close(commutators)
    assert len(derived) == 12

    # Goursat's index is [S4:L] [R:M] [L:N]. Every integer [R:M]
    # compatible with the numerical cap is tested; the sole exceptional
    # case (L=A4, quotient C3, M=R) is impossible for R=S4^n.
    local_cases = []
    impossible_c3 = 0
    for l in transitive_subgroups:
        for n in subgroups:
            if not normal(n, l):
                continue
            quotient_order = len(l) // len(n)
            base_index = (24 // len(l)) * quotient_order
            for other_index in range(1, 10 // base_index + 1):
                total_index = base_index * other_index
                if total_index > 9:
                    continue
                if len(l) == 12 and quotient_order == 3:
                    assert other_index == 1
                    impossible_c3 += 1
                    continue
                relevant = not translations <= n
                if relevant:
                    assert total_index == 6
                    assert other_index == 1
                    assert len(n & translations) == 2
                    nonidentity = next(x for x in n & translations if x != identity)
                    assert nonidentity not in secret_stabilizer
                    assert all(elements[nonidentity][x] != x for x in range(4))
                local_cases.append({
                    "projection_order": len(l),
                    "kernel_order": len(n),
                    "quotient_order": quotient_order,
                    "other_projection_index": other_index,
                    "share_index": total_index,
                    "fails_to_contain_first_V4": relevant,
                    "V4_intersection_order": len(n & translations),
                })
    assert impossible_c3 == 1
    exceptional = [case for case in local_cases
                   if case["fails_to_contain_first_V4"]]
    # Three C4 direct products, and two non-V4 kernels in each of three D8s.
    assert len(exceptional) == 9
    assert Counter((x["projection_order"], x["kernel_order"])
                   for x in exceptional) == {(4, 4): 3, (8, 4): 6}

    # Exact combinatorics: every <=2 proposed exceptional participants have
    # a minimal authorized coalition containing <=1 of them.
    participants = set(range(7))
    authorized_minima = [participants - {i, (i + 1) % 7} for i in range(7)]
    coalition_checks = 0
    for size in range(3):
        for critical in combinations(range(7), size):
            assert any(len(set(critical) & a) <= 1 for a in authorized_minima)
            coalition_checks += 1
    # If exactly three exceptional participants could work, they must be an
    # independent three-set; this is a necessary condition, not a construction.
    surviving_triples = [c for c in combinations(range(7), 3)
                         if all(len(set(c) & a) >= 2 for a in authorized_minima)]
    assert len(surviving_triples) == 7
    assert all(not any(i in c and (i + 1) % 7 in c for i in range(7))
               for c in surviving_triples)
    # This integer identity proves the average-share upper bound <3/2:
    # 6^3 9^4 = 2^3 3^11 < 2^21 = 4^(7*3/2).
    assert 6 ** 3 * 9 ** 4 == 2 ** 3 * 3 ** 11
    assert 3 ** 11 == 177147 < 262144 == 2 ** 18
    # The only positive divisors of 24^m below 12 (for arbitrary m) have
    # prime factors 2 and 3, hence lie in this finite list.
    possible_below_twelve = [q for q in range(1, 12)
                            if all(q % p for p in (5, 7, 11))]
    assert possible_below_twelve == [1, 2, 3, 4, 6, 8, 9]

    result = {
        "scope": "Local exact checks for arbitrary direct powers S4^m; point secret only",
        "S4_subgroups": len(subgroups),
        "transitive_S4_subgroups": len(transitive_subgroups),
        "normal_S4_subgroup_orders": sorted(map(len, normal_full)),
        "S4_derived_subgroup_order": len(derived),
        "S3_images_with_fixed_point_and_trivial_centralizer": len(order_six),
        "transitive_elementary_abelian_subgroups": len(transitive_elementary_abelian),
        "low_index_Goursat_cases": len(local_cases),
        "excluded_A4_to_C3_full_rest_case": impossible_c3,
        "exceptional_cases": len(exceptional),
        "exceptional_share_indices": sorted({c["share_index"] for c in exceptional}),
        "small_critical_set_coalition_checks": coalition_checks,
        "permitted_critical_triples": [list(c) for c in surviving_triples],
        "strict_integer_comparison": {"left_3_power_11": 3 ** 11,
                                       "right_2_power_18": 2 ** 18},
        "local_cases": local_cases,
        "status": "PASS",
    }
    target = Path(__file__).with_name("S4_point_checks.json")
    target.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in result.items() if k != "local_cases"}, indent=2))


if __name__ == "__main__":
    main()
