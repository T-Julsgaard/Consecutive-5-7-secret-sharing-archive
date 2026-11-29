import itertools
import unittest
from linalg import dual_scheme, nullspace, rref
from verify_scheme import rank, validate


def exhaustive_information(scheme, coalition):
    p, d, r = scheme['field'], scheme['secret_dim'], scheme['random_dim']
    distributions = []
    for secret in itertools.product(range(p), repeat=d):
        histogram = {}
        for randomness in itertools.product(range(p), repeat=r):
            v = secret + randomness
            observed = tuple(sum(a * b for a, b in zip(row, v)) % p
                             for i, block in enumerate(scheme['shares'])
                             if coalition & (1 << i) for row in block)
            histogram[observed] = histogram.get(observed, 0) + 1
        distributions.append(histogram)
    if all(hist == distributions[0] for hist in distributions):
        return 0
    seen = set()
    for hist in distributions:
        if seen.intersection(hist):
            return -1
        seen.update(hist)
    return d


class CoreTests(unittest.TestCase):
    def setUp(self):
        self.shamir = dict(name='2-of-3 Shamir', field=5, secret_dim=1, random_dim=1,
                           shares=[[[1, 1]], [[1, 2]], [[1, 3]]],
                           minimal_authorized=[3, 5, 6])

    def test_rank_matches_exhaustive_rowspan(self):
        for bits in itertools.product(range(2), repeat=6):
            rows = [list(bits[:3]), list(bits[3:])]
            span = {tuple((a * x + b * y) % 2 for x, y in zip(*rows))
                    for a in range(2) for b in range(2)}
            self.assertEqual(1 << rank(rows, 2), len(span))

    def test_valid_and_exhaustive_distribution(self):
        result = validate(self.shamir)
        self.assertTrue(result['valid'])
        for coalition, leakage in enumerate(result['leakage_profile']):
            self.assertEqual(leakage, exhaustive_information(self.shamir, coalition))

    def test_invalid_privacy(self):
        self.shamir['shares'][0] = [[1, 0]]
        self.assertFalse(validate(self.shamir)['valid'])

    def test_invalid_reconstruction(self):
        self.shamir['shares'][1] = [[1, 1]]
        self.assertFalse(validate(self.shamir)['valid'])

    def test_vector_partial_leakage(self):
        bad = dict(field=2, secret_dim=2, random_dim=0,
                   shares=[[[1, 0]], [[0, 1]]], minimal_authorized=[3])
        result = validate(bad)
        self.assertFalse(result['valid'])
        self.assertEqual(result['leakage_profile'], [0, 1, 1, 2])

    def test_duality_and_double_dual(self):
        dual = dual_scheme(self.shamir)
        self.assertTrue(validate(dual)['valid'])
        twice = dual_scheme(dual)
        self.assertEqual(twice['minimal_authorized'], self.shamir['minimal_authorized'])
        self.assertTrue(validate(twice)['valid'])

    def test_nullspace(self):
        rows = [[1, 2, 3], [2, 4, 1]]
        for vector in nullspace(rows, 5):
            self.assertTrue(all(sum(a * b for a, b in zip(row, vector)) % 5 == 0 for row in rows))

    def test_access_structure_independent_forms(self):
        full = 127
        minima = [full ^ ((1 << i) | (1 << ((i + 1) % 7))) for i in range(7)]
        for coalition in range(128):
            consecutive = any(all(coalition & (1 << ((i + j) % 7)) for j in range(5)) for i in range(7))
            self.assertEqual(consecutive, any(coalition & b == b for b in minima))
            dual_auth = not any((full ^ coalition) & b == b for b in minima)
            graph_auth = any(coalition & (1 << i) and coalition & (1 << j)
                             for i in range(7) for j in range(i + 1, 7)
                             if (j - i) % 7 not in [1, 6])
            self.assertEqual(dual_auth, graph_auth)


if __name__ == '__main__':
    unittest.main()

