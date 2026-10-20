# Independent re-expansion of the paper's printed entropy certificates.
#  - Lemma 3: the 3/2 face points are Shannon-feasible (so Shannon alone stops at 3/2)
#  - Section 7: the Double Markov premises and the 1/2 increment
#  - Appendix F: nine-inequality identity, all j
#  - Appendix B: identity (22), h1 - 50/33, with the non-Shannon term L
#  - Appendix C: identity (24), six-participant minor
from fractions import Fraction as F
from itertools import combinations
from collections import defaultdict

def bits(*xs):
    m = 0
    for x in xs:
        m |= 1 << x
    return m

def setbits(m):
    return [i for i in range(m.bit_length()) if m >> i & 1]

# ---------- expressions ----------
class Ex:
    def __init__(self):
        self.c = defaultdict(F)
        self.k = F(0)
    def add(self, other, w=1):
        for m, v in other.c.items():
            self.c[m] += w * v
        self.k += w * other.k
        return self
    def clean(self):
        return {m: v for m, v in self.c.items() if v != 0}

def H(m):
    e = Ex()
    if m:
        e.c[m] += 1
    return e

def I(a, b, cond):
    e = Ex()
    e.add(H(a | cond)).add(H(b | cond)).add(H(a | b | cond), -1).add(H(cond), -1)
    return e

def Hcond(a, cond):
    return Ex().add(H(a | cond)).add(H(cond), -1)

def reduce(ex, canon):
    out = Ex()
    out.k = ex.k
    for m, v in ex.c.items():
        if v == 0:
            continue
        cm, const = canon(m)
        if cm:
            out.c[cm] += v
        out.k += v * const
    return out

# ---------- symmetry helpers ----------
def dihedral_canon(m, n):
    best = None
    S = setbits(m)
    for r in range(n):
        for s in (1, -1):
            mm = 0
            for i in S:
                mm |= 1 << ((s * i + r) % n)
            if best is None or mm < best:
                best = mm
    return best

def cyc_auth(m, k, n):
    return any(all(m >> ((t + d) % n) & 1 for d in range(k)) for t in range(n))

# =====================================================================
print("=== Lemma 3: 3/2 face points vs all elemental Shannon inequalities, cyclic (5,7)")
n7 = 7
Bmasks = (43, 45, 53, 85, 86, 90, 106)
def face_point(z):
    h = {}
    for m in range(1 << 8):
        A = m & 0x7F
        s = m >> 7 & 1
        k = bin(A).count("1")
        if A == 0:
            base = F(0)
        elif k <= 3:
            base = F(3, 2) * k
        elif k == 4:
            base = 6 - z[Bmasks.index(A)] if A in Bmasks else F(6)
        elif k == 5:
            base = F(15, 2) if cyc_auth(A, 5, 7) else F(7)
        else:
            base = F(8)
        if s:
            base += 0 if cyc_auth(A, 5, 7) else 1
        h[m] = base
    return h

def elemental_violations(h, nv):
    full = (1 << nv) - 1
    worst = []
    for i in range(nv):
        val = h[full] - h[full & ~(1 << i)]
        if val < 0:
            worst.append(("H", i, val))
    for i, j in combinations(range(nv), 2):
        rest = [t for t in range(nv) if t not in (i, j)]
        for r in range(len(rest) + 1):
            for K in combinations(rest, r):
                km = bits(*K)
                val = h[km | 1 << i] + h[km | 1 << j] - h[km | 1 << i | 1 << j] - h[km]
                if val < 0:
                    worst.append(("I", i, j, K, val))
    return worst

for name, z in (("z=0", [F(0)] * 7), ("z=1/4", [F(1, 4)] * 7),
                ("z=1/2 on {0,2,4}", [F(1, 2) if t in (0, 2, 4) else F(0) for t in range(7)]),
                ("z=(bad) 1/2 on {0,1}", [F(1, 2) if t in (0, 1) else F(0) for t in range(7)])):
    v = elemental_violations(face_point(z), 8)
    print(f"  {name:22s}: elemental violations = {len(v)}")

print("\n=== Section 7: Double Markov premises (11) at the face (any z)")
h = face_point([F(1, 4)] * 7)
A_, B_, C_ = bits(1, 2, 4, 6), bits(0, 1, 2, 4), bits(1, 2, 4, 5)
def Ival(h, a, b, c):
    return h[a | c] + h[b | c] - h[a | b | c] - h[c]
print("  I(XA;XB|XC) =", Ival(h, A_, B_, C_), "  I(XA;XC|XB) =", Ival(h, A_, C_, B_))
print("  mask 90 = Q+2 for Q = mask 86:",
      bits(*[(i + 2) % 7 for i in setbits(86)]) == 90)

