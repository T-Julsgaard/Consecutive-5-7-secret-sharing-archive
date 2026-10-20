"""Check the short original-rule nine-inequality lower bound, without a solver.

S(A,B) is submodularity strengthened by one secret unit when A,B recover
and A intersect B is private. M(A,B) is monotonicity, strengthened by one
when A is private and B recovers. All profiles are dihedrally averaged.
"""
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import json
from check_shannon_family import checker as check_full_certificate


def template(j):
    assert j >= 3
    n = 2*j+2
    full = (1 << n)-1
    mask = lambda xs: sum(1 << i for i in set(xs))
    row = lambda kind, a, b, w: [[kind, a, b], str(w)]
    return {'n': n, 'j': j, 'target': '4T-7', 'dual': [
        row('S', 1, mask(range(1, j+2)), 1),
        row('S', 1, mask(list(range(1, j+1))+[n-1]), 1),
        row('S', 1, full ^ mask([0, j, j+2]), 2),
        row('S', mask(range(j+2)), mask(range(1, j+3)), 1),
        row('S', mask(list(range(j+1))+[j+2]), mask(list(range(1, j+1))+[j+2, n-1]), 1),
        row('S', mask(range(j+3)), mask([0]+list(range(2, n-1))), 1),
        row('S', mask(list(range(j+2))+[j+3]), mask([0]+list(range(2, n-1))), 1),
        row('S', full ^ mask([j+1, n-1]), full ^ mask([j-1, n-1]), 2),
        row('M', full ^ mask([j+1, n-1]), full ^ (1 << (n-1)), 4)]}


def check(data):
    n, j = data['n'], data['j']
    assert n == 2*j+2 and j >= 3 and data['target'] == '4T-7'
    k, full = n-j, (1 << n)-1
    # Authorization is derived from literal consecutive reconstruction runs.
    def auth(a):
        return any(all(a >> ((t+r) % n) & 1 for r in range(k)) for t in range(n))
    def relabel(a, sign, shift):
        return sum(1 << ((sign*i+shift) % n) for i in range(n) if a >> i & 1)
    def canonical(a):
        return min(relabel(a, sign, shift) for sign in (1, -1) for shift in range(n))
    total, constant, strengths = defaultdict(F), F(0), []
    for (kind, a, b), weight in data['dual']:
        weight = F(weight)
        assert weight > 0 and 0 <= a <= full and 0 <= b <= full
        if kind == 'M':
            assert a & b == a
            terms = [(1, b), (-1, a)]
            strong = int(auth(b) and not auth(a))
        else:
            assert kind == 'S'
            terms = [(1, a), (1, b), (-1, a | b), (-1, a & b)]
            strong = int(auth(a) and auth(b) and not auth(a & b))
        for coefficient, mask in terms:
            if mask:
                total[canonical(mask)] += coefficient*weight
        constant -= weight*strong
        strengths.append(strong)
    assert {a: v for a, v in total.items() if v} == {1: F(4)}
    assert constant == -7
    assert strengths == [0, 0, 0, 1, 0, 1, 1, 0, 1]
    return {'n': n, 'j': j, 'terms': len(data['dual']), 'bound': '7/4'}


def main():
    root = Path(__file__).parent/'ladder_certificates'
    results = []
    for n, j in ((8, 3), (10, 4)):
        data = json.loads((root/f'short_cycle_{n}_j{j}.json').read_text())
        assert data == template(j)
        results.append(check(data))
        data['dual'][0][1] = str(F(data['dual'][0][1])+1)
        try:
            check(data)
        except AssertionError:
            pass
        else:
            raise AssertionError('Corrupted short certificate accepted')
    # These finite controls supplement the explicit all-j relabelings in
    # notes/ladder_exact_cases.md; they do not replace the all-size proof.
    for j in range(3, 31):
        check(template(j))
    full = [Path(__file__).parent/'shannon_certificates/shannon_cycle_8_j3.json',
            root/'shannon_cycle_10_j4.json']
    full_results = []
    for path in full:
        data = json.loads(path.read_text())
        assert F(data['bound']) == F(7, 4)
        full_results.append(check_full_certificate(data))
        data['dual'][0][1] = str(F(data['dual'][0][1])+1)
        try:
            check_full_certificate(data, witness=False)
        except AssertionError:
            pass
        else:
            raise AssertionError('Corrupted full certificate accepted')
    print(json.dumps({'short_certificates': results, 'template_parameters_checked': 28,
                      'full_certificates': full_results,
                      'rejected_mutations': 4}, indent=2))


if __name__ == '__main__':
    main()
