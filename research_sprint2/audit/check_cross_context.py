"""Exact counterexample to cross-family copy identities on our actual F17 scheme.

Uses independent finite-field row-space operations and no project helpers.
For a linear source A and support M the individually tightened conditional
copy can be realized as their row-space intersection. All entropy units
below are dimensions over the field (not normalized secret units).
"""
from pathlib import Path
from fractions import Fraction as F
import json

ROOT = Path(__file__).resolve().parents[2]


def echelon(rows, p, width):
    a = [[v % p for v in r] for r in rows]
    pivots = []
    k = 0
    for col in range(width):
        hit = next((j for j in range(k, len(a)) if a[j][col]), None)
        if hit is None:
            continue
        a[k], a[hit] = a[hit], a[k]
        inv = pow(a[k][col], -1, p)
        a[k] = [x * inv % p for x in a[k]]
        for j in range(len(a)):
            if j != k and a[j][col]:
                coef = a[j][col]
                a[j] = [(x - coef * y) % p for x, y in zip(a[j], a[k])]
        pivots.append(col)
        k += 1
        if k == len(a):
            break
    return a[:k], pivots


def nullspace(rows, p, width):
    a, pivots = echelon(rows, p, width)
    result = []
    for col in range(width):
        if col in pivots:
            continue
        v = [0] * width
        v[col] = 1
        for row, pivot in zip(a, pivots):
            v[pivot] = -row[col] % p
        assert all(sum(x * y for x, y in zip(r, v)) % p == 0 for r in rows)
        result.append(v)
    return result


def intersection(a, b, p, width):
    a = echelon(a, p, width)[0]
    b = echelon(b, p, width)[0]
    equations = [[r[j] for r in a] + [-r[j] for r in b] for j in range(width)]
    ker = nullspace(equations, p, len(a) + len(b))
    result = [[sum(v[k] * a[k][j] for k in range(len(a))) % p
               for j in range(width)] for v in ker]
    result = echelon(result, p, width)[0]
    for target in (a, b):
        assert len(echelon(target + result, p, width)[0]) == len(target)
    assert len(result) == len(a) + len(b) - len(echelon(a + b, p, width)[0])
    return result


def rotate(mask, k):
    return ((mask << k) | (mask >> (7 - k))) & 127 if k else mask


