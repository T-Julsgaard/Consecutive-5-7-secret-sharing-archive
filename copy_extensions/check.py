"""Independent integer verification of all grouped one-copy extension witnesses.

No imports from the search, SciPy, NumPy, or the symmetry LP builder.
"""
import json
import argparse
from fractions import Fraction
from itertools import combinations
from math import lcm
from pathlib import Path


def orbit(mask):
    return min(sum(1 << ((s + r * i) % 7) for i in range(7) if mask >> i & 1)
               for s in range(7) for r in (-1, 1))


def auth(mask):
    return any(all(mask & (1 << ((i + j) % 7)) for j in range(5)) for i in range(7))


def check(path):
    root = Path(__file__).resolve().parents[1]
    base = json.loads((root / 'entropy/shannon_certificate.json').read_text())
    values = dict(zip(base['representatives'], map(Fraction, base['primal'])))
    values[0] = Fraction(0)
    data = json.loads(Path(path).read_text())
    checked = set()
    for case in data['cases']:
        c, k = case['C'], case['K']
        assert 0 < c < 256 and 0 < k < 256 and c & k == 0
        assert (c, k) not in checked
        checked.add((c, k))
        witness = case['witness']
        d = witness['denominator']
        z = witness['numerators']
        assert len(z) == 257 and all(isinstance(x, int) for x in z) and d > 0
        # Integer scaling includes all fixed quarter entropies.
        scale = lcm(d, 4)
        z = [x * (scale // d) for x in z]
        assert Fraction(23, 4) * scale <= z[0] <= 6 * scale
        if data.get('fixed_t') is not None:
            assert z[0] == Fraction(data['fixed_t']) * scale
        h = []
        for mask in range(256):
            rep = orbit(mask & 127)
            v = z[0] if rep == 43 else int(values[rep] * scale)
            h.append(v + int(bool(mask & 128) and not auth(mask & 127)) * scale)
        h.extend(z[1:])
        assert len(h) == 512 and h[0] == 0 and h[128] == scale
        for a in range(512):
            for i in range(9):
                assert h[a | (1 << i)] >= h[a], ('monotonicity', c, k, a, i)
        for i, j in combinations(range(9), 2):
            rest = 511 ^ (1 << i) ^ (1 << j)
            b = rest
            while True:
                assert h[b | (1 << i)] + h[b | (1 << j)] >= h[b] + h[b | (1 << i) | (1 << j)], ('submodularity', c, k, i, j, b)
                if not b:
                    break
                b = (b - 1) & rest
        b = k
        while True:
            assert h[256 | b] == h[c | b], ('copy marginal', c, k, b)
            if not b:
                break
            b = (b - 1) & k
        assert h[511] + h[k] == h[255] + h[c | k], ('copy independence', c, k)
    # Independently enumerate and identify every D7 orbit of ordered disjoint groups.
    expected = set()
    def move(mask, s, r):
        return sum(1 << ((s + r * i) % 7) for i in range(7) if mask >> i & 1) | (mask & 128)
    for c in range(1, 256):
        rest = 255 ^ c
        k = rest
        while k:
            expected.add(min((move(c, s, r), move(k, s, r)) for s in range(7) for r in (-1, 1)))
            k = (k - 1) & rest
    assert checked == expected, ('incomplete coverage', len(checked), len(expected))
    print(f'PASS: {len(checked)} exact grouped one-copy extensions covering every D7 orbit; all9-variable Shannon and copy constraints hold at ratio3/2.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('path', nargs='?', default=str(Path(__file__).with_name('results.json')))
    check(parser.parse_args().path)
