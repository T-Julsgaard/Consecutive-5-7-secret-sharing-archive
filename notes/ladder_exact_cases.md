# Two more exact cyclic values and a common nine-inequality proof

20 October 2026. This completes the next research priority after the three
exact cases in `notes/exact_six_of_nine.md` and `notes/two_exact_optima.md`.

## Results

    c(5,8) = c(6,10) = 7/4.

Both statements concern arbitrary finite perfect schemes, including
nonlinear schemes and limiting infima. The same value is optimal for
average share entropy. Explicit linear constructions attain it with a
four-coordinate secret and seven coordinates per participant:

| Cyclic instance | Field | Independent random coordinates | All coalitions, graph plus original |
|---|---:|---:|---:|
| (5,8) | F17 | 36 in original scheme | 512 |
| (6,10) | F23 | 46 in original scheme | 2,048 |

At the start of this round, (5,8) was in [7/4,2]. The (6,10) exploratory
Shannon calculation had returned 7/4, without a matching construction.
The 2025 paper's Theorems 9 and 10 report respectively [3/2,2] and
[5/3,2]. Each old upper guarantee drops by 12.5%, and both intervals
are closed. Five additional unrestricted cyclic optima have now been
determined during this chat. The original (5,7) interval is unchanged.

## Common construction: paths and squares

Let j>=2, m=j+1, n=2m, and define the graph H_j on Z/nZ with edge
differences j,m,n-j. It consists of the rim edges t--(t+j) and the
matching edges t--(t+m). For each t use the three-vertex path with sides

    {t} | {t-j,t+j}.

For each t=0,...,m-1 use TWO copies of the square with bipartite sides

    {t,t+j+m} | {t+j,t+m}.

There are n path blocks and n square blocks. Every vertex receives three
path shares and four square shares. Each rim edge belongs to two paths
and two square copies; each matching edge belongs to four square copies.
Thus every vertex has load seven and every edge is covered four times.
These counts hold for every j>=2, independently of the number of vertices.

For a concrete linear realization take a prime p>2n, a secret with four
coordinates, and evaluate its degree-three polynomial at the 2n distinct
block labels b=0,...,2n-1. In block b mask y_b with an independent uniform
R_b, giving R_b to the first side and R_b+y_b to the other. An edge gets
four distinct evaluations and reconstructs by Vandermonde inversion.
An independent set meets at most one side per block; independent masks
make its entire observations secret-independent. Each share has seven
coordinates. This is the standard decomposition method, specialized to
a ladder-type graph, and gives linear graph cost at most 7/4.

When j=3,4, H_j is precisely the cyclic (j+2,2j+2) dual graph. Standard
linear orthogonal-code duality gives the original cyclic scheme without
changing secret or share lengths. The dual code dimension is
(4+7n)-(4+2n)=5n, so it uses 5n-4 random coordinates. The construction
checks every original minimal authorized set against literal consecutive
runs, and the separate rank checker verifies every coalition.

## Why this is not an unrestricted all-j construction

The graph-duality hypothesis from Herranz--Sáez Lemma 12 becomes j<5
when k=j+2. At every j>=5 the set {0,j-1,2j-2} is a counterexample to
graph-only duality: it is independent in H_j, but is authorized in the
original cyclic dual. Its cyclic gaps are j-1,j-1,4, so its complement
contains no j+2 consecutive participants, while all of its pairs fit
inside a j-position interval. Consequently a graph scheme protects this
triple instead of letting it reconstruct. The cover remains valid as a
graph cover; it does not prove the corresponding cyclic upper bound.

Checks cover 49 graph sizes and reject original-rule extrapolations at
j=5,6. The all-size proof is the block count and gap argument above,
not an inference from those finite checks.

## A short common lower proof

In fact nine inequalities prove

    c(j+2,2j+2) >= 7/4,       every j>=3.

For j>=5 this does not improve the reported bound 2-1/(j-1); its purpose
is a short structural proof for the two matched cases j=3,4.

Normalize H(S)=1 and average the ORIGINAL scheme's entropy function over
rotations and reflections. Call the result h, with h(empty)=0 and h({i})=T.
Then T is the original average singleton entropy. Write [a,b] for an
ordinary inclusive interval and P={0,...,n-1}, n=2j+2. Define

    S(A,B)=h(A)+h(B)-h(A union B)-h(A intersect B),
    M(A,B)=h(B)-h(A),                    A subset B.

Ordinary submodularity and monotonicity give S,M>=0. If A and B are
authorized and A intersect B is private, S>=1. If A is private and B is
authorized, M>=1. These stronger versions follow by applying ordinary
Shannon inequalities while retaining the secret, then substituting
perfectness. They assume no linearity and no unrestricted duality.

Use the following rows, with weights w and valid lower constants delta:

