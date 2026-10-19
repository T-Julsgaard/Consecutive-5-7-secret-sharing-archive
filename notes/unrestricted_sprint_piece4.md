# Focused piece 4: the affine-support target is impossible

19 October 2026. **Proved:** the four-secret uniform-affine-support target
from Sprint 2 cannot exist. Allowing a different affine direction space
for every secret does not avoid the obstruction. The proof is exact,
requires ordinary Shannon inequalities only, and does not depend on a
failed finite search.

The unrestricted problem remains open:

    50/33 <= c(5,7) <= 8/5.

No nonlinear construction or stronger universal bound was found. The
stable manuscript branch at 8871149 is unchanged. This bounded piece ends
at this checkpoint, with no push or publication.

## Main proof in a readable form

Suppose four affine spaces C_s=a_s+L_s in (F3^2)^7 satisfy perfect privacy
and recovery, and sample uniformly within each space for a uniform secret.
Measure entropy in base three. For a coalition T, put

    r(T)=H(X_T|S)=(1/4) sum_s dim(pi_T L_s).

Every r(T) is a multiple of 1/4. Let t=log_3 4 and let w(K)=1 exactly
when K contains the secret or its participants form an authorized set.
Perfectness gives the entire entropy vector as

    h(K)=r(K intersect P)+t w(K).

Now replace t by t'=3/2, leaving all r(T) fixed. Every elemental Shannon
inequality remains valid. Indeed its t coefficient is -1, 0, or +1. For
coefficients 0 or +1 an increase cannot hurt. For coefficient -1, its
r-part is a multiple of 1/4 at least t. Since

    5/4 < log_3 4 < 3/2,

that grid multiple must be at least 3/2. The two strict logarithmic
inequalities are checked without approximations by 3^5<4^4 and 4^2<3^3.
Terminal conditional entropies are preserved too. The lifted vector is
therefore a polymatroid with the same perfect access equalities. It need
not be entropic, and the proof does not assume that it is.

All singletons are private and have entropy at most two, while the formal
secret entropy is now 3/2. The existing exact, unsymmetrized pure-Shannon
certificate requires

    2 h(X0)+h(X2)+h(X4) >= 6 h(S).

Its left side is at most eight, but its right side is nine. Contradiction.
This uses no Ingleton assumption, symmetry of the supports, equality of
their dimensions, or non-Shannon inequality on the lifted vector.

The same argument works more generally whenever all averaged conditional
coalition entropies r(T) are on the required quarter-integer grid. Affine
uniformity is a sufficient condition, not an essential linearity premise.
Consequently some nonaffine proposals are excluded too, if they retain
integer base-three projection entropies under every secret.

## Scope and a finite-field corollary

In fact, four-secret uniform affine supports over ANY common finite field
cannot achieve maximum actual alphabet ratio below 8/5 here. Such a ratio
would force all actual share alphabets to have at most nine elements:

    9^5 < 4^8 < 10^5.

The previously verified weighted Shannon bound gives
q_i max_j q_j >= 4^3=64, so each alphabet has at least eight elements.
Singleton privacy makes its distribution uniform on one common affine
image; its cardinality is a power of the field's prime characteristic.
Thus all alphabets are eight or all are nine. All eight would give ratio
3/2, already excluded by the verified universal 50/33 theorem. All nine
reduces to the base-three proof above, including a field of size nine.

This corollary uses the actual-scheme 50/33 theorem only to reject all-eight
alphabets. The core lifting contradiction itself uses only Shannon. It
does not substitute a non-Shannon bound on an unproved entropic vector.
Mixed-characteristic constructions and general nonlinear laws are outside
this finite-field corollary.

One secondary triage lemma also excludes scalar field-share affine
proposals at any secret cardinality. For two secret supports put
D=L_s+L_t and delta=a_t-a_s. Private projected-support equality implies
pi_U delta lies in pi_U D, while authorized disjointness implies
pi_A delta lies outside pi_A D. Sampling R uniformly on D, the linear
encoder X=R+Z delta with Z uniform on the field therefore realizes the
same perfect access structure. If each original share has one field
coordinate, this would be a linear scheme of ratio at most one, violating
the Shannon 3/2 lower bound. With two or more share coordinates, this
pair construction gives no comparable obstruction. No claim that all
affine-switch schemes have the same rate as linear schemes follows.

