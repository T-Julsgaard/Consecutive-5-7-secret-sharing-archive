"""Exact controls for the general independent-noise padding classification.

Stdlib only. The analytic note proves the general nonlinear probability
statement; the modular example below only checks consistency of its profile.
"""
from fractions import Fraction
from itertools import combinations
import json

N = 7
FULL = 127


def authorized(mask):
    return any(all(mask & (1 << ((s+j) % N)) for j in range(5))
               for s in range(N))


def rank(rows, p=7):
    a = [list(v) for v in rows]
    r = 0
    for col in range(5):
        pivot = next((j for j in range(r, len(a)) if a[j][col] % p), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        inv = pow(a[r][col] % p, -1, p)
        a[r] = [(v * inv) % p for v in a[r]]
        for j in range(len(a)):
            if j != r:
                factor = a[j][col] % p
                a[j] = [(v-factor*w) % p for v,w in zip(a[j],a[r])]
        r += 1
    return r


def main():
    auth = [m for m in range(128) if m.bit_count() == 5 and authorized(m)]
    private = [m for m in range(128) if m.bit_count() == 5 and not authorized(m)]
    assert len(auth) == 7 and len(private) == 14
    assert all(sum(bool(m & (1 << i)) for m in auth) == 5 for i in range(7))
    assert all(sum(bool(m & (1 << i)) for m in private) == 10 for i in range(7))

    # Coordinates are h,H(Y0),...,H(Y6). Each vector is a nonnegative
    # slack under the theorem's premises. Its weighted sum is identically 0.
    certificate = [Fraction(0) for _ in range(8)]
    for m in auth:
        certificate[0] += 1
        for i in range(7):
            certificate[1+i] -= bool(m & (1 << i))
    for m in private:
        certificate[0] -= Fraction(1,2)
        for i in range(7):
            certificate[1+i] += Fraction(bool(m & (1 << i)),2)
    assert certificate == [0]*8

    h = lambda mask: min(mask.bit_count(),5)
    def cmi(a,b,c):
        return h(a|c)+h(b|c)-h(c)-h(a|b|c)
    e,x,y,z = 22,64,1,32
    D = cmi(x,y,e|z) + cmi(x,z,e|y)
    J = cmi(y,z,e)
    r = cmi(x,y|z,e)
    assert (D,J,r) == (2,0,1)

    # Degree-four polynomial evaluations at all seven field points.
    rows = [[pow(i,j,7) for j in range(5)] for i in range(7)]
    for m in range(128):
        actual = rank([rows[i] for i in range(7) if m & (1 << i)])
        assert actual == h(m), (m,actual,h(m))
    print(json.dumps(dict(verified=True,authorized_five_sets=7,
        maximal_private_five_sets=14,slack_certificate_coefficients=certificate,
        local_information_in_singleton_entropy_units=dict(D=D,J=J,r=r),
        modular_coalitions_checked=128,
        theorem_scope='All independent finite noise preserving authorized-five independence and private reversibility; no linearity or uniformity assumption.',
        limitation='Does not prove r<=D or J<=D for arbitrary cyclic schemes.'),
        indent=2,default=str))


if __name__ == '__main__':
    main()
