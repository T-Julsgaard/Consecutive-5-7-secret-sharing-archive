"""A complete-bipartite cover giving c(j+3,2j+3) <= 2 for 2 <= j <= 5.

The cover construction and orthogonal-code duality are standard methods.
This file specializes them and checks the resulting original access law.
"""
import argparse
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from linalg import dual_scheme
from verify_scheme import validate


def graph_scheme(j, p=17):
    assert j >= 2
    n = 2*j+3
    assert p > n and all(p % q for q in range(2, int(p**0.5)+1))
    blocks = [({t, (t-2) % n}, {(t+j) % n, (t+j+1) % n})
              for t in range(n)]
    edges = {(u, v) for u in range(n) for v in range(u+1, n)
             if j <= (v-u) % n <= j+3}
    incidence = {e: [] for e in edges}
    shares = [[] for _ in range(n)]
    for t, (a, b) in enumerate(blocks):
        assert not a & b and len(a) == len(b) == 2
        for u in a:
            for v in b:
                edge = tuple(sorted((u, v)))
                assert edge in edges
                incidence[edge].append(t)
        for u in a | b:
            # y_t = S_0 + t S_1; each block uses its own random mask.
            shares[u].append(([1, t] if u in b else [0, 0])
                             + [int(q == t) for q in range(n)])
    assert all(len(v) == 2 and len(set(v)) == 2 for v in incidence.values())
    assert all(len(block) == 4 for block in shares)
    return {'name': f'C4 cover for dual graph of cyclic ({j+3},{n})',
            'field': p, 'secret_dim': 2, 'random_dim': n, 'shares': shares,
            'minimal_authorized': [(1 << u) | (1 << v) for u, v in sorted(edges)]}


def cyclic_scheme(j, p=17):
    # Beyond j=5 the dual of the original cyclic rule has additional
    # minimal authorized sets of size >=3; the graph cover does not suffice.
    assert 2 <= j <= 5
    result = dual_scheme(graph_scheme(j, p))
    n, k = 2*j+3, j+3
    expected = sorted({sum(1 << ((i+t) % n) for t in range(k)) for i in range(n)})
    assert sorted(result['minimal_authorized']) == expected
    assert result['secret_dim'] == 2 and all(len(b) == 4 for b in result['shares'])
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--export', action='store_true')
    args = parser.parse_args()
    results = []
    for j in (3, 4, 5):
        graph = graph_scheme(j)
        scheme = cyclic_scheme(j)
        reports = [validate(graph), validate(scheme)]
        assert all(r['valid'] and r['ratio'] == '2' for r in reports)
        assert all(r['share_ranks'] == [4]*(2*j+3) for r in reports)
        results.append({'k': j+3, 'n': 2*j+3, 'ratio': '2', 'field': 17,
                        'graph_and_original_coalitions': sum(r['coalitions_checked'] for r in reports)})
        if args.export:
            path = Path(__file__).resolve().parents[1]/'constructions'/f'cyclic_{j+3}_{2*j+3}_2.json'
            path.write_text(json.dumps(scheme, indent=2)+'\n', encoding='utf-8')
        else:
            path = Path(__file__).resolve().parents[1]/'constructions'/f'cyclic_{j+3}_{2*j+3}_2.json'
            assert json.loads(path.read_text(encoding='utf-8')) == scheme
        print(json.dumps(results[-1]), flush=True)
    # These are graph cover identities, NOT cyclic constructions beyond j=5.
    for j in range(2, 51):
        n = 2*j+3
        p = next(p for p in range(n+1, 2*n+2)
                 if all(p % q for q in range(2, int(p**0.5)+1)))
        graph_scheme(j, p)
    for j in (6, 7):
        try:
            cyclic_scheme(j, 23)
        except AssertionError:
            pass
        else:
            raise AssertionError('Excluded cyclic parameter accepted')
        n = 2*j+3
        # Three well-spaced missing vertices are contained in no j-interval,
        # although every pair is. Thus the original dual has a non-graph
        # authorized triple, absent from the C4-cover graph scheme.
        triple = (0, j-1, 2*j-2)
        missing = sum(1 << u for u in triple)
        graph = graph_scheme(j, 23)
        assert not any(missing & e == e for e in graph['minimal_authorized'])
        assert not any(all((u-i) % n < j for u in triple) for i in range(n))
    print(json.dumps({'graph_cover_parameters_checked': 49,
                      'excluded_cyclic_boundaries': 2, 'results': results}, indent=2))


if __name__ == '__main__':
    main()
