# Full A5 powers with five-valued secrets: verified obstruction

Date: 19 October 2026. The root proposed the following extension; this track
found no gap and checked all finite group facts exactly. A third agent's
mathematical audit also found no gap and reran the weighted Shannon checker.
The root independently reran the finite-group checker successfully before
the final checkpoint. No historical novelty claim is made, and the unrestricted interval
`50/33 <= c(5,7) <= 8/5` is unchanged.

**Theorem.** Every perfect uniform-coset scheme for cyclic (5,7)
on the full ambient group G=A5^m with an index-five secret subgroup has
some actual share alphabet of size at least fifteen.

The participant subgroups are arbitrary, including entangled subgroups of
the full power. Proper subgroups as ambient groups and other secret sizes
are not covered. Since log_5(15)>8/5, this would exclude another concrete
family of nonlinear improvements, not provide a general 8/5 lower bound.

## 1. Entropy forces every share index to be twelve

Assume all seven share indices q_i are below fifteen. They divide 60^m,
so the only possibilities are

    1,2,3,4,5,6,8,9,10,12.

The independently checked ordinary Shannon inequality

    2H(X_i)+H(X_(i+2))+H(X_(i+4)) >=6H(S)

implies q_i*q_max>=5^3=125, because the secret has five values. But q_max
is at most twelve. Every q_i at most ten is impossible, since 10*12=120.
Thus all seven share indices must equal twelve. This uses the symbolic
certificate `robust_round6/root/check_weighted_shannon.py`, not a numerical
entropy optimum.

## 2. Low-index Goursat classification for arbitrary powers

For H<=A5 x R, Goursat's elementary formula is

    [A5 x R:H]=[A5:L]*[R:M]*|Q|,

where L,M are the projections and Q is their common quotient. A5 is simple
and nonabelian, hence perfect; its direct powers have no nontrivial C2
quotients and no index-two subgroups.

For an index-twelve H, the index of L divides twelve. The subgroup lattice
of A5 shows that L can only be A5, D5 of order ten, or C5 of order five.
All these finite facts are enumerated independently below.

* If L=A5, its only quotients are A5 and the trivial group. A common
  quotient of order sixty is too large, so Q is trivial and the full
  factor peels off.
* If L=D5, its projection index is six and Q has order one or two. With
  Q trivial, M would have index two in R, impossible. With |Q|=2, M=R
  would need a C2 quotient, also impossible.
* If L=C5, its projection index is twelve, so Q is trivial and M=R.

Induction therefore gives

    H=C5 in one coordinate, times all other A5 factors.    (1)

The same argument classifies the index-five secret more simply than a
permutation-action argument. A proper projection index dividing five is
five, corresponding to a point stabilizer A4. A full projection peels off
because the only other quotient order is sixty. Hence

    K=A4_j x product_(ell !=j) A5_ell                     (2)

for some j. Every order-twelve subgroup of A5 is one of its five point
stabilizers, as verified exactly below.

## 3. Pair privacy and full recovery contradict each other

By (1), a share either restricts coordinate j to one of its six C5
subgroups or leaves that coordinate unrestricted. Distinct C5 subgroups
intersect trivially. Thus if two participants use distinct C5 subgroups at
j, their joint subgroup intersection is contained in (2): those two
shares recover the secret. Every two-participant coalition is unauthorized,
so this is impossible.

All shares restricting j must therefore use the same C5. Their full
intersection then still contains that C5 in coordinate j, with identities
elsewhere. It cannot be contained in K because C5 is not contained in A4.
If no share restricts j, full recovery also fails. This contradiction
proves the theorem, with the exact verification status stated above.

Each local C5 acts regularly on the five points, so individual privacy is
consistent; the proof does not incorrectly exclude it. The contradiction
comes from two-share privacy and whole-set recovery together.

## 4. Exact finite checks

    python robust_round6/nonlinear/A5_local_checks.py

The standalone checker constructs all sixty even permutations and enumerates
all 59 subgroups by adjoining generators. It checks subgroup-order counts,
the absence of proper nontrivial normal subgroups, all five index-five point
stabilizers, all six regular C5 subgroups and their fifteen distinct pair
intersections, every local Goursat case compatible with total index twelve,
and the exact integer comparison 120<125. The output is
`robust_round6/nonlinear/A5_local_checks.json`.

The argument for unbounded m is the Goursat induction and perfectness of
direct powers, rather than extrapolation from small powers. The checker
took substantially less than one second of local CPU. No installation,
paid computation, commit, manuscript edit, or remote publication was used.
