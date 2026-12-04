"""Exact six-participant proof check. Standard library; no solver imports.

The access structure has minimal sets {0,...,5} minus {i,i+1}, 0<=i<5.
Labels 6 and 7 denote the secret and the extension auxiliary, respectively.
The only non-Shannon premise is the conditional extension lemma proved in
notes/universal_gap.md, with a=X_{1,3,4}, x=X_{2,3,4}, y=X_{0,3,4}, E=X_{3,4}.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def authorized(mask):
    return any(all(mask >> j & 1 for j in range(6) if j not in (i, i+1))
               for i in range(5))


def reflection(mask):
    return sum(1 << (5-i) for i in range(6) if mask >> i & 1)


def closed(mask):
    # Iterate implications, independently of discovery-side closure ordering.
    while True:
        previous = mask
        if mask & 128:
            mask |= 24
        if mask & 29 == 29:
            mask |= 128
        if authorized(mask & 63):
            mask |= 64
        if mask == previous:
            return mask


def entropy_expression(mask):
    mask = closed(mask)
    if mask & 128 and mask & 29 != 29:
        return {('w', mask): Q(1)}, Q(0)
    participants = mask & 63
    key = min(participants, reflection(participants))
    row = {('h', key): Q(1)} if key else {}
    return row, Q(bool(mask & 64) and not authorized(participants))


def expand(terms):
    row = defaultdict(Q)
    constant = Q(0)
    for coefficient, mask in terms:
        part, value = entropy_expression(mask)
        constant += coefficient * value
        for key, amount in part.items():
            row[key] += coefficient * amount
    return {key: value for key, value in row.items() if value}, constant


def information(left, right, given=0):
    return [(1, left | given), (1, right | given),
            (-1, given), (-1, left | right | given)]


def source(label):
    if label[0] == 'H':
        assert len(label) == 2 and 0 <= label[1] < 8
        return [(1, 255), (-1, 255 ^ (1 << label[1]))]
    if label[0] == 'I':
        _, i, j, given = label
        assert 0 <= i < j < 8 and 0 <= given < 256
        assert given & ((1 << i) | (1 << j)) == 0
        return information(1 << i, 1 << j, given)
    assert label == ['extension', 4]
    # The extension has r+e <= (5/2)D+(1/4)J.
    a, x, y, e, w = 26, 28, 25, 24, 128
    defect = information(a, x, y) + information(a, y, x)
    joint = information(x, y, e)
    screen = information(a, x | y, w)
    leakage = [(1, x | w), (-1, x), (1, y | w), (-1, y)]
    return ([(Q(5, 2) * c, s) for c, s in defect]
            + [(Q(1, 4) * c, s) for c, s in joint]
            + [(-c, s) for c, s in screen + leakage])


def check_certificate(data):
    assert data['minimal_authorized'] == [63 ^ (3 << i) for i in range(5)]
    assert data['source'] == {'a': 26, 'x': 28, 'y': 25, 'E': 24, 'k': 4, 'lambda': '1'}
    total = defaultdict(Q)
    constant = Q(0)
    assert len(data['terms']) == 31
    for label, weight in data['terms']:
        weight = Q(weight)
        assert weight > 0
        row, value = expand(source(label))
        constant += weight * value
        for key, amount in row.items():
            total[key] += weight * amount
    total = {key: value for key, value in total.items() if value}
    assert total == {('h', 1): Q(25, 33), ('h', 4): Q(8, 33)}, total
    assert constant == -Q(50, 33)

    # Check the entire extension witness, including every elemental inequality.
    reps = data['relaxation_witness']['representatives']
    free = data['relaxation_witness']['free']
    expected_reps = sorted({min(s, reflection(s)) for s in range(1, 64)})
    assert reps == expected_reps
    expected_free = sorted({closed(s) for s in range(256)
                            if closed(s) & 128 and closed(s) & 29 != 29})
    assert free == expected_free
    values = dict(zip([('h', s) for s in reps] + [('w', s) for s in free],
                      map(Q, data['relaxation_witness']['values']), strict=True))
    assert all(value >= 0 for value in values.values())
    def evaluate(terms):
        row, c = expand(terms)
        return c + sum(amount * values[key] for key, amount in row.items())
    count = 0
    for i in range(8):
        assert evaluate(source(['H', i])) >= 0
        count += 1
    for i, j in combinations(range(8), 2):
        rest = 255 ^ (1 << i) ^ (1 << j)
        k = rest
        while True:
            assert evaluate(source(['I', i, j, k])) >= 0
            count += 1
            if not k:
                break
            k = (k - 1) & rest
    assert evaluate(source(['extension', 4])) == 0
    assert Q(25, 33)*values['h', 1] + Q(8, 33)*values['h', 4] == Q(50, 33)

    return {'certificate_terms': len(data['terms']), 'elemental_rows': count,
            'identity': '25(H0+H5)+8(H2+H3) >= 100 H(S)',
            'relaxation_value': '50/33', 'scope': 'arbitrary perfect six-participant laws; AE extension premise'}


def main():
    data = json.loads((HERE / 'six_minor_certificate.json').read_text())
    result = check_certificate(data)
    mutations = []
    broken = json.loads(json.dumps(data))
    broken['terms'][0][1] = str(Q(broken['terms'][0][1]) + 1)
    mutations.append(broken)
    broken = json.loads(json.dumps(data))
    broken['terms'].pop()
    mutations.append(broken)
    broken = json.loads(json.dumps(data))
    broken['source']['E'] = 0
    mutations.append(broken)
    for broken in mutations:
        try:
            check_certificate(broken)
        except AssertionError:
            continue
        raise AssertionError('Mutation accepted')
    result['rejected_mutations'] = len(mutations)
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
