"""Independent exact checker; does not import construction-side linear algebra."""
from fractions import Fraction
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from verify_scheme import rank


def main():
    root = Path(__file__).resolve().parents[1]
    scheme = json.loads((root / 'graph/baseline_graph_13_8.json').read_text())
    cert = json.loads(Path(__file__).with_name('joint_compression_certificate.json').read_text())
    p, d, width = cert['field'], cert['secret_dim'], cert['ambient_dim']
    assert (p, d, width) == (23, 8, 29)
    u = scheme['shares']
    secret = [[int(i == j) for i in range(width)] for j in range(d)]
    assert [rank(block, p) for block in u] == [13] * 7
    assert sum(map(len, u)) == cert['total_share_rank_before'] == 91
    assert Fraction(cert['prior_linear_lower_bound']) == Fraction(8, 5)
    lower = Fraction(cert['prior_linear_lower_bound']) * 7 * d
    ceiling = -(-lower.numerator // lower.denominator)
    assert ceiling == cert['integral_total_share_rank_lower_bound'] == 90
    annihilators = {}
    for entry in cert['adjacent_annihilators']:
        i, j = entry['edge']; basis = entry['basis']
        assert j == (i + 1) % 7 and i not in annihilators
        assert len(basis) == rank(basis, p) == 8
        assert all(len(row) == width for row in basis)
        assert rank(u[i] + u[j], p) == 21
        assert rank(u[i] + u[j] + secret, p) == width
        assert all(sum(a * b for a, b in zip(v, row)) % p == 0
                   for v in basis for row in u[i] + u[j])
        annihilators[i] = basis
    assert set(annihilators) == set(range(7))
    dimensions = []
    for missing in range(7):
        rows = [v for i, basis in annihilators.items()
                if missing not in (i, (i + 1) % 7) for v in basis]
        dimensions.append(width - rank(rows, p))
    assert dimensions == [0] * 7
    local = [[] for _ in range(7)]; checked = set()
    for entry in cert['distance3_reconstruction']:
        i, j = entry['edge']; c = entry['coefficients']
        assert j == (i + 3) % 7 and i not in checked
        checked.add(i)
        rows = u[i] + u[j]
        assert rank(rows, p) == 26
        assert len(c) == d and all(len(v) == 26 for v in c)
        for target, coefs in zip(secret, c):
            assert all(sum(coefs[k] * rows[k][col] for k in range(26)) % p == target[col]
                       for col in range(width))
            local[i].append(coefs[:13]); local[j].append(coefs[13:])
    assert checked == set(range(7))
    assert [rank(rows, p) for rows in local] == [13] * 7
    print('PASS: seven five-pair intersections are zero; local projection spans are full; '
          'all exact prerequisites for the combined compression theorem hold.')


if __name__ == '__main__': main()

