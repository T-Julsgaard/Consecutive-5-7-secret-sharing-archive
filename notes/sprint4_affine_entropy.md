# Sprint 4: exact entropy-grid obstruction to four affine supports

**Proved:** the four-secret affine-switching target from Sprint 2 does not
exist. In particular, four uniform affine supports in `(F3^2)^7` cannot
give the required perfect access structure. The obstruction is exact and
uses ordinary Shannon inequalities, conditional-entropy integrality, and
the existing weighted entropy certificate. No Ingleton inequality is
applied to a nonlinear joint distribution. No LP solve is needed.

This is a construction-family limitation, not an improvement of the
unrestricted bounds `50/33 <= c(5,7) <= 8/5`. Historical priority of the
general grid observation has not been established.

## General grid-lifting lemma

Let P be the participants, S a secret, and A any upward-closed perfect
access structure, with the empty coalition private. Use any fixed logarithm
base. Suppose the secret has entropy t, perfect privacy/recovery holds,
and every conditional entropy `r(T)=H(X_T|S)` lies in `Delta Z`, for a
positive grid spacing Delta. Define

    w(K) = 1 if S is in K or K intersect P is authorized; 0 otherwise.

Perfectness gives, for all subsets K of the original labels,

    H(K) = r(K intersect P) + t w(K).

Put `t' = Delta ceil(t/Delta)`. Then

    f'(K) = r(K intersect P) + t' w(K)

is a monotone, submodular entropy *relaxation*, vanishing at the empty set,
satisfying the
same perfect access equalities and having formal secret entropy t'. This
does not assert that f' is entropic or almost entropic.

Proof: for any elemental conditional mutual information, the coefficient
of t is

    w(Ki)+w(Kj)-w(K)-w(Kij),

which belongs to `{-1,0,+1}` because w is monotone and Boolean. If its
coefficient is zero or positive, increasing t preserves nonnegativity.
If its coefficient is -1, its conditional-entropy part is a grid multiple
at least t; therefore it is at least t'. Terminal conditional entropies
have coefficient zero or +1 and are also preserved. These elemental
inequalities imply the full polymatroid axioms. The perfectness equations
follow directly from the definition of w. The argument does not need r
to be representable, nor any linear-rank inequality.

For m equally likely secrets, with each secret-conditional projection
entropy an integer in the chosen base, r(T) is in `(1/m)Z`. Uniform affine
supports over F_q have exactly this property in base q, because each
projection is uniform on an affine image of cardinality `q^rank`.

## Applying the lemma to the actual target

Suppose four uniform affine supports over F3, with two coordinates per
participant, satisfy the required equal/disjoint projection tests. The
dealer chooses four secrets equally likely. For every coalition T,

    r(T) = (rank pi_T L_0 + ... + rank pi_T L_3)/4,

so the grid is 1/4. Write `t=log_3 4`. The strict bounds

    5/4 < t < 3/2

are exact consequences of `3^5 < 4^4` and `4^2 < 3^3`. Therefore the
promoted secret weight is `t'=3/2`. All singleton coalitions are private,
and their original entropy is at most two, so the lifted polymatroid has

    f'(S)=3/2,       f'(X_i)<=2  for every i.

The already established, unsymmetrized Shannon certificate is

    2 f'(X_0) + f'(X_2) + f'(X_4) >= 6 f'(S).

Its left side is at most eight and its right side is nine: contradiction.
The certificate has 53 positive rational elemental Shannon terms; its
literal expansion cancels every other participant entropy. Thus the
proof uses neither an assumed symmetry of the four supports nor a solver
infeasibility status. Directions may differ between all four secrets and
their full source dimensions need not agree.

## A small corollary over other finite fields

No construction with **four equally likely secrets, uniform affine
support for each secret over a common finite field, and maximum actual
share alphabet ratio below 8/5** exists for this access structure.

Indeed, writing `q_i` for each actual share alphabet size, the proposed
ratio gives `max q_i < 4^(8/5) < 10`; hence every q_i is at most nine.
The existing weighted Shannon inequality gives

    q_i max_j q_j >= 4^3 = 64,

so every q_i is at least eight because `7*9 < 64`. Singleton privacy
makes each singleton law uniform on one common affine image. Over a
common finite field of characteristic p, every actual q_i is thus a
power of the same prime p. The only possibilities in {8,9} are all eight
(characteristic two) or all nine (characteristic three). All eight would
have ratio 3/2, excluded by the existing universal bound 50/33. All nine
reduces to the F3 argument: a characteristic-three affine image of size
nine has dimension two over F3, including if the original field is F9.

This corollary does not cover mixed-characteristic share spaces, arbitrary
nonuniform secret-conditional laws, nonaffine conditional supports, or
constructions with more secret values.

## Precisely what is and is not exhausted

The smallest four-secret affine target is now rigorously exhausted; a
search for its matrices, random restarts, or a MILP of necessary ranks
cannot produce a valid object. Its impossibility gives no positive gap
above 50/33 and does not prove universal 8/5 optimality.

The arithmetic obstruction weakens as the number of equally likely
secrets grows, since the conditional-entropy grid becomes finer. For
example, a two-block scaling would have 16 secrets, shares in F3^4,
`t=log_3 16`, grid 1/16, and promoted weight `41/16`; the ordinary Shannon
bound permits singleton cap four since `(3/2)(41/16)=123/32 < 4`.
This only identifies a limitation of the grid argument. It is not a
construction, feasibility certificate, or reason to launch a much larger
unstructured search.

A meaningful nonlinear pivot therefore needs to leave the four-secret
uniform-affine family, for example by genuinely nonaffine conditional
supports or an additional structural mechanism with a finer entropy grid.
Merely making a support nonaffine does not suffice if every conditional
projection still has integer entropy in base three: the general lemma
continues to exclude that larger class at four secrets and singleton
entropy at most two. A four-secret ternary proposal must break that
conditional-entropy grid somewhere, or change the alphabet/rate target.
The rank-grid argument should be used as a cheap exact screen before
expensive searches, not as a substitute for finding such a mechanism.

## Independent finite audit

`research_sprint4/audit/check_rank_grid_lift.py` uses only Python's
standard library. It independently enumerates all 1,800 elemental rows
on eight labels and checks the w coefficients: 112 CMIs have coefficient
-1, 1,596 have zero, and 84 have +1; all eight terminal conditional
entropies have coefficient zero. It checks both logarithm brackets with
integer powers, independently rebuilds the old 12-term symmetric dual,
and separately expands all 53 terms of the asymmetric weighted dual.
The final contradiction is exactly `8 < 9`. The saved output is
`research_sprint4/audit/rank_grid_lift.json`.

    python research_sprint4/audit/check_rank_grid_lift.py

The checker audits the finite ingredients; the mathematical grid-lifting
argument above supplies the universal implication for every candidate.
The work is AI-assisted and has not had human specialist review. No paper
or stable manuscript files were changed in this track.