# =====================================================================
print("\n=== Appendix F: nine-inequality identity for cyclic (j+2, 2j+2)")
def appF(j):
    n = 2 * j + 2
    P = set(range(n))
    iv = lambda a, b: set(range(a, b + 1))
    m = lambda s: bits(*[x % n for x in s])
    rows = [
        ("S", {0}, iv(1, j + 1), 1, 0),
        ("S", {0}, iv(1, j) | {n - 1}, 1, 0),
        ("S", {0}, P - {0, j, j + 2}, 2, 0),
        ("S", iv(0, j + 1), iv(1, j + 2), 1, 1),
        ("S", iv(0, j) | {j + 2}, iv(1, j) | {j + 2, n - 1}, 1, 0),
        ("S", iv(0, j + 2), {0} | iv(2, n - 2), 1, 1),
        ("S", iv(0, j + 1) | {j + 3}, {0} | iv(2, n - 2), 1, 1),
        ("S", P - {j + 1, n - 1}, P - {j - 1, n - 1}, 2, 0),
        ("M", P - {j + 1, n - 1}, P - {n - 1}, 4, 1),
    ]
    total = Ex()
    ok_auth = True
    for kind, A, B, w, strong in rows:
        a, b = m(A), m(B)
        if kind == "S":
            e = Ex().add(H(a)).add(H(b)).add(H(a | b), -1).add(H(a & b), -1)
            if strong:
                ok_auth &= cyc_auth(a, j + 2, n) and cyc_auth(b, j + 2, n) \
                           and not cyc_auth(a & b, j + 2, n)
        else:
            ok_auth &= (a & b) == a
            e = Ex().add(H(b)).add(H(a), -1)
            ok_auth &= (not cyc_auth(a, j + 2, n)) and cyc_auth(b, j + 2, n)
        total.add(e, w)
    red = reduce(total, lambda mm: (dihedral_canon(mm, n), 0))
    left = red.clean()
    return left, ok_auth

for j in range(3, 11):
    left, ok = appF(j)
    want = {1: F(4)}  # 4 * h({0})
    print(f"  j={j:2d} (n={2*j+2:2d}): sum w_r expr_r = {dict((tuple(setbits(k)), str(v)) for k, v in left.items())}"
          f"  -> identity {'OK' if left == want else 'FAILS'}, authorization premises {'OK' if ok else 'FAIL'}")

# =====================================================================
def run_certificate(title, nshare, Slab, Wlab, auth, sym_canon, Eset, xset, yset, aset,
                    table, target, extra_rule):
    allm = (1 << (Wlab + 1)) - 1
    Em, xm, ym, am = bits(*Eset), bits(*xset), bits(*yset), bits(*aset)
    xy = xm | ym
    sharemask = (1 << nshare) - 1
    free_left = set()
    def canon(m):
        if m >> Wlab & 1:
            m |= Em
        if (m & xy) == xy:
            m &= ~(1 << Wlab)
        const = 0
        if m >> Slab & 1:
            A = m & sharemask
            if auth(A):
                m &= ~(1 << Slab)
            elif not m >> Wlab & 1:
                m &= ~(1 << Slab)
                const = 1
            elif extra_rule and not auth(A | xy):
                m &= ~(1 << Slab)
                const = 1
        if m == (1 << Slab):
            return 0, 1
        if not (m >> Wlab & 1) and not (m >> Slab & 1):
            m = sym_canon(m)
        return m, const
    tot = Ex()
    for term, w in (table or []):
        tot.add(term, w)
    # L = 5/2 D + 1/4 J - r - e
    W = 1 << Wlab
    D = Ex().add(I(am, xm, ym)).add(I(am, ym, xm))
    J = I(xm, ym, Em)
    r = I(am, xy, W)
    e = Ex().add(Hcond(W, xm)).add(Hcond(W, ym))
    L = Ex().add(D, F(5, 2)).add(J, F(1, 4)).add(r, -1).add(e, -1)
    return tot, L, canon, allm

def parse_table(rows, allm):
    out = []
    for spec, w in rows:
        if spec[0] == "H":
            i = spec[1]
            out.append((Hcond(1 << i, allm & ~(1 << i)), w))
        else:
            _, i, j, m = spec
            out.append((I(1 << i, 1 << j, m), w))
    return out

def finish(title, tot, L, wL, canon, target):
    total = Ex().add(tot).add(L, wL)
    red = reduce(total, canon)
    left = red.clean()
    print(f"  {title}: residual coordinates = { {tuple(setbits(k)): str(v) for k, v in left.items()} }, constant = {red.k}")
    ok = left == target[0] and red.k == target[1]
    print(f"  -> identity {'HOLDS' if ok else 'DOES NOT HOLD'} (target: {target[2]})")
    return ok