| r | Kind | A_r | B_r | w | delta |
|---|---|---|---|---:|---:|
| 1 | S | {0} | [1,j+1] | 1 | 0 |
| 2 | S | {0} | [1,j] union {n-1} | 1 | 0 |
| 3 | S | {0} | P minus {0,j,j+2} | 2 | 0 |
| 4 | S | [0,j+1] | [1,j+2] | 1 | 1 |
| 5 | S | [0,j] union {j+2} | [1,j] union {j+2,n-1} | 1 | 0 |
| 6 | S | [0,j+2] | {0} union [2,n-2] | 1 | 1 |
| 7 | S | [0,j+1] union {j+3} | {0} union [2,n-2] | 1 | 1 |
| 8 | S | P minus {j+1,n-1} | P minus {j-1,n-1} | 2 | 0 |
| 9 | M | P minus {j+1,n-1} | P minus {n-1} | 4 | 1 |

Let L_r be the indicated S or M, minus delta_r. Each L_r>=0, and

    sum_r w_r L_r = 4T - 7.

Here is an explicit all-j cancellation proof. Put U_r=A_r union B_r and
I_r=A_r intersect B_r. Equivalence below means equality after the stated
cyclic relabeling; dihedral invariance makes the h values equal.

| Entropy terms identified | Relabeling / literal equality |
|---|---|
| B_1 = I_4 | literal |
| U_1 = A_4 | literal |
| B_4 equivalent U_2 | x maps to x-2 |
| B_2 equivalent I_5 | x maps to j+1-x |
| B_3 equivalent I_8 | x maps to x-1 |
| U_3 equivalent B_6 = B_7 | x maps to j+1-x |
| U_4 = A_6 | literal |
| A_5 equivalent I_6 | x maps to j+2-x |
| B_5 equivalent I_7 | x maps to j+2-x |
| U_5 equivalent A_7 | x maps to x+1 |
| U_6 = U_7 = U_8 = B_9 | all equal P minus {n-1} |
| A_8 equivalent B_8 and A_9=A_8 | x maps to n-2-x; literal |

All arithmetic is modulo n. Substitution cancels every nonsingleton
entropy. Rows 1,2,3 contribute (1+1+2)T=4T. Rows 4,6,7 each have one
secret unit and row 9 has four, so the constant is -7. For the strong
rows, literal run checks give authorization; in rows 6,7 the set B has
the run [2,n-2] of length 2j-1>=j+2. Their intersections are private.
In row 9 A is private and B authorized. This proves the identity and
lower bound for every j>=3, including infima.

## A completed pair of levels in the three-extra-participant family

Combining the new c(5,8) construction with the earlier c(6,9) result and
the proved 37/20 family bound gives, for all k>=3,

    c(k,k+3) = 3/2,          k=3,4        (prior results);
    c(k,k+3) = 7/4,          k=5,6;
    c(k,k+3) >= 37/20>7/4,   k>=7.

In particular, c(k,k+3)=7/4 if and only if k is 5 or 6, within k>=3.
This is a classification of that value, not a full formula for larger k.

## Verification and reproduction

    python family_bounds/ladder_cover.py
    python family_bounds/check_ladder_identity.py

The first uses separate rank elimination for 2,560 graph/original
coalitions and checks saved matrices against regenerated schemes.
The second reconstructs the short rational identities directly from
literal authorization and dihedral orbits, rejects two mutated short
certificates, and checks 28 template parameter choices. It also verifies
the longer independent Shannon witnesses for n=8 and n=10 (32,788
elemental rows) and rejects two additional corrupted coefficients.
The full n=10 certificate has 55 Shannon terms plus one optimization
cap, and is stored in family_bounds/ladder_certificates/.

Both publication checks use only the standard library. Optional full-LP
regeneration, followed by independent exact checking before export:

    python family_bounds/generate_shannon_family.py --n 10 --j 4 --output tmp/prism10.json

## Focused literature audit and attribution

The path-and-square decomposition is established ladder methodology.
Csirmaz, *Secret sharing on the infinite ladder*, ePrint 2007/355,
Claim 2.1 gives the 7/4 construction for the infinite ladder and Theorem
2.3 proves the 7/4 lower bound for the pentagonal prism. The author-hosted
paper was retrieved and its first two pages reviewed visually. Our
(6,10) graph is exactly that prism. We therefore claim no new prism
optimum or general graph construction. We supply the explicit cyclic
consequence, a direct original-rule proof, matrices, and exact checks.

The indexed primary abstract of Maimani--Norozi (2013), *Secret sharing
based on Cartesian product of graphs*, also reports 7/4 for prism graphs
with at least five rim vertices. Full-text retrieval timed out; no proof
detail from it is assumed. Searches for Wagner/Mobius ladder formulations
did not identify a matching cyclic statement. This remains a bounded
priority audit, not a claim to exhaustive historical novelty.

Primary sources:
https://www.renyi.hu/~csirmaz/tatra/ladder.pdf
https://www.renyi.hu/~csirmaz/tatra/ladder.html
https://link.springer.com/article/10.1007/s10623-025-01651-7
https://citeseerx.ist.psu.edu/document?doi=bc8e25bec8df465dabd16ec9f96f095651592d39&repid=rep1&type=pdf

No external paper is redistributed in the source archive. The proofs and
checks are AI-assisted and do not constitute independent human peer review.
