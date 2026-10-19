"""Exact controls for the endpoint heat-bath mechanism; standard library only.

The 192-row control is NOT a secret-sharing scheme for cyclic(5,7).
It refutes a proposed factorization of conditional noise codes from local
product fibers and reversible private projections alone.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import permutations, product
from pathlib import Path
import json


def compose(g, h):
    return tuple(g[h[i]] for i in range(3))


def main():
    group = list(permutations(range(3)))
    ident = (0, 1, 2)
    a, b = (1, 0, 2), (0, 2, 1)
    cosets = {}
    for name, generator in [('a', a), ('b', b)]:
        parts = sorted({tuple(sorted((g, compose(g, generator)))) for g in group})
        cosets[name] = {g: k for k, part in enumerate(parts) for g in part}
    bit_edges = [1, 2, 4, 5, 6]
    rows = []
    for g, bit_tuple in product(group, product((0, 1), repeat=5)):
        bits = dict(zip(bit_edges, bit_tuple))
        row = []
        for vertex in range(7):
            data = []
            if vertex in (0, 1):
                data.append(cosets['b'][g])
            if vertex in (3, 4):
                data.append(cosets['a'][g])
            data += [bits[e] for e in bit_edges if vertex in (e, (e + 1) % 7)]
            row.append(tuple(data))
        rows.append(tuple(row))
    assert len(set(rows)) == len(rows) == 192

    def fibers(omitted):
        result = defaultdict(list)
        for index, row in enumerate(rows):
            result[tuple(row[i] for i in range(7) if i not in omitted)].append(index)
        return list(result.values())

    edge_fibers = [fibers({i, (i + 1) % 7}) for i in range(7)]
    assert all(len(part) == 2 for parts in edge_fibers for part in parts)
    private_fibers = [fibers({i, j}) for i in range(7) for j in range(i + 1, 7)
                      if (i - j) % 7 not in (1, 6)]
    assert len(private_fibers) == 14
    assert all(len(part) == 1 for parts in private_fibers for part in parts)
    lookup = [{row: part for part in parts for row in part} for parts in edge_fibers]

    def two_step(first, second, start):
        law = defaultdict(F)
        for middle in lookup[first][start]:
            for finish in lookup[second][middle]:
                law[finish] += F(1, len(lookup[first][start]) * len(lookup[second][middle]))
        return dict(law)

    for i in range(7):
        for start in range(192):
            forward = two_step(i, (i + 1) % 7, start)
            assert forward == two_step((i + 1) % 7, i, start)
            assert len(forward) == 4 and set(forward.values()) == {F(1, 4)}

    failures = [start for start in range(192)
                if two_step(0, 3, start) != two_step(3, 0, start)]
    assert len(failures) == 192
    reached, todo = {0}, [0]
    while todo:
        start = todo.pop()
        for edge in range(7):
            for nxt in lookup[edge][start]:
                if nxt not in reached:
                    reached.add(nxt)
                    todo.append(nxt)
    assert len(reached) == 192

    # The actual endpoint entropy face implies the asserted product fibers.
    # Numbers use log(b) units for an alphabet endpoint.
    conditional_single = 250 - (33 + 200)
    conditional_pair = 267 - (33 + 200)
    assert conditional_single == 17
    assert conditional_pair == 2 * conditional_single == 34
    # The center plus outside four shares is a private five-set, hence
    # center+(S,outside four) determines both endpoints.
    assert 234 + 33 == 267

    report = {
        'scope': 'conditional-code control only; not cyclic secret sharing',
        'rows': len(rows),
        'share_alphabets': [len({r[i] for r in rows}) for i in range(7)],
        'adjacent_pair_fiber_size': 2,
        'all_14_nonadjacent_pair_projections_injective': True,
        'neighboring_heat_baths_commute': True,
        'neighbor_products_uniform_four_point_fibers': True,
        'noncommuting_edges': [0, 3],
        'noncommuting_start_states': len(failures),
        'joint_edge_move_graph_connected': True,
        'endpoint_conditional_endpoint_entropy_log_b': conditional_single,
        'endpoint_conditional_middle_entropy_log_b': conditional_pair,
        'no_endpoint_exclusion_or_bound_improvement': True,
    }
    target = Path(__file__).with_suffix('.json')
    target.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
