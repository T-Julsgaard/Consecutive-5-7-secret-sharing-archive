# Unrestricted entropy extensions, round 3

Date:2026-10-19. All access constraints in this directory describe the
**original** five-consecutive-of-seven structure. No unrestricted duality or
linear common-information premise is used. No improved lower bound is claimed.

**Verified structural result:** the fixed 3/2 Shannon witness satisfies the
full one-step AK property, including overlapping and conditioned original
groups. All 48,400 ordered flat pairs have exact audited extensions. The same
point also survives the specified genuinely joint and iterated AK tests below.
This does not imply entropicness: the separate finite double-Markov argument
in the root research track excludes every attained 3/2 scheme. The status of
approaching 3/2 and of almost-entropic representability remains unresolved.

## The one-step AK question

The point in `entropy/shannon_certificate.json`, with exceptional four-set
entropy 23/4, was previously certified against 435 disjoint AK pair orbits.
The new scope consists of **all nonmodular overlapping ordered pairs of flats**
with left-set cardinality at least two, modulo D 7. There are 220 flats of this
eight-variable polymatroid and 1937 such new pair orbits. The search records
explicit rational extension witnesses in `overlap_ak_results.json` and resumes
from that checkpoint. **All 1,937 cases completed and passed the independent
exact checker**, which also reconstructs their complete orbit coverage.

For X,Y, the strong AK extension has a new Z with

    g(Z|X)=0;
    g(X'|Z)=h(X'|Y) for every X' subset X.

All subset equalities and all nine-variable elemental Shannon inequalities
are imposed. This is valid for almost-entropic polymatroids and hence for
arbitrary perfect schemes. Primary source: Bamiloshin–Farràs, *Optimizing
extension techniques for discovering non-algebraic matroids*, J. Algebraic
Combinatorics(2025), Definition 3.7 and Theorem 4.1,
https://doi.org/10.1007/s10801-025-01462-y . The latter theorem permits testing
only flat pairs. The search does not silently impose g(Z|Y)=0.

Overlap includes genuinely conditioned AK tests: using X union E and Y union E
as the pair forces g(E|Z)=0 and preserves the relevant conditional entropies
given E. Therefore these cases extend the earlier disjoint-pair scope.

### Completing the flat-pair classification

The full one-step property follows from the completed 1,937 new witnesses,
the existing 435 disjoint witnesses, and the following elementary cases.

