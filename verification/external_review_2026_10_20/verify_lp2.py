# (1) Theorem 5: Shannon + one common-information variable U for (X_B, X_C),
#     B={0,1,2,4}, C={1,2,4,5}, symmetric share profile  -> expect 8/5.
# (2) Lemma 3 / Table 2: with caps H(Xi) <= 3/2, min and max of every orbit coordinate.
import numpy as np
import scipy.sparse as sp
from scipy.optimize import linprog
from fractions import Fraction
from itertools import combinations

n = 7
S, U = 7, 8
wins = [sum(1 << ((t + d) % n) for d in range(5)) for t in range(n)]
auth = lambda m: any(m & w == w for w in wins)

def dih_canon(m):
    best = None
    for r in range(n):
        for s in (1, -1):
            mm = 0
            for i in range(n):
                if m >> i & 1:
                    mm |= 1 << ((s * i + r) % n)
            best = mm if best is None or mm < best else best
    return best

def build(nlabels, symmetric):
    idx = {}
    def var(key):
        if key not in idx:
            idx[key] = len(idx)
        return idx[key]
    share = (1 << n) - 1
    def coord(mask):
        if mask == 0:
            return None, 0
        if nlabels > 8 and mask >> U & 1:
            return var(("U", mask)), 0
        A = mask & share
        const = 1 if (mask >> S & 1) and not auth(A) else 0
        if A == 0:
            return None, const
        key = ("s", dih_canon(A) if symmetric else A)
        return var(key), const
    return coord, var, idx

def elemental(nl):
    full = (1 << nl) - 1
    for i in range(nl):
        yield [(full, 1), (full & ~(1 << i), -1)]
    for i, j in combinations(range(nl), 2):
        rest = [t for t in range(nl) if t not in (i, j)]
        for r in range(len(rest) + 1):
            for K in combinations(rest, r):
                k = sum(1 << t for t in K)
                yield [(k | 1 << i, 1), (k | 1 << j, 1), (k | 1 << i | 1 << j, -1), (k, -1)]

def assemble(coord, ineqs, eqs):
    rows_ub, rows_eq = [], []
    for terms, store in [(t, rows_ub) for t in ineqs] + [(t, rows_eq) for t in eqs]:
        d, c0 = {}, 0
        for mask, cf in terms:
            v, c = coord(mask)
            if v is not None:
                d[v] = d.get(v, 0) + cf
            c0 += cf * c
        d = {k: x for k, x in d.items() if x}
        if d:
            store.append((d, c0))
    return rows_ub, rows_eq

def to_mats(rows, nv, sign):
    R, C, V, B = [], [], [], []
    for r, (d, c0) in enumerate(rows):
        for k, x in d.items():
            R.append(r); C.append(k); V.append(sign * x)
        B.append(-sign * c0 if sign == 1 else c0)
    return sp.csr_matrix((V, (R, C)), shape=(len(rows), nv)), np.array(B, float)

# ---------------- (1) Theorem 5 ----------------
coord, var, idx = build(9, True)
Bm, Cm, Um = 0b0010111, 0b0110110, 1 << U
eqs = [
    [(Um | Bm, 1), (Bm, -1)],                       # H(U|X_B) = 0
    [(Um | Cm, 1), (Cm, -1)],                       # H(U|X_C) = 0
    [(Um, 1), (Bm, -1), (Cm, -1), (Bm | Cm, 1)],    # H(U) = I(X_B;X_C)
]
ub, eq = assemble(coord, list(elemental(9)), eqs)
for k in range(n):
    coord(1 << k)
nv = len(idx)
# ub rows: sum d h + c0 >= 0  ->  -d h <= c0
Aub, bub = to_mats(ub, nv, -1)
# eq rows: sum d h + c0 = 0  ->  d h = -c0
Req, Ceq, Veq, beq = [], [], [], []
for r, (d, c0) in enumerate(eq):
    for k, x in d.items():
        Req.append(r); Ceq.append(k); Veq.append(x)
    beq.append(-c0)
Aeq = sp.csr_matrix((Veq, (Req, Ceq)), shape=(len(eq), nv))
c = np.zeros(nv)
c[idx[("s", dih_canon(1))]] = 1
res = linprog(c, A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=np.array(beq, float),
              bounds=[(0, None)] * nv, method="highs")
print(f"Theorem 5 LP (Shannon + common information for X_B,X_C): optimum = {res.fun:.9f}"
      f" ~ {Fraction(res.fun).limit_denominator(100)}  (paper: 8/5)")
# control: drop the common-information equality -> should fall back to 3/2
res2 = linprog(c, A_ub=Aub, b_ub=bub, A_eq=Aeq[:2], b_eq=np.array(beq[:2], float),
               bounds=[(0, None)] * nv, method="highs")
print(f"  control without H(U)=I(X_B;X_C): optimum = {res2.fun:.9f}"
      f" ~ {Fraction(res2.fun).limit_denominator(100)}")

# ---------------- (2) Lemma 3 / Table 2 ----------------
coord, var, idx = build(8, False)
ub, _ = assemble(coord, list(elemental(8)), [])
for m in range(1, 1 << n):
    coord(m)
nv = len(idx)
Aub, bub = to_mats(ub, nv, -1)
caps = sp.lil_matrix((n, nv))
for k in range(n):
    caps[k, idx[("s", 1 << k)]] = 1
Aall = sp.vstack([Aub, caps.tocsr()])
ball = np.concatenate([bub, np.full(n, 1.5)])
Bmasks = {43, 45, 53, 85, 86, 90, 106}
reps = sorted({dih_canon(m) for m in range(1, 1 << n)})
def table2(m):
    k = bin(m).count("1")
    if k <= 3: return Fraction(3, 2) * k
    if k == 4: return "[11/2, 6]" if m in Bmasks else Fraction(6)
    if k == 5: return Fraction(15, 2) if auth(m) else Fraction(7)
    return Fraction(8)
allok = True
for m in reps:
    cc = np.zeros(nv)
    cc[idx[("s", m)]] = 1
    lo = linprog(cc, A_ub=Aall, b_ub=ball, bounds=[(0, None)] * nv, method="highs").fun
    hi = -linprog(-cc, A_ub=Aall, b_ub=ball, bounds=[(0, None)] * nv, method="highs").fun
    lo_f, hi_f = Fraction(lo).limit_denominator(100), Fraction(hi).limit_denominator(100)
    want = table2(m)
    got = str(lo_f) if lo_f == hi_f else f"[{lo_f}, {hi_f}]"
    ok = (got == str(want)) if not isinstance(want, str) else (got == "[11/2, 6]")
    allok &= ok
    print(f"  orbit {sorted(i for i in range(n) if m >> i & 1)!s:22s} forced range {got:10s} Table 2: {want}  {'OK' if ok else 'MISMATCH'}")
print("Lemma 3 / Table 2:", "all 17 orbits match" if allok else "MISMATCH FOUND")