## Independent verification and unused searches

The proof was independently audited and both finite implementations agree:

* All 1,800 elemental rows on the eight original labels have the asserted
  access-indicator coefficients. Among CMIs, 112 have coefficient -1,
  1,596 zero, and 84 +1; the eight terminal rows have zero.
* All 53 positive rational terms of the unsymmetrized weighted Shannon
  certificate sum exactly to 2h(X0)+h(X2)+h(X4)-6h(S). A separate previous
  implementation also verifies its seven rotations.
* An auxiliary exact geometric audit checks all 402 disjoint four-flat
  fiber configurations in F3^2 and records a counterexample to an
  overextended common-parity-check claim. This is not enumeration of all
  global schemes and is not needed for the main contradiction.

A necessary-rank MILP was considered but not launched: the analytic proof
already excludes every candidate in the proposed target family. No solver
infeasibility result or exhaustive global search is being claimed.

Only the Python standard library is required:

```
python research_sprint4/audit/check_rank_grid_lift.py
python research_sprint4/theory/check_structure.py
python robust_round6/unreduced/review_weighted_shannon.py
```

Full proofs and saved arithmetic ingredients are in
`sprint4_affine_entropy.md`, `sprint4_affine_structure.md`, and
`research_sprint4/audit/rank_grid_lift.json`. The general grid-lifting lemma
promotes t to Delta*ceil(t/Delta) whenever r(T) lies in Delta Z. No generic
entropicity of that promoted vector is asserted. These are AI-assisted
audits, not human specialist review.

## What remains worth investigating

Do not search for the four affine ternary supports again. A four-secret,
nine-symbol construction would need to break the conditional entropy grid;
possibilities to investigate include nonuniform conditional distributions
or genuinely nonaffine supports whose projection entropies are not all
integer base-three values. Neither is constructed here. Privacy would
still require identical projected distributions, not just equal supports.

The argument is not stable under arbitrarily large secret blocks because
the averaging grid gets finer. For example, 16 equally likely secrets
with shares in F3^4 would still have the attractive ratio
log(81)/log(16)=log(9)/log(4). Its grid is 1/16; 3^40<16^16<3^41 gives
promoted secret weight 41/16. The Shannon bound only requires singleton
entropy at least 123/32, which is smaller than four. This rounding test
does not exclude it. That is no existence evidence and does not justify
an unstructured search for sixteen subspaces in 28 coordinates.

Thus the current target is rigorously exhausted, while block schemes and
general nonlinear constructions remain open. There is no new endpoint
nonattainment result or strict improvement of the unrestricted infimum.
The next bounded piece should first identify a concrete mechanism escaping
the grid, and only then allocate a tightly scoped computational search.

## Bounded literature and priority check

The basic distinction between a Shannon polymatroid and a realizable
sharing scheme is established prior framework; the 2013 paper's Section 3
states compatibility criteria for perfect-access polymatroids.
[Martín, Padró and Yang, Secret Sharing, Rank Inequalities and Information Inequalities](https://www.iacr.org/archive/crypto2013/80420177/80420177.pdf).

Integral entropies and almost-affine codes are prior topics. Their known
connections do not imply that an arbitrary promoted polymatroid is
entropic. [Abbe and Spirkl, Entropic matroids and their representation](https://arxiv.org/abs/1909.12175).

Csirmaz distinguishes entropic, almost-entropic and general polymatroid
complexities in Section 2.3; Section 4 uses a different entropy-rounding
construction. It is not invoked as an entropicity theorem for our lift.
[Secret sharing and duality](https://arxiv.org/html/1909.13663v2).

These focused searches and primary-source checks establish context, not
historical priority of the short grid lemma or this access-specific
exclusion. No novelty claim is added to the paper.
