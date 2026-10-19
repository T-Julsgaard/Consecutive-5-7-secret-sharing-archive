"""Exact arithmetic audit of the four-affine-support rank-grid obstruction.

This does not inspect a candidate or solve an LP. It checks the finite
Boolean-coefficient claim used in the proof and independently rebuilds the
existing Shannon dual certificate. All numeric proof assertions are exact.
"""
from collections import Counter
from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path
import re


def authorized(mask):
    return any(mask & (127 ^ (1 << i) ^ (1 << ((i+1) % 7)))
               == (127 ^ (1 << i) ^ (1 << ((i+1) % 7)))
               for i in range(7))


def weight(mask):
    return int(bool(mask & 128) or authorized(mask & 127))


def orbit(mask):
    positions = [i for i in range(7) if mask >> i & 1]
    return min(sum(1 << ((s + sign*i) % 7) for i in positions)
               for s in range(7) for sign in (-1, 1))


def elemental_terms():
    for i in range(8):
        yield ('H', [(1, 255), (-1, 255 ^ (1 << i))])
    for i in range(8):
        for j in range(i+1, 8):
            for k in range(256):
                if k & ((1 << i) | (1 << j)):
                    continue
                yield ('I', [(1, k | (1 << i)), (1, k | (1 << j)),
                             (-1, k), (-1, k | (1 << i) | (1 << j))])


def check():
    # Equivalent to 5/4 < log_3(4) < 3/2, with no transcendental arithmetic.
    assert 3**5 < 4**4
    assert 4**2 < 3**3
    coefficients = Counter()
    for kind, terms in elemental_terms():
        c = sum(a*weight(mask) for a, mask in terms)
        assert c in (-1, 0, 1)
        if kind == 'H':
            assert c >= 0
        coefficients[(kind, c)] += 1
    assert sum(coefficients.values()) == 1800

    path = Path(__file__).resolve().parents[2] / 'entropy' / 'shannon_certificate.json'
    data = json.loads(path.read_text(encoding='utf-8'))
    reps = data['representatives']
    dual = list(map(Fraction, data['dual']))
    assert all(y >= 0 for y in dual)
    accumulated = [Fraction(0) for _ in reps]
    total_constant = Fraction(0)
    support = []
    for stored_a, stored_b, label, y in zip(data['A'], data['b'], data['labels'], dual):
        if label.startswith('H('):
            i = int(re.fullmatch(r'H\((\d+)\|rest\)', label)[1])
            terms = [(1, 255), (-1, 255 ^ (1 << i))]
        else:
            match = re.fullmatch(r'I\((\d+);(\d+)\|(\d+)\)', label)
            i, j, k = map(int, match.groups())
            assert not k & ((1 << i) | (1 << j))
            terms = [(1, k | (1 << i)), (1, k | (1 << j)),
                     (-1, k), (-1, k | (1 << i) | (1 << j))]
        # This is the established convention H(T,S)=H(T)+[T private] HS.
        row = [0]*len(reps)
        const = 0
        for a, mask in terms:
            t = mask & 127
            if t:
                row[reps.index(orbit(t))] -= a
            const += a*int(bool(mask & 128) and not authorized(t))
        assert row == stored_a and const == stored_b
        accumulated = [a+y*b for a, b in zip(accumulated, row)]
        total_constant += y*const
        if y:
            support.append({'label': label, 'weight': str(y)})
    objective = list(map(Fraction, data['objective']))
    assert objective == [Fraction(-1)] + [Fraction(0)]*16
    assert all(a >= c for a, c in zip(accumulated, objective))
    assert total_constant == -Fraction(3, 2)
    # For nonnegative participant entropies this proves h(singleton)>=3 HS/2.
    # Our lifted vector has HS=3/2 and all singleton entropies <=2.
    assert Fraction(3, 2)*Fraction(3, 2) == Fraction(9, 4) > 2
    # Independently reconstruct the stronger asymmetric certificate as well.
    # It directly yields 2h0+h2+h4 >= 6 HS, with no symmetrization.
    weighted_path = path.parents[1] / 'robust_round6/root/check_weighted_shannon.json'
    weighted = json.loads(weighted_path.read_text(encoding='utf-8'))
    expansion = defaultdict(Fraction)
    for item in weighted['terms']:
        y = Fraction(item['weight'])
        assert y > 0
        label = item['label']
        if label[0] == 'H':
            i = label[1]
            terms = [(1, 255), (-1, 255 ^ (1 << i))]
        else:
            assert label[0] == 'I'
            i, j, k = label[1:]
            assert i != j and not k & ((1 << i) | (1 << j))
            terms = [(1, k | (1 << i)), (1, k | (1 << j)),
                     (-1, k), (-1, k | (1 << i) | (1 << j))]
        for a, mask in terms:
            t = mask & 127
            if t:
                expansion[t] += y*a
            if mask & 128 and not authorized(t):
                expansion['secret'] += y*a
    expansion = {k: v for k, v in expansion.items() if v}
    assert len(weighted['terms']) == 53
    assert expansion == {1: Fraction(2), 4: Fraction(1),
                         16: Fraction(1), 'secret': Fraction(-6)}
    assert (2+1+1)*2 == 8 < 6*Fraction(3, 2) == 9
    # Exact alphabet arithmetic for the all-field corollary in the note.
    assert 9**5 < 4**8 < 10**5
    assert 7*9 < 4**3
    # Four secrets / eight symbols is ratio 3/2 < the proved 50/33 bound.
    assert Fraction(3, 2) < Fraction(50, 33)
    report = {
        'verified': True,
        'elemental_rows': sum(coefficients.values()),
        'weight_coefficients': {f'{kind}:{c}': n for (kind, c), n in sorted(coefficients.items())},
        'rank_grid': '1/4',
        'promoted_secret_weight': '3/2',
        'minimum_symmetric_singleton': '9/4',
        'assumed_singleton_cap': '2',
        'asymmetric_shannon_terms': len(weighted['terms']),
        'asymmetric_exact_expansion': {str(k): str(v) for k, v in expansion.items()},
        'contradiction': '8 >= 9',
        'shannon_dual_nonzero_terms': support,
        'conclusion': 'No four uniform affine supports in (F3^2)^7 realize the access structure.'
    }
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    check()
