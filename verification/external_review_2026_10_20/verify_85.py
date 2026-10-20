# Independent rebuild of the paper's Section 3-4 scheme from its text only.
# Checks: graph scheme for complement of C7, Table 1 determinants,
# then the orthogonal-code dual realizing the cyclic (5,7) rule.
import itertools, sys

P = 17
N = 7

def rank_mod(rows, p=P):
    rows = [list(r) for r in rows if any(x % p for x in r)]
    if not rows:
        return 0
    m = len(rows[0])
    r = 0
    for c in range(m):
        piv = None
        for i in range(r, len(rows)):
            if rows[i][c] % p:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][c], p - 2, p)
        rows[r] = [(x * inv) % p for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] % p:
                f = rows[i][c]
                rows[i] = [(a - f * b) % p for a, b in zip(rows[i], rows[r])]
        r += 1
        if r == len(rows):
            break
    return r

def det_mod(mat, p=P):
    mat = [list(x % p for x in row) for row in mat]
    n = len(mat)
    det = 1
    for c in range(n):
        piv = None
        for i in range(c, n):
            if mat[i][c]:
                piv = i
                break
        if piv is None:
            return 0
        if piv != c:
            mat[c], mat[piv] = mat[piv], mat[c]
            det = -det
        det = det * mat[c][c] % p
        inv = pow(mat[c][c], p - 2, p)
        for i in range(c + 1, n):
            if mat[i][c]:
                f = mat[i][c] * inv % p
                mat[i] = [(a - f * b) % p for a, b in zip(mat[i], mat[c])]
    return det % p

def nullspace_mod(rows, ncols, p=P):
    # rows: list of length-ncols vectors; returns basis of {x : rows.x = 0}
    A = [list(r) for r in rows]
    pivcols = []
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, len(A)):
            if A[i][c] % p:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = pow(A[r][c], p - 2, p)
        A[r] = [(x * inv) % p for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] % p:
                f = A[i][c]
                A[i] = [(a - f * b) % p for a, b in zip(A[i], A[r])]
        pivcols.append(c)
        r += 1
    free = [c for c in range(ncols) if c not in pivcols]
    basis = []
    for fc in free:
        x = [0] * ncols
        x[fc] = 1
        for i, pc in enumerate(pivcols):
            x[pc] = (-A[i][fc]) % p
        basis.append(x)
    return basis

def info(secret_rows, part_rows, A):
    rows = [r for i in A for r in part_rows[i]]
    k = rank_mod(secret_rows)
    return k + rank_mod(rows) - rank_mod(secret_rows + rows)

# ---- atoms (Section 3.1) ----
atoms = [frozenset({i, (i + 2) % N, (i + 4) % N}) for i in range(N)] + \
        [frozenset({i, (i + 3) % N}) for i in range(N)]

def comps_after_removal(removed):
    rem = [v for v in range(N) if v not in removed]
    seen, comps = set(), []
    for v in rem:
        if v in seen:
            continue
        comp, stack = set(), [v]
        while stack:
            u = stack.pop()
            if u in comp:
                continue
            comp.add(u)
            for w in ((u + 1) % N, (u - 1) % N):
                if w not in removed and w not in comp:
                    stack.append(w)
        seen |= comp
        comps.append(comp)
    comps.sort(key=min)
    return comps

c = {}
for a, at in enumerate(atoms):
    cs = comps_after_removal(at)
    assert len(cs) == (3 if a < 7 else 2), (a, cs)
    for lab, comp in enumerate(cs):
        for i in comp:
            c[(a, i)] = lab

def v(a):
    x = a + 1
    return [pow(x, k, P) for k in range(1, 6)]

avail = {i: [a for a in range(14) if i not in atoms[a]] for i in range(N)}
assert all(len(avail[i]) == 9 for i in range(N))

# ---- shares (equation 6) ----
# input vector = (S in F^5, Z in F^13); Z coords = atoms 0..12 (atom 13 dropped)
def unit_Z(a):
    z = [0] * 13
    if a < 13:
        z[a] = 1
    return z

