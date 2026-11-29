# Linear entropy research, round 2 (2026-10-19)

**An explicit 8/5 vector-linear construction has now been verified.** The file
`entropy_round2/graph_8_5_F101.json` realizes complement(C 7) overF 101 with secret
dimension 5, randomness 13, and 8 coordinates per share. The separately
implemented `verify_scheme.py` checks all 128 coalitions and reports no failures.
Combined with the independently certified 8/5 linear lower bound, this proves
the graph's **linear complexity is exactly 8/5**. Justified linear duality gives
the same linear complexity for the original structure and improves its
unrestricted upper bound from 13/8 to 8/5. The unrestricted lower bound remains
3/2. Mathematical novelty still requires the independent literature review.

The construction emerged from an exact rigidity theorem at the linear 8/5
endpoint. New cyclic and iterated CI relaxations had continued to admit 8/5;
the endpoint ranks suggested a realizable quotient geometry rather than a
stronger rank inequality. CI is never imposed on arbitrary distributions.

## Construction and readable existence proof

Work over a field F with more than 70 elements; the explicit artifact usesF 101.
Introduce 14 atom generators in a 13-dimensional vector space Q, with the single
relation that their sum is 0. Every proper subset of at most 13 generators is
linearly independent. Seven atoms correspond to the triples

    T_i={i,i+2,i+4},

and seven correspond to the distance 3 edges E_i={i,i+3}. Define Q_i to be the
span of the atoms incident to participant i. Each Q_i contains three triple
atoms and two edge atoms, so has dimension 5. Neighboring Q_i,Q_(i+1) share no
atoms and their sum has dimension 10. Every nonadjacent pair shares two atoms:
for distance 2, two triple atoms; for distance 3, one triple atom and its edge
atom. Its sum therefore has dimension 8. Every three consecutive Q_i span Q:
their atom union has 13 distinct atoms.

Let W_i=Q_i perpendicular in Q*, which has dimension 8. The preceding counts give

    dim(W_i intersection W_j)=3 for adjacent i,j;5 for nonadjacent i,j;
    W_i intersection W_(i+1) intersection W_(i+2)=0.

Let G be the space of collections of scalar linear forms f_i on W_i agreeing
on adjacent intersections. For a nonadjacent pair i,j, consider

    D_ij:G -> (W_i intersection W_j)*,  f -> (f_i-f_j)|intersection.

This map is **surjective**. To see this, dualize. A vector v in its dual kernel
would express the vector with components +v at i and -v at j as a sum of the
adjacent compatibility relations (a,-a), where
a belongs to W_k intersection W_(k+1). Conservation at all other cycle
vertices makes the edge vectors constant along each of the two i-to-j arcs.
Each arc has at least two edges, because i,j are nonadjacent. Thus each
constant lies in the intersection of three consecutive W spaces, which is 0.
Consequently both constants and v are 0, proving dual injectivity and hence
surjectivity of D_ij.

Choose five compatible collections f^(1),...,f^(5) in G. Surjectivity ensures
the determinant of their five restrictions to each nonadjacent intersection
is a nonzero polynomial of degree 5. The product of the 14 determinant
polynomials is nonzero and has degree 70. The usual finite-field polynomial
bound therefore guarantees a simultaneous nonzero choice when |F|>70.
The deterministic generator uses seed 174291; its first trial overF 101 succeeds.

Take an independent uniform secret S in F^5 and randomness R in F^13. For a
basis v of W_i, participant i receives the eight linear forms with coefficient
rows

    (f_i^(1)(v),...,f_i^(5)(v),v).

On an adjacent pair, the differences of the compatible forms vanish on the
3-dimensional intersection, so its full share rank equals its randomness
rank 13, giving perfect privacy. On a nonadjacent pair, the five differences
are independent on its 5-dimensional intersection. Its full rank is 16 and
randomness rank 11, so it recovers all five secret coordinates. Singles are
private because their randomness matrix has rank 8. Every larger coalition
contains a nonadjacent pair. This verifies the exact graph access structure.

`quotient_lift.py` implements the atom geometry, the compatibility equations,
and the explicit matrices. The independent verifier checks the final matrices
without trusting this construction proof or the construction-side elimination.

```
python entropy_round2/quotient_lift.py --make-scheme
python verify_scheme.py entropy_round2/graph_8_5_F101.json
```

The graph scheme uses 5 secret coordinates,13 independent random coordinates,
and 8 share coordinates per participant, giving the cardinality ratio 8/5.
The corresponding original scheme should be verified after orthogonal-code
duality by the root research track before using its exported matrices.

## Unique symmetric endpoint and consequences before symmetrization

The 17 participant-set orbit entropies on the dihedrally symmetric graph
endpoint are uniquely forced by the original single-CI 8/5 relaxation:

| representative |1|3|5|7|9|11|15|19|21|23|27|31|43|47|55|63|127|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| entropy |8/5|13/5|16/5|18/5|16/5|18/5|18/5|18/5|17/5|18/5|18/5|18/5|18/5|18/5|18/5|18/5|18/5|

Secret entropy is 1. `entropy_round2/graph_endpoint_face.py` supplies 34 exact
rational primal/dual certificates (minimum and maximum of every coordinate).
`entropy_round2/check_graph_face.py` independently validates the source CI
inequalities, then every rational combination. All 34 intervals are points.
This is an endpoint restriction, not a proof that the infimum is greater 8/5.

