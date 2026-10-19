# Graph construction track, second round

The successful endpoint lift is reviewed separately in
`notes/eight_fifths_construction_review.md`. The independent deterministic
component/Vandermonde formula over F_17 gives an exact 8/5 graph scheme and
refutes the prior weighted cyclic rank conjecture. No novelty claim is made
without the separate literature audit. The searches below were stopped once
that construction was ready for review.

## Direct binary vector-piece mutations

`graph_round2/vector_piece_search.py` expands the prior bounded subspace-pool
search to direct row-space mutations with three-dimensional secrets. All share
spaces project injectively onto the randomness coordinates, so singleton
privacy is exact. Secret information in pairs is computed using codeword
bitsets and their translates by secret vectors. The annealing objective is

    6*(a2-a1)+7*(a3-a1)-8*total share rank.

Seeds include independently combined previous saturation pieces, a vector
K_(2,3) block, and a vector K_(1,1,2) block. Mutations replace, add, remove,
or transfer rows, preserving singleton privacy. All runs use F_2, secret
dimension 3, randomness dimension 8, and share rank at most 5.

| Share sizes | Seed | Proposals | Time | Best score | Pair totals | Cost |
|---|---:|---:|---:|---:|---|---:|
| variable, at most 5 | 20261019 | 1,000,000 | 38.141 s | 0 | (0,12,16) | 23 |
| fixed (4,5,5,5,5,5,5) | 20261019 | 1,003,220 | 60 s | -18 | (0,19,20) | 34 |

These are stochastic results only. Every saved best witness has full matrices,
and `graph_round2/verify_round2.py` independently checks singleton secrecy,
all 21 pair information dimensions, costs, and objective using standard-library
Gaussian elimination rather than codeword bitsets. The fixed-size witness has
three deficient authorized pairs, each recovering two of three secret dimensions:
02,03,13. All seven adjacent pairs are private. It is a weighted partial piece,
not a perfect scheme for the target graph.

The successful F_17 endpoint scheme has secret dimension 5 and source dimension
18, outside these binary three-secret search scopes. Its score is +7, so the
old conjecture is definitively false despite all previous searches finding at
most zero.

## Exact-matrix SAT encoding and bounded runs

`graph_round2/sat_binary.py` uses Z3 5.3.1, installed locally under the ignored
`graph_round2/.deps` directory. For each participant write its matrix as (A_i|B_i).
Privacy of an adjacent pair i,j is imposed by existence of a matrix T_ij with

    A_i=B_i*T_ij,  A_j=B_j*T_ij.

Reconstruction of an authorized pair is imposed by existence of row combination
coefficients yielding every secret unit vector. These are exact F_2 equations,
encoded by bit vectors. A SAT model is exported as a full matrix candidate;
timeout is recorded as unknown. A small known-valid K_(2,3) test returned SAT
and its exported matrices passed all 128 coalitions in the independent checker.

The principal target was secret dimension 3 and share caps (4,5,5,5,5,5,5).
A perfect scheme of these dimensions would give, after cyclic symmetrization,
ratio 34/21<13/8. The searches did not produce such a scheme.

| Randomness | Additional gauge | Solver result | Bounded time |
|---:|---|---|---:|
| 8 | full random span of pair 01, canonical bases | unknown: timeout | 180 s |
| 7 | same | UNSAT reported | 0.278 s |
| 8 | normalized U2, intersection case 0 | unknown: timeout | 120 s |
| 8 | normalized U2, intersection case 1 | UNSAT reported | 0.223 s |
| 8 | five fixed participants from best partial witness; free 0 and 3 | unknown: timeout | 120 s |

The UNSAT outputs were not exported as independently checked proof traces.
They are not used as lower-bound certificates or as evidence of global
nonexistence. All exact solver parameters and scopes are in `sat_*.json`.
No SAT subprocess remains intentionally running.

## A useful entropy/randomness restriction

Let a,b,c be consecutive participants. Privacy of ab and bc and reconstruction
by ac imply, writing d=H(S),

    H(X_a|X_b) >= I(S;X_a|X_b,X_c)=d,
    H(X_c|X_a,X_b) >= I(S;X_c|X_a,X_b)=d.

Consequently

    H(X_a,X_b,X_c) >= H(X_b)+2d.

As all shares reconstruct the secret, H(all shares|S)>=H(X_b)+d. For a linear
scheme with effective randomness dimension r and middle share rank m_b this
gives r>=m_b+d. The statement follows from basic entropy identities and is
valid beyond linear schemes in its entropy form; novelty is unclaimed.

For the three-secret target with one rank-four and six rank-five shares, r must
therefore be at least eight. When r=8, every adjacent pair has rank exactly 8:
each has an endpoint of rank 5, so the first inequality gives a lower bound
5+3=8, while privacy gives an upper bound r=8. Hence in this particular target
the full-anchor gauge is automatic, not an extra restriction.

## More detailed gauge used in the r=8 search

Choose source coordinates so a forbidden pair 01 is pure randomness, with
U0 spanning random coordinates e0,...,e3 and U1 spanning e3,...,e7. Every other
participant is authorized with 0 or 1, so its projection onto the three secret
columns has rank 3. Its row basis can normalize A_i=[I_3;0;0].

For participant 2, reconstruction with 0 permits its three secret rows to have
random parts inside U0. Privacy with 1 forces their three-dimensional span to
avoid U1. Remaining random basis freedom makes these parts e0,e1,e2. The two
pure-random rows of U2 must lie inside U1. The stabilizer of the common line e3
has two orbits on such two-dimensional subspaces: containing e3, represented
by span(e3,e4), or avoiding e3, represented by span(e4,e5). These are the two
recorded intersection cases. This argument is recorded for reproducibility;
the successful 8/5 result does not depend on the SAT encoding or its failures.

## Reproduction and verification

The successful deterministic construction and exact review use only standard
Python, with no solver or NumPy dependency:

    python graph_round2/component_lift.py --field 17
    python graph_round2/component_lift.py --field 101
    python graph_round2/verify_round2.py

The separate construction review includes a full elementary reconstruction and
privacy proof and fourteen nonzero determinants modulo seventeen. The failed
first component formula with degrees 0,...,4 had rank four on pairs 03 and 14;
using degrees 1,...,5 repairs those two failures, and all pairs are checked.
