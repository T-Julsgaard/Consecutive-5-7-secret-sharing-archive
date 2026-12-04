"""Standard path-and-square covers matching c(5,8)=c(6,10)=7/4.

The graph technique is prior ladder/prism methodology. Original cyclic
access is checked separately and its parameter range is explicit.
"""
import argparse
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from linalg import dual_scheme
from verify_scheme import validate


def cover(j):
    assert j >= 2
    m, n = j+1, 2*j+2
    blocks = [({t}, {(t-j) % n, (t+j) % n}) for t in range(n)]
    blocks += [({t, (t+j+m) % n}, {(t+j) % n, (t+m) % n})
               for t in range(m) for _ in range(2)]
    edges = {(u, v) for u in range(n) for v in range(u+1, n)
             if v-u in (j, m, n-j)}
    incidence = {e: [] for e in edges}
    load = [0]*n
    for b, (a, c) in enumerate(blocks):
        assert not a & c
        for u in a:
            for v in c:
                e = tuple(sorted((u, v)))
                assert e in edges
                incidence[e].append(b)
        for u in a | c:
            load[u] += 1
    assert load == [7]*n and len(blocks) == 2*n
    assert all(len(set(v)) == 4 for v in incidence.values())
    return blocks, edges


def graph_scheme(j, p):
    blocks, edges = cover(j)
    n = 2*j+2
    assert p > len(blocks) and all(p % q for q in range(2, int(p**0.5)+1))
    shares = [[] for _ in range(n)]
    for b, (a, c) in enumerate(blocks):
        for u in a | c:
            shares[u].append(([pow(b, q, p) for q in range(4)] if u in c else [0]*4)
                             + [int(q == b) for q in range(len(blocks))])
    return {'name': f'Standard ladder cover for cyclic dual ({j+2},{n})',
            'field': p, 'secret_dim': 4, 'random_dim': 2*n, 'shares': shares,
            'minimal_authorized': [(1 << u) | (1 << v) for u, v in sorted(edges)]}


def cyclic_scheme(j, p):
    # The cyclic graph-duality condition becomes j<5 in this family.
    assert 2 <= j <= 4
    n, k = 2*j+2, j+2
    scheme = dual_scheme(graph_scheme(j, p))
    expected = sorted(sum(1 << ((i+t) % n) for t in range(k)) for i in range(n))
    assert sorted(scheme['minimal_authorized']) == expected
    assert scheme['random_dim'] == 5*n-4
    scheme['name'] = f'Optimal cyclic ({k},{n}) scheme from path and square cover'
    return scheme


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--export', action='store_true')
    args = parser.parse_args()
    reports = []
    for j, p in ((3, 17), (4, 23)):
        graph, scheme = graph_scheme(j, p), cyclic_scheme(j, p)
        tests = [validate(graph), validate(scheme)]
        n, k = 2*j+2, j+2
        assert all(r['valid'] and r['ratio'] == '7/4' and r['share_ranks'] == [7]*n
                   for r in tests)
        path = Path(__file__).resolve().parents[1]/'constructions'/f'cyclic_{k}_{n}_7_4.json'
        if args.export:
            path.write_text(json.dumps(scheme, indent=2)+'\n', encoding='utf-8')
        else:
            assert json.loads(path.read_text(encoding='utf-8')) == scheme
        reports.append({'k': k, 'n': n, 'ratio': '7/4', 'field': p,
                        'secret_dim': 4, 'share_dimension': 7,
                        'original_random_dim': 5*n-4,
                        'graph_and_original_coalitions': sum(r['coalitions_checked'] for r in tests)})
    for j in range(2, 51):
        cover(j)  # Graph covers only; this is not an all-j cyclic upper bound.
    for j in (5, 6):
        try:
            cyclic_scheme(j, 31)
        except AssertionError:
            pass
        else:
            raise AssertionError('Excluded cyclic parameter accepted')
        n = 2*j+2
        triple = (0, j-1, 2*j-2)
        assert not any(j <= (v-u) % n <= j+2 for u in triple for v in triple if u != v)
        assert not any(all((u-t) % n < j for u in triple) for t in range(n))
    print(json.dumps({'schemes': reports, 'graph_cover_sizes': 49,
                      'rejected_cyclic_boundaries': 2}, indent=2))


if __name__ == '__main__':
    main()
