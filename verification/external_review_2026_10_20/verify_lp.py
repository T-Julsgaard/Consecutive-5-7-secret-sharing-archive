# Re-solve the Shannon LP bounds the paper quotes but only stores in its private repo.
# LP: minimise the largest share entropy over Gamma-polymatroids with H(S)=1,
# all elemental Shannon inequalities, perfectness substituted, profile symmetrised.
import sys, time
import numpy as np
import scipy.sparse as sp
from scipy.optimize import linprog
from fractions import Fraction

def cyc_auth(k, n):
    wins = [sum(1 << ((t + d) % n) for d in range(k)) for t in range(n)]
    return lambda m: any(m & w == w for w in wins)

def path_auth_gap(n, gap):  # minimal authorized R \ {i..i+gap-1}
    R = (1 << n) - 1
    holes = [sum(1 << (i + d) for d in range(gap)) for i in range(n - gap + 1)]
    return lambda m: any((R & ~m) & ~h == 0 for h in holes)

def dihedral(n):
    return [(lambda i, r=r, s=s: (s * i + r) % n) for r in range(n) for s in (1, -1)]

def reflection(n):
    return [lambda i: i, lambda i: n - 1 - i]

def solve(n, auth, group, label, expect=None):
    t0 = time.time()
    nl = n + 1
    S = n
    full_share = (1 << n) - 1
    perms = [[g(i) for i in range(n)] for g in group]
    var_of = [-1] * (1 << n)
    nvar = 0
    canon_idx = {}
    for m in range(1, 1 << n):
        best = None
        for pm in perms:
            mm = 0
            x = m
            i = 0
            while x:
                if x & 1:
                    mm |= 1 << pm[i]
                x >>= 1
                i += 1
            if best is None or mm < best:
                best = mm
        if best not in canon_idx:
            canon_idx[best] = nvar
            nvar += 1
        var_of[m] = canon_idx[best]
    authv = [auth(m) for m in range(1 << n)]
    T = nvar  # extra variable t = max share entropy
    def coord(mask):
        A = mask & full_share
        const = 1 if (mask >> S & 1) and not authv[A] else 0
        return (var_of[A] if A else -1), const
    R, C, V, B = [], [], [], []
    row = 0
    def add(terms):
        nonlocal row
        d, c0 = {}, 0
        for mask, cf in terms:
            v, c = coord(mask)
            if v >= 0:
                d[v] = d.get(v, 0) + cf
            c0 += cf * c
        d = {k: x for k, x in d.items() if x}
        if not d:
            if c0 < 0:
                raise SystemExit("infeasible constant row")
            return
        for k, x in d.items():   # sum x h + c0 >= 0  ->  -sum x h <= c0
            R.append(row); C.append(k); V.append(-x)
        B.append(c0)
        row += 1
    fullm = (1 << nl) - 1
    for i in range(nl):
        add([(fullm, 1), (fullm & ~(1 << i), -1)])
    for i in range(nl):
        for j in range(i + 1, nl):
            rest = [t for t in range(nl) if t not in (i, j)]
            for sub in range(1 << len(rest)):
                K = 0
                for b, t in enumerate(rest):
                    if sub >> b & 1:
                        K |= 1 << t
                add([(K | 1 << i, 1), (K | 1 << j, 1), (K | 1 << i | 1 << j, -1), (K, -1)])
    for i in range(n):   # h({i}) - t <= 0
        R.append(row); C.append(var_of[1 << i]); V.append(1)
        R.append(row); C.append(T); V.append(-1)
        B.append(0)
        row += 1
    A = sp.csr_matrix((V, (R, C)), shape=(row, nvar + 1))
    c = np.zeros(nvar + 1)
    c[T] = 1
    res = linprog(c, A_ub=A, b_ub=np.array(B, dtype=float),
                  bounds=[(0, None)] * (nvar + 1), method="highs")
    val = res.fun
    frac = Fraction(val).limit_denominator(200)
    tag = ""
    if expect is not None:
        tag = "  matches paper" if abs(val - float(expect)) < 1e-7 else f"  PAPER SAYS {expect}"
    print(f"{label:34s} vars={nvar:4d} rows={row:7d}  LP optimum = {val:.9f} ~ {frac}{tag}"
          f"  ({time.time() - t0:.1f}s)", flush=True)
    return val

F = Fraction
jobs = [
    ("cyclic (5,7)  [Shannon only]", 7, cyc_auth(5, 7), dihedral(7), F(3, 2)),
    ("six-participant minor Lambda", 6, path_auth_gap(6, 2), reflection(6), None),
    ("cyclic (5,8)", 8, cyc_auth(5, 8), dihedral(8), F(7, 4)),
    ("cyclic (6,9)", 9, cyc_auth(6, 9), dihedral(9), F(7, 4)),
    ("cyclic (6,10)", 10, cyc_auth(6, 10), dihedral(10), F(7, 4)),
    ("cyclic (7,10)", 10, cyc_auth(7, 10), dihedral(10), F(37, 20)),
    ("ten-position path Psi", 10, path_auth_gap(10, 3), reflection(10), F(37, 20)),
    ("cyclic (7,11)", 11, cyc_auth(7, 11), dihedral(11), F(2)),
    ("cyclic (8,11)", 11, cyc_auth(8, 11), dihedral(11), F(37, 20)),
    ("cyclic (9,12)", 12, cyc_auth(9, 12), dihedral(12), F(89, 48)),
    ("cyclic (8,13)", 13, cyc_auth(8, 13), dihedral(13), F(2)),
]
only = sys.argv[1:] or None
for name, n, auth, grp, exp in jobs:
    if only and not any(o in name for o in only):
        continue
    solve(n, auth, grp, name, exp)
