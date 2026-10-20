# Independent rebuild of the Section 13 constructions from the paper's text.
# For each: build the graph scheme, verify it, take the orthogonal-code dual,
# verify the dual realizes the original cyclic (k,n) rule.
# Verification uses minimal authorized + maximal unauthorized sets
# (mutual information is monotone in the coalition, so this is complete).
import itertools

def rank_mod(rows, p):
    rows = [list(x % p for x in r) for r in rows if any(x % p for x in r)]
    if not rows:
        return 0
    m = len(rows[0])
    r = 0
    for c in range(m):
        piv = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][c], p - 2, p)
        rows[r] = [(x * inv) % p for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                f = rows[i][c]
                rows[i] = [(a - f * b) % p for a, b in zip(rows[i], rows[r])]
        r += 1
        if r == len(rows):
            break
    return r

def nullspace_mod(rows, ncols, p):
    A = [list(x % p for x in r) for r in rows]
    pivcols, r = [], 0
    for c in range(ncols):
        piv = next((i for i in range(r, len(A)) if A[i][c]), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = pow(A[r][c], p - 2, p)
        A[r] = [(x * inv) % p for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c]:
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

def info(sec, parts, mask, p):
    rows = [r for i in range(len(parts)) if mask >> i & 1 for r in parts[i]]
    return rank_mod(sec, p) + rank_mod(rows, p) - rank_mod(sec + rows, p)

def verify(n, sec, parts, is_auth, k, p, label):
    auth = [is_auth(m) for m in range(1 << n)]
    for m in range(1 << n):  # monotone sanity
        for i in range(n):
            if auth[m] and not auth[m | 1 << i]:
                raise SystemExit("non-monotone rule " + label)
    mins = [m for m in range(1 << n) if auth[m] and
            all(not auth[m & ~(1 << i)] for i in range(n) if m >> i & 1)]
    maxs = [m for m in range(1 << n) if not auth[m] and
            all(auth[m | 1 << i] for i in range(n) if not m >> i & 1)]
    bad = 0
    for m in mins:
        if info(sec, parts, m, p) != k:
            bad += 1
    for m in maxs:
        if info(sec, parts, m, p) != 0:
            bad += 1
    srank = rank_mod(sec, p)
    shares = [rank_mod(parts[i], p) for i in range(n)]
    print(f"{label}: secret dim {srank}, share dims {sorted(set(shares))}, "
          f"min-auth {len(mins)}, max-unauth {len(maxs)}, failures {bad}, "
          f"ratio {max(shares)}/{srank}")
    return bad

def dual(sec, parts, p):
    cols = list(sec) + [r for part in parts for r in part]
    dimin = len(cols[0])
    G = [[cols[t][s] for t in range(len(cols))] for s in range(dimin)]
    Nb = nullspace_mod(G, len(cols), p)
    col = lambda t: [Nb[s][t] for s in range(len(Nb))]
    k = len(sec)
    dsec = [col(t) for t in range(k)]
    dparts, pos = [], k
    for part in parts:
        dparts.append([col(pos + q) for q in range(len(part))])
        pos += len(part)
    print(f"   dual code dim {len(Nb)}, randomness dim {len(Nb) - rank_mod(dsec, p)}")
    return dsec, dparts

def cyclic_auth(k, n):
    def f(m):
        return any(all(m >> ((t + d) % n) & 1 for d in range(k)) for t in range(n))
    return f

def graph_auth(n, edges):
    E = [(1 << u) | (1 << v) for u, v in edges]
    def f(m):
        return any(m & e == e for e in E)
    return f

def circulant_edges(n, diffs):
    es = set()
    for u in range(n):
        for d in diffs:
            v = (u + d) % n
            if v != u:
                es.add((min(u, v), max(u, v)))
    return sorted(es)

class Builder:
    """Linear scheme: inputs = k secret coords + one mask per block."""
    def __init__(self, n, k, nblocks, p):
        self.n, self.k, self.nb, self.p = n, k, nblocks, p
        self.dim = k + nblocks
        self.parts = [[] for _ in range(n)]
    def give(self, vertex, block, secret_coeffs):
        row = [0] * self.dim
        for i, c in enumerate(secret_coeffs):
            row[i] = c % self.p
        row[self.k + block] = 1
        self.parts[vertex].append(row)
    def sec(self):
        return [[1 if j == i else 0 for j in range(self.dim)] for i in range(self.k)]

total_bad = 0

# ---- Section 13.2: cost-2 cover, n = 2j+3, k = j+3, j = 3,4,5 ----
for j in (3, 4, 5):
    n, k, p = 2 * j + 3, j + 3, 17
    diffs = [j, j + 1, j + 2, j + 3]
    edges = circulant_edges(n, diffs)
    B = Builder(n, 2, n, p)
    cover = {e: set() for e in edges}
    for t in range(n):
        At = [t % n, (t - 2) % n]
        Bt = [(t + j) % n, (t + j + 1) % n]
        for u in At:
            for w in Bt:
                assert (min(u, w), max(u, w)) in cover, "block side pair not an edge"
                cover[(min(u, w), max(u, w))].add(t)
        for u in At:
            B.give(u, t, [0, 0])
        for w in Bt:
            B.give(w, t, [1, t])
    assert all(len(s) == 2 for s in cover.values()), "edge not covered twice"
    print(f"\n13.2 cover j={j}: graph on Z{n} diffs {diffs}")
    total_bad += verify(n, B.sec(), B.parts, graph_auth(n, edges), 2, p, "  graph scheme")
    ds, dp = dual(B.sec(), B.parts, p)
    total_bad += verify(n, ds, dp, cyclic_auth(k, n), 2, p, f"  dual = cyclic ({k},{n})")

# ---- Section 13.3: (6,9) at 7/4 on C9(1,3), then relabel v -> 2v ----
n, k, p = 9, 6, 17
edges = circulant_edges(n, [1, 3])
B = Builder(n, 4, 15, p)
y = lambda b: [1, b, b * b, b ** 3]
b = 0
for t in range(9):
    first = [t % 9, (t + 2) % 9]
    second = [(t - 1) % 9, (t + 1) % 9, (t + 3) % 9]
    for u in first:
        for w in second:
            assert (min(u, w), max(u, w)) in edges
        B.give(u, b, [0, 0, 0, 0])
    for w in second:
        B.give(w, b, y(b))
    b += 1
for rep in range(2):
    for t in range(3):
        tri = [t, t + 3, t + 6]
        for lab, vtx in enumerate(tri, start=1):
            B.give(vtx, b, [lab * c for c in y(b)])
        b += 1
assert b == 15
print("\n13.3 (6,9): graph C9(1,3)")
total_bad += verify(n, B.sec(), B.parts, graph_auth(n, edges), 4, p, "  graph scheme")
ds, dp = dual(B.sec(), B.parts, p)
# graph vertex 2v plays original participant v
dp_orig = [dp[(2 * v) % 9] for v in range(9)]
total_bad += verify(n, ds, dp_orig, cyclic_auth(6, 9), 4, p, "  dual = cyclic (6,9)")

# ---- Section 13.4: path-and-square on H_j, j = 3 (F17), j = 4 (F23) ----
for j, p in ((3, 17), (4, 23)):
    m_ = j + 1
    n = 2 * m_
    k = j + 2
    edges = circulant_edges(n, [j, m_])
    blocks = []
    for t in range(n):
        blocks.append(([t % n], [(t - j) % n, (t + j) % n]))
    for rep in range(2):
        for t in range(m_):
            blocks.append(([t % n, (t + j + m_) % n], [(t + j) % n, (t + m_) % n]))
    assert len(blocks) == 2 * n
    B = Builder(n, 4, 2 * n, p)
    for bi, (s1, s2) in enumerate(blocks):
        for u in s1:
            for w in s2:
                assert (min(u, w), max(u, w)) in edges
        for u in s1:
            B.give(u, bi, [0, 0, 0, 0])
        for w in s2:
            B.give(w, bi, y(bi))
    print(f"\n13.4 path-and-square j={j}: H_j on Z{n}, F{p}")
    total_bad += verify(n, B.sec(), B.parts, graph_auth(n, edges), 4, p, "  graph scheme")
    ds, dp = dual(B.sec(), B.parts, p)
    total_bad += verify(n, ds, dp, cyclic_auth(k, n), 4, p, f"  dual = cyclic ({k},{n})")

print("\nTOTAL FAILURES:", total_bad)
