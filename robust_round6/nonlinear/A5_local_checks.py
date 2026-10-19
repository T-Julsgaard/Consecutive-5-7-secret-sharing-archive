"""Exact finite group facts for the arbitrary-power A5 obstruction."""
from itertools import permutations
from collections import Counter
from pathlib import Path
import json


def main():
    group = tuple(g for g in permutations(range(5))
                  if sum(g[i] > g[j] for i in range(5) for j in range(i + 1, 5)) % 2 == 0)
    number = {g: i for i, g in enumerate(group)}
    identity = number[(0, 1, 2, 3, 4)]
    table = [[number[tuple(g[h[x]] for x in range(5))]
              for h in group] for g in group]
    inverse = [next(j for j in range(60) if table[i][j] == identity) for i in range(60)]

    def close(generators):
        result = {identity}
        frontier = [identity]
        while frontier:
            old = frontier.pop()
            for generator in generators:
                value = table[old][generator]
                if value not in result:
                    result.add(value)
                    frontier.append(value)
        return frozenset(result)

    discovered = {frozenset({identity}): ()}
    frontier = list(discovered)
    while frontier:
        h = frontier.pop()
        generators = discovered[h]
        for g in range(60):
            if g not in h:
                larger = close(generators + (g,))
                if larger not in discovered:
                    discovered[larger] = generators + (g,)
                    frontier.append(larger)
    subgroups = list(discovered)
    assert len(subgroups) == 59
    orders = Counter(map(len, subgroups))
    assert orders == {1: 1, 2: 15, 3: 10, 4: 5, 5: 6, 6: 10, 10: 6, 12: 5, 60: 1}

    def normal(n, h):
        return n <= h and all(table[table[g][x]][inverse[g]] in n for g in h for x in n)

    full = frozenset(range(60))
    assert sorted(len(n) for n in subgroups if normal(n, full)) == [1, 60]
    order_twelve = [h for h in subgroups if len(h) == 12]
    assert all(any(all(group[g][point] == point for g in h) for point in range(5))
               for h in order_twelve)
    c5 = [h for h in subgroups if len(h) == 5]
    assert len(c5) == 6
    assert all({group[g][0] for g in h} == set(range(5)) for h in c5)
    pairs = 0
    for i, h in enumerate(c5):
        for k in c5[i + 1:]:
            assert h & k == {identity}
            pairs += 1
    local_cases = []
    for l in subgroups:
        projection_index = 60 // len(l)
        if 12 % projection_index:
            continue
        for n in subgroups:
            if not normal(n, l):
                continue
            q = len(l) // len(n)
            base = projection_index * q
            if 12 % base:
                continue
            other_index = 12 // base
            local_cases.append((len(l), len(n), q, other_index))
    # Full projection peels off. D5 cases demand index2 in the rest or
    # a C2 quotient of the full rest, both impossible since it is perfect.
    assert Counter(local_cases) == Counter({
        (60, 60, 1, 12): 1,
        (10, 10, 1, 2): 6,
        (10, 5, 2, 1): 6,
        (5, 5, 1, 1): 6,
    })
    # Exact weighted-Shannon arithmetic: q_max<=12 and q_i<=10 contradict
    # q_i*q_max>=5^3, since 120<125. Indices11,13,14 cannot divide 60^m.
    possible = [q for q in range(1, 15)
                if all(q % p for p in (7, 11, 13))]
    assert possible == [1, 2, 3, 4, 5, 6, 8, 9, 10, 12]
    assert 10 * 12 == 120 < 125 == 5 ** 3
    out = {
        "status": "PASS", "A5_order": len(group),
        "all_subgroups": len(subgroups),
        "subgroup_order_counts": dict(sorted(orders.items())),
        "normal_subgroup_orders": [1, 60],
        "index5_point_stabilizers": len(order_twelve),
        "regular_C5_subgroups": len(c5),
        "distinct_C5_trivial_intersection_checks": pairs,
        "index12_local_Goursat_cases": [list(case) for case in sorted(set(local_cases))],
        "possible_indices_below15": possible,
        "exact_small_index_comparison": "10*12=120<125=5^3",
    }
    Path(__file__).with_name("A5_local_checks.json").write_text(
        json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
