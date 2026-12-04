"""Exact checks for complement-of-interval access structures; no solver imports.

Access is independently obtained from literal consecutive recovery windows.
The certificate discovery tool instead uses complements of missing intervals.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent


def access_table(n, j, cycle):
    # A path instance is the contraction of a cyclic (n-1,n+j-1) structure
    # onto n consecutive vertices; the j-1 other vertices are public.
    original_n = n if cycle else n+j-1
    recovery_k = n-j if cycle else n-1
    public = set() if cycle else set(range(n, original_n))
    result = []
    for a in range(1 << n):
        shares = public | {i for i in range(n) if a >> i & 1}
        result.append(any(all((i+t) % original_n in shares for t in range(recovery_k))
                          for i in range(original_n)))
    return result


def checker(data, witness=True):
    n, j, cycle = data['n'], data['j'], data['cycle']
    assert 4 <= n <= 14 and 2 <= j < n and isinstance(cycle, bool)
    access = access_table(n, j, cycle)
    full = (1 << n)-1
    def canonical(a):
        reflected = sum(1 << (n-1-i) for i in range(n) if a >> i & 1)
        values = [a, reflected]
        if cycle:
            for shift in range(1, n):
                values.extend(((a << shift) & full | a >> (n-shift),
                               (reflected << shift) & full | reflected >> (n-shift)))
        return min(values)
    orbit = [canonical(a) for a in range(1 << n)]
    assert all(access[a] == access[orbit[a]] for a in range(1 << n))
    reps = sorted(set(orbit)-{0})
    assert reps == data['representatives']
    index = {a: i for i, a in enumerate(reps)}
    cap = len(reps)
    def h(a):
        participants = a & full
        row = {index[orbit[participants]]: F(1)} if participants else {}
        return row, F(bool(a & (1 << n)) and not access[participants])
    def expression(terms):
        row = defaultdict(F)
        constant = F(0)
        for c, a in terms:
            r, b = h(a)
            for i, v in r.items():
                row[i] += c*v
            constant += c*b
        return {i: v for i, v in row.items() if v}, constant
    allmask = (1 << (n+1))-1
    def source(label):
        if label[0] == 'H':
            _, i = label
            assert 0 <= i <= n
            return expression([(1, allmask), (-1, allmask ^ (1 << i))])
        if label[0] == 'cap':
            _, i = label
            assert 0 <= i < n
            return {cap: F(1), index[orbit[1 << i]]: F(-1)}, F(0)
        assert label[0] == 'I'
        _, i, q, a = label
        assert 0 <= i < q <= n and 0 <= a <= allmask
        assert not a & ((1 << i) | (1 << q))
        return expression([(1, a | 1 << i), (1, a | 1 << q),
                           (-1, a), (-1, a | 1 << i | 1 << q)])
    total = defaultdict(F)
    constant = F(0)
    masses = defaultdict(F)
    for label, weight in data['dual']:
        weight = F(weight)
        assert weight > 0
        row, b = source(label)
        for i, v in row.items():
            total[i] += weight*v
        constant += weight*b
        if label[0] == 'cap':
            # Reflection/rotation averaging converts each cap coefficient
            # to a probability distribution on the original share labels.
            if cycle:
                for i in range(n):
                    masses[i] += weight/n
            else:
                masses[label[1]] += weight/2
                masses[n-1-label[1]] += weight/2
    total = {i: v for i, v in total.items() if v}
    bound = F(data['bound'])
    assert total == {cap: F(1)}, total
    assert constant == -bound
    assert sum(masses.values()) == 1 and all(v >= 0 for v in masses.values())
    count = 0
    if witness:
        x = list(map(F, data['primal']))
        assert len(x) == len(reps)+1 and min(x) >= 0 and x[-1] == bound
        values = []
        for a in range(1 << (n+1)):
            r, b = h(a)
            values.append(b + sum(v*x[i] for i, v in r.items()))
        for i in range(n+1):
            assert values[allmask] >= values[allmask ^ (1 << i)]
            count += 1
        for i, q in combinations(range(n+1), 2):
            rest = allmask ^ (1 << i) ^ (1 << q)
            a = rest
            while True:
                assert values[a | 1 << i]+values[a | 1 << q] >= values[a]+values[a | 1 << i | 1 << q], (i, q, a)
                count += 1
                if not a:
                    break
                a = (a-1) & rest
        assert all(x[index[orbit[1 << i]]] <= x[-1] for i in range(n))
    return {'n': n, 'j': j, 'cycle': cycle, 'bound': str(bound),
            'positive_dual_terms': len(data['dual']), 'elemental_rows': count,
            'share_weights': {str(i): str(v) for i, v in sorted(masses.items())}}


def main():
    files = sorted((HERE/'shannon_certificates').glob('*.json'))
    assert files
    results = []
    for path in files:
        data = json.loads(path.read_text())
        result = checker(data)
        bad = json.loads(json.dumps(data))
        bad['dual'][0][1] = str(F(bad['dual'][0][1])+1)
        try:
            checker(bad, witness=False)
        except AssertionError:
            pass
        else:
            raise AssertionError('Corrupted certificate accepted')
        results.append(result)
    print(json.dumps({'certificates': results, 'rejected_mutations': len(results)}, indent=2))


if __name__ == '__main__':
    main()
