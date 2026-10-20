"""Match the existing c(6,9)>=7/4 certificate with an explicit construction."""
import argparse
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from linalg import dual_scheme
from verify_scheme import validate


def construct():
    n, p, d = 9, 17, 4
    blocks = [('bipartite', {t, (t+2) % n},
               {(t-1) % n, (t+1) % n, (t+3) % n}) for t in range(n)]
    blocks += [('triangle', {t, t+3, t+6}, set())
               for t in range(3) for _ in range(2)]
    assert len(blocks) == 15
    edges = {(u, v) for u in range(n) for v in range(u+1, n)
             if v-u in (1, 3, 6, 8)}
    incidence = {edge: [] for edge in edges}
    shares = [[] for _ in range(n)]
    for t, (kind, a, b) in enumerate(blocks):
        block_edges = ({tuple(sorted((u, v))) for u in a for v in b}
                       if kind == 'bipartite' else
                       {(u, v) for u in a for v in a if u < v})
        assert block_edges <= edges
        for edge in block_edges:
            incidence[edge].append(t)
        for u in a | b:
            coefficient = sorted(a).index(u)+1 if kind == 'triangle' else int(u in b)
            # y_t = S_0+t*S_1+t^2*S_2+t^3*S_3, and one fresh mask per block.
            shares[u].append([coefficient*pow(t, q, p) % p for q in range(d)]
                             + [int(q == t) for q in range(15)])
    assert all(len(set(v)) == 4 for v in incidence.values())
    assert all(len(v) == 7 for v in shares)
    graph = {'name': 'K23 and triangle cover of C9(1,3)', 'field': p,
             'secret_dim': d, 'random_dim': 15, 'shares': shares,
             'minimal_authorized': [(1 << u) | (1 << v) for u, v in sorted(edges)]}
    code_dual = dual_scheme(graph)
    # Multiplication by 2 sends the original cyclic dual's differences
    # {3,4,5,6} to {6,8,1,3}; give original vertex i the block at 2i.
    scheme = dict(code_dual)
    scheme['shares'] = [code_dual['shares'][2*i % n] for i in range(n)]
    scheme['minimal_authorized'] = sorted(
        sum(1 << (5*u % n) for u in range(n) if a >> u & 1)
        for a in code_dual['minimal_authorized'])
    expected = sorted(sum(1 << ((i+t) % n) for t in range(6)) for i in range(n))
    assert scheme['minimal_authorized'] == expected
    assert scheme['random_dim'] == 44
    scheme['name'] = 'Optimal cyclic (6,9) scheme from K23 and triangle cover'
    return graph, scheme


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--export', action='store_true')
    args = parser.parse_args()
    graph, scheme = construct()
    reports = [validate(graph), validate(scheme)]
    assert all(r['valid'] and r['ratio'] == '7/4' and r['share_ranks'] == [7]*9
               for r in reports)
    path = Path(__file__).resolve().parents[1]/'constructions/cyclic_6_9_7_4.json'
    if args.export:
        path.write_text(json.dumps(scheme, indent=2)+'\n', encoding='utf-8')
    else:
        assert json.loads(path.read_text(encoding='utf-8')) == scheme
    print(json.dumps({'k': 6, 'n': 9, 'ratio': '7/4', 'field': 17,
                      'secret_dim': 4, 'share_dimensions': [7]*9,
                      'original_random_dim': 44,
                      'graph_and_original_coalitions': 1024}, indent=2))


if __name__ == '__main__':
    main()
