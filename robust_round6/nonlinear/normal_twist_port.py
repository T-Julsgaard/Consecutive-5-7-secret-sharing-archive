"""Exact test of the one-block point-pool simulation of a twisted D8 share."""
from itertools import permutations, combinations
from pathlib import Path
import json
from normal_local_ports import rank, add


def main():
    group = tuple(permutations(range(4)))
    number = {g: i for i, g in enumerate(group)}
    identity = number[(0, 1, 2, 3)]
    table = [[number[tuple(g[h[x]] for x in range(4))]
              for h in group] for g in group]
    parity = [sum(g[i] > g[j] for i in range(4) for j in range(i + 1, 4)) % 2
              for g in group]
    partitions = [frozenset((frozenset((0, 1)), frozenset((2, 3)))),
                  frozenset((frozenset((0, 2)), frozenset((1, 3)))),
                  frozenset((frozenset((0, 3)), frozenset((1, 2))))]
    action = [tuple(partitions.index(frozenset(
        frozenset(g[x] for x in pair) for pair in p)) for p in partitions)
        for g in group]
    stabilizers = [set(i for i, g in enumerate(group) if g[x] == x)
                   for x in range(4)]
    stabilizers += [set(i for i in range(24) if action[i][x] == x)
                    for x in range(3)]
    rows = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (1, 1, 1, 0),
            (1, 1, 0, 0), (1, 0, 1, 0), (0, 1, 1, 0)]
    v, z = (1, 2, 3, 0), (0, 0, 0, 1)
    d8 = stabilizers[4]
    odd_involutions = [i for i in d8 if parity[i] and table[i][i] == identity]
    nonregular = {identity, *odd_involutions,
                  table[odd_involutions[0]][odd_involutions[1]]}
    generator = next(i for i in d8 if parity[i] and all(group[i][x] != x for x in range(4)))
    cyclic = {identity}
    current = identity
    for _ in range(3):
        current = table[current][generator]
        cyclic.add(current)
    assert len(cyclic) == len(nonregular) == 4
    pools = [(), (0,), (1,), (2,), (3,), (0, 1), (2, 3)]
    checks = 0
    opposite_failures = []
    character_checks = 0
    for epsilon, kernel in ((0, nonregular), (1, cyclic)):
        phi = {i: int(i not in kernel) for i in d8}
        for point in range(4):
            remaining = d8 & stabilizers[point]
            assert len(remaining) == 2
            assert all(phi[g] == epsilon * parity[g] for g in remaining)
            character_checks += 1
        for pool in pools + [(0, 2)]:
            q = rows[pool[0]] if pool else rows[0]
            twisted_rows = [rows[4], add(add(q, v if epsilon else (0, 0, 0, 0)), z)]
            found_failure = False
            for point_mask in range(1 << len(pool)):
                selected = [pool[i] for i in range(len(pool)) if point_mask >> i & 1]
                for partition_mask in range(8):
                    selected_full = selected + [4 + i for i in range(3) if partition_mask >> i & 1]
                    local_h = set(range(24))
                    observed = []
                    for i in selected_full:
                        local_h.intersection_update(stabilizers[i])
                        observed.append(rows[i])
                    for include_twist in (False, True):
                        allowed = {(parity[g], bit) for g in local_h for bit in (0, 1)
                                   if not include_twist or g in d8 and phi[g] == bit}
                        constraints = [(a, b) for a in (0, 1) for b in (0, 1)
                                       if all((a * tau + b * bit) % 2 == 0 for tau, bit in allowed)]
                        expected_rows = [add(v if a else (0, 0, 0, 0),
                                             z if b else (0, 0, 0, 0))
                                         for a, b in constraints]
                        actual_rows = observed + (twisted_rows if include_twist else [])
                        information_dimension = rank(actual_rows) + 2 - rank(actual_rows + [v, z])
                        agrees = (information_dimension == rank(expected_rows)
                                  and rank(actual_rows + expected_rows) == rank(actual_rows))
                        if pool == (0, 2):
                            if not agrees and not found_failure:
                                opposite_failures.append({
                                    "epsilon": epsilon,
                                    "selected_point_labels": selected,
                                    "selected_partition_labels": [i for i in range(3) if partition_mask >> i & 1],
                                    "include_twist": include_twist,
                                    "group_observed_parity_forms": constraints,
                                    "linear_information_dimension": information_dimension,
                                })
                                found_failure = True
                        else:
                            assert agrees, (epsilon, pool, selected_full, include_twist)
                            checks += 1
            if pool == (0, 2):
                assert found_failure
    result = {
        "status": "PASS",
        "point_stabilizer_character_checks": character_checks,
        "one_block_point_pool_simulation_checks": checks,
        "opposite_block_formula_counterexamples": opposite_failures,
        "scope": "The formula works for no point or any point-label pool in one p0 block; opposite-block pool remains unresolved",
    }
    independent_triples = [c for c in combinations(range(7), 3)
                           if not any(i in c and (i + 1) % 7 in c for i in range(7))]
    assert len(independent_triples) == 7
    placement_checks = 0
    for triple in independent_triples:
        ordinary = set(range(7)) - set(triple)
        assert sum(i in ordinary and (i + 1) % 7 in ordinary for i in range(7)) == 1
        for twisted in triple:
            auth_types = []
            for i in range(7):
                a = set(range(7)) - {i, (i + 1) % 7}
                auth_types.append((len(a & set(triple)), len(a & ordinary)))
            assert auth_types.count((2, 3)) == 6
            assert auth_types.count((3, 2)) == 1
            placement_checks += 1
    result["independent_special_triples"] = len(independent_triples)
    result["distinguished_twisted_placement_checks"] = placement_checks
    Path(__file__).with_name("normal_twist_port_checks.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
