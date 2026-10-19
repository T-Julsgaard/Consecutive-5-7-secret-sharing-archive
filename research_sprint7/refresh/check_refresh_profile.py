"""Independent exact checker of a full shared-fresh-secret entropy profile.

No numerical optimizer, generator, or Horn/functional-closure routine is
imported. Passing certifies only the explicitly tested finite relaxation.
"""
from fractions import Fraction
from itertools import combinations
from math import lcm
from pathlib import Path
import argparse
import json


REPS = (1, 3, 5, 7, 9, 11, 15, 19, 21, 23, 27, 31, 43, 47, 55, 63, 127)
NUMERATORS = (50, 100, 100, 150, 100, 150, 200, 150, 150, 200, 200, 250, 192, 234, 234, 267, 267)


def is_authorized(shares):
    return any(shares & sum(1 << ((start + j) % 7) for j in range(5))
               == sum(1 << ((start + j) % 7) for j in range(5))
               for start in range(7))


def reference(mask):
    shares = mask & 127
    if shares:
        images = []
        for offset in range(7):
            for direction in (-1, 1):
                image = 0
                for vertex in range(7):
                    if shares & (1 << vertex):
                        image |= 1 << ((offset + direction * vertex) % 7)
                images.append(image)
        entropy = NUMERATORS[REPS.index(min(images))]
    else:
        entropy = 0
    return entropy + (33 if mask & 128 and not is_authorized(shares) else 0)


def check(data, profile=None):
    assert data.get('exact') is True, 'Input has no claimed exact primal'
    assert data['scale'] == 33, 'Unexpected normalization'
    pairs = data['pairs']
    assert 1 <= len(pairs) <= 2
    assert all(len(pair) == 2 and len(set(pair)) == 2
               and all(type(v) is int and 0 <= v < 7 for v in pair)
               and (pair[0] - pair[1]) % 7 not in (1, 6) for pair in pairs)
    n = data['atomic_variables']
    assert n == 9 + 2 * len(pairs)
    rational = [Fraction(x) for x in (data['profile_scaled'] if profile is None else profile)]
    assert len(rational) == 1 << n
    denominator = lcm(*(v.denominator for v in rational))
    h = [v.numerator * (denominator // v.denominator) for v in rational]
    assert h[0] == 0
    assert min(h) >= 0
    full = len(h) - 1
    counters = {}
    for i in range(n):
        assert h[full] >= h[full ^ (1 << i)], ('terminal entropy', i)
    counters['terminal_conditional_entropies'] = n
    count = 0
    minimum = None
    for i, j in combinations(range(n), 2):
        ij = (1 << i) | (1 << j)
        remaining = full ^ ij
        context = remaining
        while True:
            slack = h[context | (1 << i)] + h[context | (1 << j)] - h[context] - h[context | ij]
            assert slack >= 0, ('elemental CMI', i, j, context, str(Fraction(slack, denominator)))
            minimum = slack if minimum is None else min(minimum, slack)
            count += 1
            if not context:
                break
            context = (context - 1) & remaining
    counters['elemental_CMI_rows'] = count

    for mask in range(256):
        assert h[mask] == reference(mask) * denominator, ('original marginal', mask)
    counters['original_marginal_equalities'] = 256
    t = 256
    assert h[t] == 33 * denominator
    for mask in range(256):
        assert h[mask | t] == h[mask] + h[t], ('fresh-secret independence', mask)
    counters['fresh_secret_independence_equalities'] = 256

    new_blocks = []
    marginal_count = functional_count = 0
    for family, pair in enumerate(pairs):
        mapping = list(range(7)) + [8]
        for offset, participant in enumerate(pair):
            mapping[participant] = 9 + 2 * family + offset
        for mask in range(256):
            target = sum(1 << mapping[v] for v in range(8) if mask & (1 << v))
            assert h[target] == reference(mask) * denominator, ('refreshed marginal', family, mask)
            marginal_count += 1
        block = (1 << (9 + 2 * family)) | (1 << (10 + 2 * family))
        new_blocks.append(block)
        private = 127 ^ sum(1 << v for v in pair)
        base = private | t
        assert h[base | block] == h[base], ('functional completion', family)
        # Verify the same deterministic implication in every full context,
        # without a closure routine or trusting pre-elimination by the LP.
        for context in range(1 << n):
            if context & base == base:
                assert h[context | block] == h[context], ('all-context completion', family, context)
                functional_count += 1
    counters['refreshed_marginal_equalities'] = marginal_count
    counters['all_context_functional_equalities'] = functional_count
    all_original_and_t = 511
    for block in new_blocks:
        assert h[all_original_and_t | block] == h[all_original_and_t]
    if len(new_blocks) == 2:
        first, second = new_blocks
        slack = h[all_original_and_t | first] + h[all_original_and_t | second]
        slack -= h[all_original_and_t] + h[all_original_and_t | first | second]
        assert slack == 0, 'Completion blocks not CI given (T,original)'
        counters['completion_block_conditional_independence'] = 1
    assert h[full] == 300 * denominator
    return dict(counters, common_denominator=denominator,
                minimum_elemental_slack_scaled=str(Fraction(minimum, denominator)),
                full_entropy_scaled=str(Fraction(h[full], denominator)),
                exact=True,
                scope='Finite fixed-face Shannon refresh relaxation only; not an entropic or almost-entropic realization')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('certificate')
    args = parser.parse_args()
    path = Path(args.certificate)
    data = json.loads(path.read_text())
    report = check(data)
    mutated = list(data['profile_scaled'])
    mutated[128] = str(Fraction(mutated[128]) + 1)
    try:
        check(data, mutated)
    except AssertionError:
        report['bad_secret_marginal_mutation_rejected'] = True
    else:
        raise AssertionError('Checker accepted a deliberately corrupted secret marginal')
    report['certificate'] = str(path)
    output = path.with_name(path.stem + '_independent_check.json')
    output.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
