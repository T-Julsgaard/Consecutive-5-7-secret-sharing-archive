"""Literal coalition checks and actual linear controls for the j=3 theorem."""
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from verify_scheme import validate
from linalg import dual_scheme


def authorized(coalition, k, n):
    return any(all((i+t) % n in coalition for t in range(k)) for i in range(n))


def path_rule(a):
    # Ten retained participants; eight minimal sets omit an internal triple.
    return any(all(a >> q & 1 for q in range(10) if q not in range(i, i+3))
               for i in range(8))


def verify_transfer(n):
    public = set(range(10, n))
    return all(authorized(public | {i for i in range(10) if a >> i & 1}, n-3, n)
               == path_rule(a) for a in range(1024))


def star_control(k, n, p=17):
    # Standard star cover construction, with a [n,2] outer evaluation code.
    # Its dual is checked directly against cyclic consecutive recovery.
    j = n-k
    neighbors = [[q for q in range(n) if q != i and j <= (q-i) % n <= k]
                 for i in range(n)]
    shares = []
    for i in range(n):
        rows = [[0, 0]+[int(q == i) for q in range(n)]]
        rows += [[1, center+1]+[int(q == center) for q in range(n)]
                 for center in neighbors[i]]
        shares.append(rows)
    graph = {'name': f'Standard star cover control for dual of cyclic ({k},{n})',
             'field': p, 'secret_dim': 2, 'random_dim': n, 'shares': shares,
             'minimal_authorized': [(1 << i) | (1 << q) for i in range(n)
                                    for q in neighbors[i] if i < q]}
    assert validate(graph)['valid']
    scheme = dual_scheme(graph)
    expected = sorted({sum(1 << ((i+t) % n) for t in range(k)) for i in range(n)})
    assert sorted(scheme['minimal_authorized']) == expected
    result = validate(scheme)
    assert result['valid']
    return {'k': k, 'n': n, 'field': p, 'ratio': result['ratio'],
            'coalitions_checked': result['coalitions_checked'],
            'status': 'standard prior upper bound reproduced; not a new construction'}


def main():
    # Full-size proof: the external gap n-9 is >=3 iff n>=12. Thus a missing
    # set contained in three cyclic positions cannot straddle the path ends.
    sizes = list(range(12, 31))
    assert all(verify_transfer(n) for n in sizes)
    assert not verify_transfer(10) and not verify_transfer(11)
    controls = [star_control(4, 7), star_control(5, 8)]
    assert [r['ratio'] for r in controls] == ['3/2', '2']
    print(json.dumps({'transfer_sizes': sizes, 'coalitions_checked': 1024*len(sizes),
                      'excluded_boundary_controls': 2,
                      'all_size_proof': 'external gap n-9 >= 3',
                      'actual_linear_controls': controls}, indent=2))


if __name__ == '__main__':
    main()
