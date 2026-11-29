# Independent adversarial review

Review date: 2026-10-19. Scope: `linalg.py`, `verify_scheme.py`, `make_dual.py`, the 13/8 graph construction and multipartite-family barrier, `entropy/check_certificate.py` and its baseline certificate, and the current report. The reviewer did not edit implementation files or regenerate stored artifacts.

**Outcome: no substantive correctness flaw found in the audited baseline or its stated scope.** The exact 13/8 construction and 3/2 Shannon certificates pass independent checks. This review does not establish that the mathematical problem is solved or that the restricted-family barrier is novel.

## Executed checks

From the repository root, using the Python interpreter documented in `README.md`:

```powershell
python -m unittest discover -s tests -v
python verify_scheme.py graph/baseline_graph_13_8.json constructions/cyclic_5_7_13_8.json
python entropy/check_certificate.py
```

Results: eight core tests passed; both matrices passed all 128 coalition checks; all seven participant ranks are 13 for each matrix; the independent entropy checker passed the exact primal/dual certificate with value 3/2, 74 source inequalities, and 12 positive dual weights. It also checked all 256 secret-and-participant entropy coordinates and all 65,536 pairs of subsets for submodularity.

A third finite-field rank implementation, using **full pivoting in both rows and columns** rather than either implementation in the repository, independently checked both stored matrices on all 128 coalitions. It passed. The original construction's seven minimal-authorized masks were compared directly with the complements of adjacent pairs, and `dual_scheme(graph)` was compared field-by-field against the stored original matrix. Both comparisons passed.

The third checker used this rank function (all input matrices had validated rectangular shape and prime modulus 23):

```python
def exact_rank(rows, p):
    a = [[x % p for x in row] for row in rows]
    if not a:
        return 0
    m, n, k = len(a), len(a[0]), 0
    while k < min(m, n):
        candidates = [(i, j) for i in range(k, m)
                      for j in range(k, n) if a[i][j]]
        if not candidates:
            break
        i, j = candidates[-1]
        a[k], a[i] = a[i], a[k]
        for row in a:
            row[k], row[j] = row[j], row[k]
        inverse = pow(a[k][k], -1, p)
        for i in range(k + 1, m):
            multiplier = a[i][k] * inverse % p
            for j in range(k, n):
                a[i][j] = (a[i][j] - multiplier * a[k][j]) % p
        k += 1
    return k
```

For each matrix and coalition, it evaluated `exact_rank(rows,p) - exact_rank([row[d:] for row in rows],p)` against `d` or `0` using the independently checked access structure.

## Construction proof audit

The graph block profiles are `(vertices, distance-2 edges, distance-3 edges)`:

* K_(2,3): `(5,2,4)`, seven rotations, one copy each.
* K_(1,1,2): `(4,3,2)`, seven rotations, two copies each.

Consequently every graph edge receives `2+2*3=8` or `4+2*2=8` encoded-secret values, and each participant receives `5+2*4=13` coordinates. The 21 distinct evaluation points 1,…,21 lie in F_23; every eight are a nonsingular Vandermonde system for the eight secret coordinates.

In each block a participant in part a receives `r_j+a*t_j`, with an independent uniform mask r_j. Two different parts recover t_j. An independent graph coalition meets at most one part in each block, so its whole view is uniformly masked independently of the secret, even when the encoded values t_j are correlated. This verifies privacy of independent sets, not merely privacy of unauthorized pairs in isolation. For this particular graph independent sets have size at most two, but the block proof itself is more general.

The joint dealer-and-share code has 99 coordinates, dimension 29, and dual dimension 70. The dual dealer projection has dimension eight, leaving 62 independent random coordinates. The RREF step in `dual_scheme` makes the dealer columns an identity block; the remaining generator rows are the randomness. The stored original matrix is therefore a legitimate uniform vector-linear scheme, and its access structure is independently checked rather than inferred solely from a citation.

`verify_scheme.rank` maintains an incremental normalized pivot basis correctly even when a newly found pivot precedes older pivots: those older rows already vanish at that earlier coordinate. Rank subtraction computes mutual information in units of log(23); intermediate leakage dimensions are rejected. Reported length ratio 13/8 agrees with the actual rank ratio because every participant block has rank 13. No issue was found in the rank calculation, nullspace construction, or vector-secret treatment.

## Multipartite barrier audit

I independently enumerated the pieces through restricted-growth assignments of the seven vertices to an excluded class 0 and numbered nonempty parts. A piece is retained when at least two parts occur and no adjacent circle vertices lie in different included parts. This is an alternative enumeration to `multipartite.partitions` and imports none of that module.

It yields **126 labeled pieces**, **18 rotational orbits**, and exactly the 13 profiles in `graph/multipartite_certificate.json`. For every piece the integer inequality

    6*e2 + 7*e3 <= 8*v

holds. Equality occurs only at profiles `(4,3,2)` and `(5,2,4)`. Thus the prices 3/4 and 7/8 are a feasible exact dual solution. The displayed construction attains their sum 13/8. Cyclic averaging is legitimate because rotations preserve the graph and cannot increase the largest participant load; after averaging the objective and both edge-cover constraints have exactly the scaling used in the code.

Disconnected ideal components do not create an omitted improvement within this family: such a component union splits into separate multipartite pieces with the same total participant loads and edge coverage. This argument applies to decompositions through these ideal pieces, and supplies no barrier to arbitrary vector-linear schemes, nonlinear schemes, or constructions using more general weighted pieces.

## Entropy and literature distinctions

The entropy checker does not trust the LP builder's rows: it reconstructs them from elemental-inequality labels and independently constructs all coalition entropies. Its dual inequalities have the correct sign for maximizing minus singleton entropy. The feasible point establishes that **Shannon inequalities alone cannot improve 3/2** for this access structure. It does not establish that the point is entropic, almost entropic, or linearly representable.

The independent readable 3/2 proof in `notes/literature.md` was also checked on all fourteen rotations of its two witness patterns: all 28 strict-submodularity instances have authorized operands and unauthorized intersections. It applies directly to the original structure and hence avoids any nonlinear-duality assumption.

The known Γ93 result gives a separate **linear** lower bound of 8/5 by an induced complement(P6) restriction of the graph dual. This is not an unrestricted lower bound for the original structure. At an attained unrestricted 3/2 endpoint, the readable proof forces all nonadjacent share pairs to be independent; the current Shannon optimal-face exploration suggests still stronger independence. None of these equalities alone is a contradiction. In particular, neither nonattainment nor a failed finite search would establish a uniform improved infimum.

## Limits and follow-up

The numerical bound claims in the checkpoint report are appropriately qualified. The baseline covers one prime field and one explicit vector dimension, which suffices for the upper bound. The prime-field checker deliberately does not implement extension fields; this limits search coverage, not the validity of the exhibited scheme.

The non-Shannon scans and optimal-face range certificates are beyond this baseline review's completed verification scope. A useful next target is a readable or exact common-information certificate for a stronger **linear** bound on the full complement(C7), with arbitrary-entropy conclusions kept separate. A result from such an auxiliary-variable LP must be checked as carefully as the current Shannon certificate before being promoted to a theorem.