print("\n=== Appendix B: identity (22) for cyclic (5,7); labels 0-6 shares, 7=S, 8=W")
tabB = [
    (("H", 3), F(4, 33)),
    (("I", 0, 1, 176), F(5, 66)), (("I", 0, 1, 160), F(1, 33)), (("I", 0, 1, 128), F(1)),
    (("I", 0, 1, 100), F(5, 22)), (("I", 0, 2, 248), F(13, 33)), (("I", 0, 2, 162), F(5, 33)),
    (("I", 0, 2, 130), F(43, 66)), (("I", 0, 2, 74), F(1, 6)), (("I", 0, 3, 224), F(14, 33)),
    (("I", 0, 3, 194), F(5, 22)), (("I", 0, 3, 132), F(13, 66)),
    (("I", 0, 3, 70), F(13, 33)), (("I", 0, 5, 414), F(4, 33)), (("I", 0, 8, 250), F(4, 33)),
    (("I", 1, 8, 245), F(4, 33)), (("I", 1, 8, 237), F(25, 33)), (("I", 3, 5, 278), F(4, 33)),
    (("I", 3, 8, 86), F(2, 33)), (("I", 3, 8, 82), F(2, 33)), (("I", 3, 8, 1), F(4, 33)),
    (("I", 5, 8, 222), F(4, 33)), (("I", 6, 7, 286), F(4, 33)),
]
for extra in (False, True):
    tot, L, canon, allm = run_certificate(
        "B", 7, 7, 8, lambda A: cyc_auth(A, 5, 7), lambda m: dihedral_canon(m, 7),
        (1, 2, 4), (0, 1, 2, 4), (1, 2, 4, 5), (1, 2, 4, 6), None, None, extra)
    tot = Ex()
    for term, w in parse_table(tabB, allm):
        tot.add(term, w)
    finish(f"stated rules{' + S-indep rule' if extra else ''}", tot, L, F(4, 33), canon,
           ({1: F(1)}, F(-50, 33), "h1 - 50/33"))

print("\n=== Appendix C: identity (24) for six-participant minor; labels 0-5 shares, 6=S, 7=W")
def lam_auth(A):
    R = 0b111111
    miss = R & ~A
    return any((miss & ~((1 << i) | (1 << (i + 1)))) == 0 for i in range(5))
def refl(m):
    mm = 0
    for i in setbits(m):
        mm |= 1 << (5 - i)
    return min(m, mm)
tabC = [
    (("H", 0), F(1, 3)), (("H", 5), F(14, 33)),
    (("I", 0, 1, 80), F(2, 33)), (("I", 0, 1, 64), F(5, 11)), (("I", 0, 1, 48), F(2, 33)),
    (("I", 0, 2, 248), F(4, 33)), (("I", 0, 2, 120), F(1, 3)), (("I", 0, 2, 66), F(2, 33)),
    (("I", 0, 2, 10), F(1, 3)), (("I", 0, 3, 118), F(2, 33)), (("I", 0, 3, 66), F(13, 33)),
    (("I", 0, 3, 48), F(8, 33)), (("I", 0, 4, 96), F(10, 33)), (("I", 0, 5, 152), F(2, 33)),
    (("I", 0, 5, 94), F(8, 33)), (("I", 0, 5, 64), F(10, 33)),
    (("I", 0, 5, 24), F(5, 33)), (("I", 0, 7, 110), F(5, 11)), (("I", 1, 2, 64), F(2, 33)),
    (("I", 1, 3, 113), F(2, 33)), (("I", 1, 3, 64), F(2, 11)), (("I", 1, 6, 184), F(4, 33)),
    (("I", 2, 3, 82), F(2, 33)), (("I", 2, 3, 80), F(2, 11)), (("I", 2, 5, 152), F(2, 33)),
    (("I", 2, 7, 122), F(4, 33)), (("I", 3, 7, 118), F(8, 33)), (("I", 5, 7, 26), F(4, 33)),
    (("I", 5, 7, 20), F(2, 33)), (("I", 5, 7, 17), F(2, 33)),
]
for extra in (False, True):
    tot, L, canon, allm = run_certificate(
        "C", 6, 6, 7, lam_auth, refl,
        (3, 4), (2, 3, 4), (0, 3, 4), (1, 3, 4), None, None, extra)
    tot = Ex()
    for term, w in parse_table(tabC, allm):
        tot.add(term, w)
    finish(f"stated rules{' + S-indep rule' if extra else ''}", tot, L, F(4, 33), canon,
           ({1: F(25, 33), 4: F(8, 33)}, F(-50, 33), "(25/33)h0 + (8/33)h2 - 50/33"))
