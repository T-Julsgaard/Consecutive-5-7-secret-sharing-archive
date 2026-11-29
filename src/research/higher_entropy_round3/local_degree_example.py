"""Exact local counterexample to forced exceptional-marginal uniformity.

This is a distribution on FOUR share symbols only, not a cyclic secret-sharing
scheme and not a full extension of the eight-variable endpoint entropy vector.
All calculations are integer or rational; entropy is exact because the only
positive probabilities are powers of two.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
import json


def main():
    alph = range(8)
    fs = [(1,1,-1,-1,0,0,0,0)] + [(1,1,1,1,-1,-1,-1,-1)]*3
    weights = {}
    for word in product(alph, repeat=4):
        coefficient = 1
        for i in range(4):
            coefficient *= fs[i][word[i]]
        weights[word] = 1 + coefficient
    assert sum(weights.values()) == 4096
    histogram = Counter(weights.values())
    assert histogram == {0:1024, 1:2048, 2:1024}
    for indices in combinations(range(4), 3):
        projection = Counter()
        for word, weight in weights.items():
            projection[tuple(word[i] for i in indices)] += weight
        assert len(projection) == 512 and set(projection.values()) == {8}
    # H = 12 - sum D log2(D)/4096; D is zero, one, or two.
    entropy_bits = Fraction(12) - Fraction(2*histogram[2],4096)
    assert entropy_bits == Fraction(23,2)
    mixtures = Counter()
    for varying in range(4):
        fixed_indices = [i for i in range(4) if i != varying]
        for fixed in product(alph, repeat=3):
            words = []
            for symbol in alph:
                word = [None]*4
                for i, value in zip(fixed_indices,fixed):
                    word[i] = value
                word[varying] = symbol
                words.append(tuple(word))
            row = [weights[word] for word in words]
            assert sum(row) == 8
            doubled = [i for i,w in enumerate(row) if w == 2]
            single = [i for i,w in enumerate(row) if w == 1]
            half = len(single)//2
            left, right = set(doubled+single[:half]), set(doubled+single[half:])
            assert len(left) == len(right) == 4
            for value, weight in enumerate(row):
                assert Fraction(weight,8) == Fraction(int(value in left)+int(value in right),8)
            mixtures[len(left & right)] += 1
    result = {
        'scope':'Four-symbol local marginal only; no full scheme claimed',
        'alphabet':8, 'normalizing_integer':4096,
        'weight_histogram':dict(histogram),
        'support_size':sum(v for w,v in histogram.items() if w),
        'entropy_bits':str(entropy_bits),
        'entropy_normalized_by_two_bit_secret':str(entropy_bits/2),
        'triple_projections_uniform':True,
        'all_2048_coordinate_conditionals_are_equal_mixtures_of_uniform_four_sets':True,
        'intersection_size_histogram':dict(mixtures),
        'endpoint_fiber_degree_histogram':{str(4*w):v for w,v in histogram.items()},
    }
    out = Path(__file__).with_suffix('.json')
    out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
