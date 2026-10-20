# Independent review of the piece 10 nonlinear three-share core

20 October 2026. This review checks the actual finite distribution proposed by
the root researcher. It does not import the root's implementation. The separate
checker `research_sprint10/candidates/check_nonlinear_core_review.py` exhaustively
enumerates all 128 source tuples for the m=4 block and all 32 for the m=2 block.

## 1. Distribution and exact decoder/privacy audit

Sample independent uniform S,c in Z_m and independent uniform bits k,i,j. Put

    T=(c,k), U=(S-c mod m,i), V=(S-c-k*g(j) mod m,j),

where g(j)=1+j for m=4 and g(j)=1 for m=2. Write U=(a,i), V=(b,j).
Both possible values g(j) are nonzero in the chosen group.

UT decodes S as a+c. VT decodes S as b+c+k*g(j). Given S,U,V, the difference
a-b is either 0 or g(j), so it uniquely specifies k, after which c=S-a. This
recovers T and the entire dealer source. These identities hold for every source
tuple, not merely with high probability.

To check privacy, replace the independent uniform c by the independent uniform
a=S-c. The pair (U,V) is then obtained from independent a,i,j,k through
V=(a-k*g(j),j), without reference to S. Thus UV is perfectly private. This also
implies privacy of each individual U or V; T is independent of S directly.

For fixed T, S is uniform, so U is uniform independently of T. For fixed T and
j, b is uniform, making V uniform independently of T as well. Given S,T, U
uses only i and V uses only j; hence I(U;V|S,T)=0 exactly. This establishes the
three-participant perfect access structure with minimal authorized sets UT,VT.

The checker verifies all these claims directly through integer projection
multiplicities and decoder evaluations. It also verifies that each of the 16
projections on S,U,V,T is uniform on a support of power-of-two cardinality.

## 2. Exact entropy profiles and tensor match

All quantities below are in bits.

| Quantity | m=4 block | m=2 block | 16 copies of m=4 plus one m=2 |
| --- | ---: | ---: | ---: |
| H(S) | 2 | 1 | 33 |
| H(U)=H(V)=H(T) | 3 | 2 | 50 |
| H(UV) | 5 | 4 | 84 |
| H(UT)=H(VT) | 6 | 4 | 100 |
| H(UVT)=H(SUVT) | 7 | 5 | 117 |
| I(U;V) | 1 | 0 | 16 |

The independent product has precisely ALL 16 endpoint coordinates on S,U,V,T,
not only the entries shown in the table. The checker compares every one with
the restriction of the separately extracted exact conditional endpoint profile
in `local_profile.json`, normalizing by H(S)=33. No enormous tensor support is
enumerated; additivity for independent products proves the entropy calculation.

## 3. Connected support and absence of deterministic common information

In each block the positive UV edges satisfy a-b in {0,g(j)}; i is unrestricted.
For j=0, g(j)=1, so the vertex V=(b,0) links both a=b and a=b+1, for all b in
Z_m. These links connect all U first-coordinates around the cyclic group, and
the i copies share their neighbors. Every j=1 V vertex is attached to these
vertices. Thus the full bipartite UV support graph is connected. The exhaustive
checker independently confirms connectivity by breadth-first search.

The independent product's support graph is also connected. A two-step walk can
move one U coordinate along any factor's connected U-side two-step graph while
the remaining coordinates return to their starting vertices by backtracking.
Repeating these moves reaches any product U vertex; every product V vertex is
adjacent to a U vertex. This proves tensor connectivity analytically.

A variable that is simultaneously a deterministic function of U and of V must
be constant on each support component. Consequently this actual endpoint
marginal has no nonconstant deterministic common function despite I(U;V)=16
bits. This invalidates the proposed replacement of its correlated UV pair by a
16-bit common variable, even after preserving the secret, decoder, reversibility,
conditional Markov, and exact numerical marginal constraints.

It also prevents representing this distribution by linear projections of a
uniform finite-field source, even after bijective local relabeling: such a
representation with positive mutual information would supply a nonzero common
row-space variable. This is a statement about this distribution, not an
efficiency separation for its easy three-participant access structure.

## 4. Crucial limitations and verdict

The construction supplies NO W variable. It therefore has not realized the
four-participant conditional access structure UT,VT,UVW, has not satisfied the
simultaneous UW,VW,TW completion requirements, and has not extended to seven
cyclic shares or produced a scheme with ratio below 8/5. Matching the
S,U,V,T marginal is a genuine distribution-level control, not feasibility of
the entire endpoint profile or its almost-entropic realizability.

Verdict: the root's algebra, all projection entropy values, exact endpoint
marginal match, and support-connectivity claims PASS this independent review.
The example is useful because it removes a specific universal common-part
shortcut at the exact numerical marginal, while leaving W compatibility as a
substantial unresolved global constraint.
