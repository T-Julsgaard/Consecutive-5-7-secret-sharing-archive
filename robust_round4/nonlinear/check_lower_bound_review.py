"""Third exact arithmetic audit of the 50/33 arbitrary-scheme bound.

No project entropy, LP, discovery, or checker imports. Expand each declared
nonnegative source into raw entropy symbols. Use only original dihedral
symmetry, perfectness, H(E|U)=0, and H(U|B,C)=0, then sum rational weights.

The non-Shannon extension premise is audited mathematically in the note;
this program independently checks the finite 24-row cancellation.
"""
from collections import defaultdict
from fractions import Fraction as Q
import argparse
import json
from pathlib import Path


def authorized(participants):
    windows = [sum(1 << ((start + j) % 7) for j in range(5))
               for start in range(7)]
    return any(participants & window == window for window in windows)


def canonical(participants):
    return min(sum(1 << ((shift + sign * i) % 7)
                   for i in range(7) if participants >> i & 1)
               for shift in range(7) for sign in (-1, 1))


def entropy(mask):
    """Raw entropy modulo only the explicitly declared dependencies."""
    assert 0 <= mask < 512
    auxiliary = bool(mask & 256)
    participants = mask & 127
    secret = bool(mask & 128)
    if auxiliary:
        participants |= 22                  # E=124 is a function of U.
    if authorized(participants):
        secret = True                      # Exact authorized recovery.
    if participants & 55 == 55:
        auxiliary = False                  # U is a function of B union C.
    if auxiliary:
        return {('U', participants + 128 * int(secret)): Q(1)}, Q(0)
    row = {('h', canonical(participants)): Q(1)} if participants else {}
    offset = Q(int(secret and not authorized(participants)))
    return row, offset                     # Exact unauthorized privacy.


def mutual(left, right, conditioner=0):
    return [(Q(1), left | conditioner), (Q(1), right | conditioner),
            (Q(-1), conditioner), (Q(-1), left | right | conditioner)]


def expand(terms):
    row, constant = defaultdict(Q), Q(0)
    for multiplier, mask in terms:
        coefficients, offset = entropy(mask)
        constant += multiplier * offset
        for name, value in coefficients.items():
            row[name] += multiplier * value
    return {name: value for name, value in row.items() if value}, constant


def check(path):
    data = json.loads(Path(path).read_text(encoding='utf-8'))
    assert data['k'] == 4 and data['lambda'] == '1'
    assert data['combined'] and data['conditioned'] and data['sharpened']
    assert Q(data['bound']) == Q(50, 33)
    assert len(data['dual']) == 24
    # Original tuple masks: A=1246, B=0124, C=1245, E=124.
    defect = mutual(86, 23, 54) + mutual(86, 54, 23)
    conditional_joint = mutual(23, 54) + [(Q(-1), 22)]
    screening = mutual(86, 55, 256)
    leakage = [(Q(1), 279), (Q(-1), 23), (Q(1), 310), (Q(-1), 54)]
    total, constant = defaultdict(Q), Q(0)
    for label, weight in data['dual']:
        weight = Q(weight)
        assert weight >= 0
        if label[0] == 'H':
            _, variable = label
            assert 0 <= variable < 9
            terms = [(Q(1), 511), (Q(-1), 511 ^ (1 << variable))]
        elif label[0] == 'I':
            _, left, right, conditioner = label
            assert 0 <= left < right < 9
            assert not conditioner & ((1 << left) | (1 << right))
            terms = mutual(1 << left, 1 << right, conditioner)
        else:
            assert label == ['extension_combined', 4, '1']
            # Nonnegative: (5/2)delta+(1/4)I(B;C|E)-screening-leakage.
            terms = [(Q(5, 2) * a, mask) for a, mask in defect]
            terms += [(Q(1, 4) * a, mask) for a, mask in conditional_joint]
            terms += [(-a, mask) for a, mask in screening + leakage]
        row, offset = expand(terms)
        constant += weight * offset
        for name, value in row.items():
            total[name] += weight * value
    nonzero = {name: value for name, value in total.items() if value}
    assert nonzero == {('h', 1): Q(1)}, nonzero
    assert constant == -Q(50, 33), constant
    print('PASS: 24 weighted nonnegative source rows = h(singleton)-50/33 exactly.')
    print('Every other original and auxiliary coefficient is zero; no floating arithmetic or project imports.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    default = Path(__file__).parents[1] / 'entropy' / 'sharpened_k_4.json'
    parser.add_argument('path', type=Path, nargs='?', default=default)
    check(parser.parse_args().path)