def main():
    scheme = json.loads((ROOT / 'constructions/cyclic_5_7_8_5.json').read_text())
    p = scheme['field']
    width = scheme['secret_dim'] + scheme['random_dim']
    shares = scheme['shares']
    def rows(mask):
        return [r for i in range(7) if mask >> i & 1 for r in shares[i]]
    def h(*groups):
        return len(echelon(sum(groups, []), p, width)[0])
    sources = []
    for k in range(7):
        m, a = rotate(55, k), rotate(64, k)
        v = intersection(rows(m), rows(a), p, width)
        c = h(rows(m), rows(a)) - h(rows(m))
        assert h(v) == h(rows(a)) - c
        sources.append((m, a, v, c))
    failures = []
    tests = 0
    for i, (m, a, v, c) in enumerate(sources):
        for j, (other_m, other_a, w, other_c) in enumerate(sources):
            if i == j:
                continue
            t = m
            while True:
                tests += 1
                # The ordinary identity is valid for every subset T of M.
                assert h(rows(t), v) == h(rows(t), rows(a)) - c
                lhs = h(rows(t), v, w)
                rhs = h(rows(t), rows(a), w) - c
                if lhs != rhs:
                    failures.append(dict(family=i, other_family=j, support=m,
                                         target=a, other_support=other_m,
                                         other_target=other_a, context=t,
                                         noise=c, lhs=lhs, rhs=rhs))
                if not t:
                    break
                t = (t - 1) & m
    assert failures, 'This particular construction supplies no counterexample.'
    # The counterexample also persists after legitimate dihedral concatenation.
    # Fix the displayed family pair and pull it back through each permutation.
    sym_lhs = sym_rhs = 0
    component_gaps = []
    empty_component_gaps = []
    for reflection in (1, -1):
        for shift in range(7):
            def permute(mask):
                return sum(1 << ((reflection * i + shift) % 7)
                           for i in range(7) if mask >> i & 1)
            m, a = permute(55), permute(64)
            mm, aa = permute(118), permute(8)
            v = intersection(rows(m), rows(a), p, width)
            w = intersection(rows(mm), rows(aa), p, width)
            c = h(rows(m), rows(a)) - h(rows(m))
            lhs = h(rows(m), v, w)
            rhs = h(rows(m), rows(a), w) - c
            # This gap is I(a;W|M), hence cannot cancel under concatenation.
            assert lhs >= rhs
            sym_lhs += lhs
            sym_rhs += rhs
            component_gaps.append(lhs - rhs)
            empty_component_gaps.append(h(v,w)-h(rows(a),w)+c)
    assert sym_lhs > sym_rhs
    assert empty_component_gaps == [0]*14
    # A nonlinear independent-noise augmentation shows the reverse sign.
    # Independent A,S~Bernoulli(1/4), M=A xor S. R is a fresh copy of A|M.
    joint_as = {(a, s): (F(1,4) if a else F(3,4)) *
                            (F(1,4) if s else F(3,4))
                for a in (0, 1) for s in (0, 1)}
    pm = {m: sum(v for (a,s),v in joint_as.items() if a ^ s == m)
          for m in (0, 1)}
    r_given_m = {m: sum(v for (a,s),v in joint_as.items() if a and a ^ s == m) / pm[m]
                 for m in (0, 1)}
    joint_rs = {(r,s): sum(v * (r_given_m[a ^ s] if r else 1-r_given_m[a ^ s])
                           for (a,ss),v in joint_as.items() if ss == s)
                for r in (0, 1) for s in (0, 1)}
    assert sum(joint_rs.values()) == 1
    assert joint_rs[1,1] == F(1,10)
    assert sum(v for (r,s),v in joint_rs.items() if r) == F(1,4)
    assert sum(v for (r,s),v in joint_rs.items() if s) == F(1,4)
    assert joint_rs[1,1] != F(1,4)**2
    v = sources[0][2]
    w = sources[4][2]
    ordinary_lhs = h(v, w)
    ordinary_rhs = h(rows(64), w) - sources[0][3]
    assert ordinary_lhs == ordinary_rhs == 6
    # Under all 14 dihedral images, a nonconstant noise variable occurs at
    # BOTH fixed targets6 and3 exactly twice: A,S may swap, M stays at1.
    active_noise_components = []
    for sign in (-1,1):
        for shift in range(7):
            placement = {((sign*i+shift)%7):label
                         for i,label in [(1,'M'),(6,'A'),(3,'S')]}
            if 6 in placement and 3 in placement:
                assert {placement[6],placement[3]} == {'A','S'}
                assert placement[1] == 'M'
                active_noise_components.append([sign,shift])
    assert len(active_noise_components) == 2
    result = dict(field=p, entropy_units='F17 dimensions', contexts_checked=tests,
                  failures=len(failures), first_counterexample=failures[0],
                  source_dimensions=[len(v) for m, a, v, c in sources],
                  dihedral_concatenation=dict(components=14, secret_dimensions=70,
                                             lhs=sym_lhs, rhs=sym_rhs,
                                             component_gaps=component_gaps),
                  reverse_sign_noise=dict(joint_AS={str(k):str(v) for k,v in joint_as.items()},
                                          joint_RS={str(k):str(v) for k,v in joint_rs.items()},
                                          F17_empty_context_lhs=ordinary_lhs,
                                          F17_empty_context_rhs=ordinary_rhs,
                                          F17_dihedral_empty_gaps=empty_component_gaps,
                                          active_dihedral_noise_components=active_noise_components,
                                          proof='A independent S, R not independent S; discrepancy=-I(R;S)<0; dihedral concatenation discrepancy=-2I(R;S)<0'))
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