share_rows = {}
for i in range(N):
    b = max(avail[i])
    rows = []
    for a in avail[i]:
        if a == b:
            continue
        sec = [(c[(a, i)] * va - c[(b, i)] * vb) % P for va, vb in zip(v(a), v(b))]
        za, zb = unit_Z(a), unit_Z(b)
        rnd = [(x - y) % P for x, y in zip(za, zb)]
        rows.append(sec + rnd)
    assert len(rows) == 8
    share_rows[i] = rows

secret_rows = [[1 if j == k else 0 for j in range(18)] for k in range(5)]

def adjacent(i, j):
    return (i - j) % N in (1, N - 1)

def graph_auth(A):  # complement of C7: contains a pair nonadjacent in C7
    return any(not adjacent(i, j) for i, j in itertools.combinations(A, 2))

def cyclic_auth(A, k=5, n=N):
    s = set(A)
    return any(all((t + d) % n in s for d in range(k)) for t in range(n))

bad = 0
for m in range(1 << N):
    A = [i for i in range(N) if m >> i & 1]
    I = info(secret_rows, share_rows, A)
    want = 5 if graph_auth(A) else 0
    if I != want:
        bad += 1
        print("GRAPH FAIL", A, I, want)
print("graph scheme: coalitions checked = 128, failures =", bad)
print("share ranks:", [rank_mod(share_rows[i]) for i in range(N)])
# ranks quoted in Section 4.1
def ranks(A):
    rows = [r for i in A for r in share_rows[i]]
    return rank_mod(rows), rank_mod([r[5:] for r in rows])
print("singleton (full, rand):", ranks([0]), " adjacent pair:", ranks([0, 1]),
      " nonadjacent pair:", ranks([0, 2]))

# ---- Table 1 determinants (equation 7) ----
table1 = {(0,2):14,(0,3):12,(0,4):9,(0,5):5,(1,3):8,(1,4):7,(1,5):15,(1,6):3,
          (2,4):11,(2,5):6,(2,6):4,(3,5):11,(3,6):5,(4,6):1}
prod = 1
mism = 0
for (i, j), want in sorted(table1.items()):
    L = sorted(set(avail[i]) & set(avail[j]))
    assert len(L) == 6
    b = max(L)
    mat = []
    for a in L:
        if a == b:
            continue
        mat.append([((c[(a, i)] - c[(a, j)]) * va - (c[(b, i)] - c[(b, j)]) * vb) % P
                    for va, vb in zip(v(a), v(b))])
    d = det_mod(mat)
    prod = prod * d % P
    if d != want:
        mism += 1
    print(f"pair {i},{j}: det={d:2d} paper={want:2d} {'OK' if d == want else 'MISMATCH'}")
print("Table 1 mismatches:", mism, " product mod 17 =", prod, "(paper: 11)")

# ---- orthogonal-code dual (Section 4.2) ----
cols = [r for r in secret_rows] + [r for i in range(N) for r in share_rows[i]]
# generator matrix G: 18 x 61, column t = cols[t]
G = [[cols[t][s] for t in range(len(cols))] for s in range(18)]
print("rank of generator (dim C) =", rank_mod(G), "of", len(cols), "coordinates")
Nb = nullspace_mod(G, len(cols))
print("dim C-perp =", len(Nb))
# dual scheme: functional for coordinate t is column t of Nb
def col(t):
    return [Nb[s][t] for s in range(len(Nb))]
d_secret = [col(t) for t in range(5)]
d_parts = {i: [col(5 + 8 * i + q) for q in range(8)] for i in range(N)}
print("dual dealer rank =", rank_mod(d_secret), " dual share ranks =",
      [rank_mod(d_parts[i]) for i in range(N)])
bad = 0
for m in range(1 << N):
    A = [i for i in range(N) if m >> i & 1]
    I = info(d_secret, d_parts, A)
    want = 5 if cyclic_auth(A) else 0
    if I != want:
        bad += 1
        print("DUAL FAIL", A, I, want)
print("dual scheme for cyclic (5,7): coalitions checked = 128, failures =", bad)
print("randomness dimension of dual =", len(Nb) - 5)