For a modular pair, E=X intersection Y supplies the AK information. The
modularity equation is I(X;Y|E)=0. Every X' subset X then has
I(X';Y|E)=0, which gives H(X'|E)=H(X'|Y). Duplicating the existing tuple E is a
valid polymatroid extension and is determined by X.

For a singleton left set X, put m=I(X;Y) and use the principal extension

    g(A)=h(A),
    g(AZ)=min(h(A)+m,h(AX)).

Here 0<=m<=h(X). This is a polymatroid: monotonicity is immediate, and each
choice of the two minimum branches obeys the needed submodular inequality
by submodularity of h. In the mixed branch, use
h(A)+h(BX)>=h(ABX)+h(A intersection BX), with the latter intersection
containing A intersection B. The extension has g(Z)=m and g(XZ)=h(X), so
g(X|Z)=h(X)-m=h(X|Y); these are all nontrivial AK subset conditions when X is
a singleton.

`check_trivial_ak.py` independently checks 512 singleton representative cases
(left=one participant or secret, all 256 right sets), including every
nine-variable elemental inequality. It also checks all subset AK equalities
for all 19000 ordered modular flat pairs. Other participant singletons follow
from the exact symmetry of the base point.

`check_all_single_ak.py` combines the old and new exact witnesses and has
successfully audited every one of the 48,400 ordered flat pairs. The exact
classification is 19,000 modular pairs, 273 nonmodular singleton-left pairs,
3,171 nonmodular disjoint pairs, and 25,956 nonmodular overlapping pairs.
`one_step_ak_certificate.json` records the result. Applying the flat-reduction
theorem proves full one-step AK compliance. Such compliance does **not** imply
almost-entropicness, entropy realizability, or compliance of the chosen
extensions with another AK step.

## Joint and iterated AK experiments

`joint_ak.py` supports genuinely joint and iterated strong AK auxiliaries.
Functional-dependency closure enforces determination by the left source only.
Every subset identity is imposed. Earlier auxiliaries can be used in the next
source or right argument. Exact primal feasibility is checked after rational
reconstruction; `check_joint_ak.py` independently rebuilds all definitions and
checks integer-scaled inequalities without importing any LP code.

Verified artifacts:

* `joint_ak_two.json`: AK(43,212) and AK(86,169) coexist at the same 3/2 point.
  Here 212 is secret plus the participant complement of 43. The checker verifies
  11520 full ten-variable CMIs,32 subset identities and two determinism rules.
* `cyclic7_ak_full.json`: all seven rotations of AK(43,212) coexist in a
  **full fifteen-variable Shannon extension** of that point. The model has
  3813 variables and 108005 distinct inequalities; the independent checker
  verifies 860160 full CMIs,112 AK subset identities and seven determinism rules.
  This is stronger than separate extensions for each rotated pair.
* `iterated/index.json` records 112 explicit two-stage designs. Stage one is
  AK(43,212); the second left or right argument contains its auxiliary together
  with selected original share/secret groups. All 112 stored rational witnesses
  pass `check_iterated.py`, including the full ten-variable Shannon conditions.
  The dictionary is bounded, not a complete depth-two AK classification.
* `two_layer_cyclic_ak.json`: U_i is the preceding cyclic AK family, and
  V_i=AK(U_i union U_(i+1), S union X_i). All 14 auxiliaries are present with
  shared entropy coordinates. The tested local Shannon scope contains all
  eight originals plus U 0,U 1,U 2,V 0,V 1, with cyclic symmetry. It has 3973
  variables and 95939 distinct inequalities. The independent checker verifies
  159744 local CMIs,140 AK subset identities and 14 determinism rules at 3/2.
  The omitted full 22-variable inequalities are not claimed to hold.

The preliminary three-auxiliary scope version of the seven-family test is
preserved as `cyclic7_ak_local3.json`; the full fifteen-variable witness is
strictly stronger. Every witness is a feasible polymatroid extension, not a
joint distribution or an explicit secret-sharing scheme.

`free_base_baseline.json` validates the full-ratio export path on the known
two-auxiliary model: all 17 original orbit coordinates are free, and matching
exact rational primal and dual certificates give optimum 3/2. The independent
checker validates the weighted entropy/AK source identities too. No improved
uniform lower-bound certificate has been found.

## A redundant eighth step, pruned deliberately

Adding AK(U_all,S) after the seven-family model initially looked promising.
Inspection of the exact full fifteen-variable witness instead gives

    H(U_all)=H(S,U_all)=1155/163.

Thus S is already determined by U_all, and the new AK information can simply
duplicate S. A running full sixteen-variable solver was stopped after this
observation. It provides no nonexistence evidence and is not counted as a
genuinely stronger barrier. The saved local preliminary test is likewise
redundant. This avoids interpreting an expensive tautological test as progress.

## Reproduction

Searches need the installed NumPy/SciPy libraries; all checkers use the standard
library. Each search batch has an explicit elapsed/per-case limit and a
checkpoint. On this host the installed SciPy files require escalated local
execution because of their existing ACL; no ACL changes are made.

```
python unrestricted_round3/overlap_ak.py --seconds 420 --per-case 5
python unrestricted_round3/check_overlap_ak.py
python unrestricted_round3/check_all_single_ak.py
python unrestricted_round3/check_joint_ak.py unrestricted_round3/cyclic7_ak_full.json
python unrestricted_round3/check_iterated.py
python unrestricted_round3/check_joint_ak.py unrestricted_round3/two_layer_cyclic_ak.json
```

An infeasible fixed point alone would not improve the infimum. The search
automatically follows a fixed-point obstruction with an unrestricted
17-coordinate base entropy minimization. Any actual improved lower bound
still requires an exact rational dual certificate and independent audit. No
such obstruction has been found in these tests.