The following consequences hold even for an asymmetric linear scheme attaining
maximum ratio 8/5. Take the direct sum of its dihedral relabelings, scaling the
secret dimension too. Its averaged entropy vector must be the displayed one.
Every individual share entropy is at most 8/5; their average 8/5 forces equality
for every share. Full participant entropy is invariant under relabeling, hence
equals 18/5 before averaging. Every four-set entropy is at most that full
entropy, and its orbit average is 18/5, so **every four participants span the
entire global share space**. The same argument applies to every consecutive
triple. Nonadjacent share pairs attain their subadditivity bound 16/5, hence
are independent. The averaged conditional mutual information

    I(X_i;X_(i+2) | X_(i+1)) =13/5+13/5-18/5-8/5=0

is a mean of nonnegative quantities, so it vanishes before averaging too.
Put m_i=I(X_i;X_(i+1)). Consecutive triple entropy therefore gives

    m_i+m_(i+1)=6/5.

The odd seven-cycle forces **m_i=3/5 for every i**. Thus every adjacent pair
has entropy 13/5, not merely this average.

In subspace terms, with secret dimension d, every share V_i has dimension 8 d/5;
the total space has dimension 18 d/5; C_i=V_i intersection V_(i+1) has dimension
3 d/5; and V_i contains C_(i-1) direct-sum C_i, leaving a complement of dimension
2 d/5. Every four consecutive C spaces are in direct sum: split them into the
two adjacent C pairs contained in V_i and V_(i+2), which are disjoint. All
dimensions in an attained endpoint must be integral, so 5 divides d. This last
divisibility condition does not exclude vector dimensions 15,20,etc.

## New common-information settings

`entropy_round2/ci_sparse.py` supports iterated CI, functional-dependency
closure, and auxiliary cyclic symmetry. `local_ci.py` creates cyclic families
of intersections and glues selected full Shannon scopes: shared entropy
coordinates really are the same variables. Omitted cross-scope inequalities
weaken the relaxation. Every actual linear arrangement extends to all these
auxiliaries, so any exact dual bound is valid for linear schemes.

Tests beyond the earlier two/three/four parallel CI auxiliaries:

* All seven cyclic U_i=CI(X_i;S,X_(i+2)) together, with full 15-variable Shannon
  inequalities and cyclic symmetry:233 variables,6865 inequalities, exact 8/5.
* CI(X 0;S,X 2), CI(X 0;S,X 3), then CI of those two auxiliary spaces:161
  variables,2656 inequalities, exact 8/5.
* Cyclic U_i=CI(X_i;S,X_(i+2)), V_i=CI(X_i;S,X_(i+3)), and
  W_i=CI(U_i;V_i), all 21 auxiliaries. Scopes contain all eight original
  variables and U,V,W at two vertex positions, for separations 1,2,3.
  The 953-variable/29952-inequality relaxation has exact optimum 8/5.
  An independent standard-library checker verifies 1,118,208 local CMIs,
  all 21 CI identities, and its 43-term rational dual.
* Cyclic adjacent-share intersections C_i=CI(X_i;X_(i+1)), coupled to U_i,V_i,
  with the same two-vertex scope pattern:2331 variables,78095 inequalities.
  The original optimization hit its 90-second cap. A subsequent feasibility
  solve fixed the 17 base entropies to the displayed 8/5 point and produced an
  exact local extension, independently checked over 1,118,208 local CMIs and
  all 21 CI identities. Thus this larger model still cannot exclude that point.
* The single neighboring-vertex scope for C,U,V has 1059 variables and 32717
  inequalities and gives an internally rational-verified value 8/5.
* All seven C_i together, full 15-variable Shannon scope:185 variables,
  5089 inequalities, internally rational-verified value 8/5.
* All seven C_i plus CI(S;sum of all C_i), using the cyclic family of rotated
  auxiliaries and a full scope with one representative:634 variables,
  25567 inequalities, internally rational-verified value 8/5.
* All seven C_i plus the iterated intersection
  CI(C 0+C 1+C 2;C 3+C 4+C 5), in the same full-scope format:725 variables,
  31019 inequalities, internally rational-verified value 8/5.

The last exploratory variants have exact arithmetic checked by the generator;
run the independent checker below before using them as independently verified
barriers. None is a construction. Local extension witnesses are not asserted
to extend to the omitted full joint entropy space.

## Reproduction

From the research directory, with NumPy/SciPy available for searches:

```
python entropy_round2/graph_endpoint_face.py
python entropy_round2/check_graph_face.py
python entropy_round2/ci_sparse.py --cyclic
python entropy_round2/local_ci.py
python entropy_round2/check_local_ci.py entropy_round2/local_two_vertex.json
python entropy_round2/check_local_ci.py entropy_round2/adjacent_transport_fixed.json
```

Both checker programs use only the standard library. The common-information
premise and existing 8/5 lower bound are justified in notes/entropy.md and the
primary-source audit. No new literature result or mathematical novelty is
claimed here without a separate novelty review.

## Useful next direction

The unique 8/5 endpoint reduces a construction or impossibility argument to a
very rigid seven-subspace configuration, with adjacent intersections 3 d/5 and
residual share dimensions 2 d/5. Investigate how the four-consecutive direct sums
of C_i can coexist with all nonadjacent pairs reconstructing the same d-space.
An endpoint contradiction alone would still need a uniform quantitative gap
or compact normalized relaxation certificate to improve the infimum.
