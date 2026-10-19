# Aggregate extensions and exact entropy time chains

Research date: 19 October 2026. The verified unrestricted frontier at the
start of this round is 50/33 <= c(5,7) <= 8/5. No stronger secret-sharing
bound is claimed in this note.

## Exact entropy recurrences: a stronger local relaxation

The parent identified information retained by the conditional Csirmaz
construction beyond the mutual-information recurrence used in round 4.
With A=X86, M=X55, E=X22 and U0=E, its exact entropy recurrences are

    H(T,U_i)=H(T,A,U_(i-1))-H(A|M),   for every T subset M.

The construction theorem and its hypotheses require a separate mathematical
audit. The arithmetic models assume these declared source equations; they
do not prove the extension theorem by testing a polymatroid.

Each stage receives the full nine-variable Shannon cone on the original
secret and seven shares plus that stage's auxiliary. Original entropy
coordinates are shared and dihedrally symmetric; all original perfectness
constraints are enforced. The auxiliary contains E and is determined by M.
Cross-time entropy coordinates are deliberately omitted, so this is an
outer relaxation. Four-context and all-32-context models give the same
exact optima:

| Stages | Exact relaxation optimum |
|---|---|
| 2 | 56/37 |
| 3, 4, 5, 6, 8 | 50/33 |

`robust_round5/entropy/exact_chain.py` generates the models. Rational primal
and dual certificates are `exact_four_m.json` and `exact_all_m.json`.
The separately implemented, standard-library-only `check_exact_chain.py`
regenerates all perfectness substitutions, all nine-variable elemental
inequalities at every stage, all exact entropy recurrences, and the rational
dual identity. The checks passed for all 32-context certificates listed.

## An exact stationary witness: all chain lengths in this local model

The six-stage model remains feasible at 50/33 after requiring the *entire*
nine-variable entropy profile at stage 6 to equal that at stage 5. This is
certified in `exact_all_6_stationary.json` and independently checked by
`check_exact_chain.py`. Repeat that terminal profile at every subsequent
stage. Every Shannon inequality and every exact recurrence then remains
valid, because all those rows depend only on a stage and its predecessor.
Truncating supplies models of shorter lengths. Conversely, a three-stage
dual already proves 50/33 for any extension with at least three stages.

Thus **no number of stages in this particular local 32-context relaxation
can improve 50/33**. This is a relaxation barrier, not an almost-entropic
construction and not an impossibility result for stronger methods. Joint
cross-time information, different source targets, or different extension
theorems may still improve the bound.

For clarity, requiring stationarity prematurely produces higher numerical
optima (20/13 at stage 3, 32/21 at stage 4, 44/29 at stage 5). Those are
*not valid universal lower bounds*: the source does not guarantee such early
stationarity. They are retained only as transparent search records.

## Stronger barrier: full joint chains of every length

The parent independently audited joint existence of all auxiliaries: at
each reduction, first take a *fresh copy* of z_i over the entire original
profile, with all other z_j and previous w_j as spectators. Its conditional
entropy given those spectators is still H(z_i|original), by conditional
independence of the fresh copy. Applying Lemma 6 to that fresh copy therefore
subtracts the intended alpha_i, without directly reducing nested z_i in the
presence of later z_j. Thus every earlier reduced auxiliary is preserved.

`joint_exact_chain.py` includes the entire Shannon cone on the original
eight variables and all time auxiliaries, together with all 32 exact entropy
recurrences. Four and six stages give exactly 50/33. More decisively,
`joint_exact_6_stationary.json` attains 50/33 even with

    H(U5,U6)=H(U5)=H(U6).

The standard-library `check_joint_exact.py`, adapted from the independently
implemented round-4 checker, verifies all 14-variable elemental inequalities,
all exact recurrences, the extra deterministic equivalence, and the exact
rational dual sum. This check passes. The witness has 637 free reduced
coordinates and its dual uses 55 source terms.

Deterministically duplicating U5 at each later stage extends this
polymatroid to every larger joint chain: deterministic duplication preserves
all Shannon inequalities, and the stationary last recurrence repeats
unchanged. Truncation supplies shorter chains. Together with the existing
three-stage lower-bound certificate, this proves:

**For this fixed A=86, M=55, E=22, the full joint Shannon time-chain
relaxation, including every exact entropy recurrence, has optimum exactly
50/33 at every length at least three.**

This is a barrier for the specified *relaxation*, not an almost-entropic
scheme, and does not constrain constructions or stronger information
inequalities. It does show that increasing time horizon and retaining
additional cross-time Shannon rows alone cannot improve this method.

```
python robust_round5/entropy/check_joint_exact.py robust_round5/entropy/joint_exact_6_stationary.json
```

Exact verification:

```
python robust_round5/entropy/check_exact_chain.py robust_round5/entropy/exact_all_3.json robust_round5/entropy/exact_all_6_stationary.json
```

## Independent audit of the parent's varying-target refinement

The parent proposed replacing the repeated target A by arbitrary original
deterministic aggregates A_i, with M and E fixed. This agent independently
checked the proof and inspected `robust_round5/root/varying_targets.py`.
The derivation is valid with exactly the contexts used by that code.

Let N denote the entire original profile, including distinct deterministic
labels for every target aggregate. Put z0=E and recursively set
z_i=(z_(i-1),r_i), where r_i is a fresh copy of A_i over (M,z_(i-1)),
conditionally independent of N and earlier labels given that base.
Induction gives

    I(z_i;N|M)=0,
    alpha_i=H(z_i|N)=H(z_i|M)=sum_(j<=i) H(A_j|M),
    H(T,z_i)=H(T,A_i,z_(i-1))   (T subset M).

For the entropy increment, conditional independence of z_(i-1) and N given
M implies H(A_i|M,z_(i-1))=H(A_i|M). For the last identity, T is a subtuple
of the copy base M. The statement would not be justified for arbitrary
original spectator subsets T outside M, and the code correctly avoids that.

Reduce fresh copies of the z_i over N, preserving every earlier reduced
auxiliary as described above. Then H(J,w_i)=H(J,z_i)-alpha_i for every
original subtuple J. Taking J=T and J=(T,A_i) at successive indices yields

    H(T,w_i)=H(T,A_i,w_(i-1))-H(A_i|M).

Each w_i contains E and is determined by M. No hypothesis that A_i contains
E is needed, and overlap of physical aggregates is harmless because their
deterministic labels are distinct. This is an audit of the mathematical
premise and model contexts, not a numerical new bound; the parent owns the
varying-target search records.

## Other aggregate triples

`aggregate_scan.py` generalizes the valid sharpened one-auxiliary inequality
to arbitrary deterministic aggregates a,x,y, including groups containing the
secret. All original labels remain spectators. It uses
E=closure(x) intersect closure(y), where closure adds the secret precisely
when a share group is authorized; E is therefore determined by both x,y.
The inequality tested is

    I(a;xy|U)+lambda[H(U|x)+H(U|y)]
       <= [1+lambda(k-1)/2] D + I(x;y|E)/k,
    D=I(a;x|y)+I(a;y|x).

The first bounded scan considered every dihedral class of common-core plus
three distinct singleton replacements with D<=1/2 and I(x;y|E)>0 at the
original 50/33 relaxation witness. This gives 45 classes, including secret
coordinates. All 135 models with k=3,4,5 and lambda=1 admitted a Shannon
extension of that fixed original witness. They gave no stronger bound.
These are numerical feasibility observations, not exact exclusion
certificates and not real secret-sharing constructions.

A broader bounded scan is recorded in `aggregate_broad.json`. It enumerates
all perfectness-closed original aggregate groups (including the secret),
quotients x,y by dihedral symmetry, and tests candidates with
D<=1/2 and positive I(x;y|E), I(a;xy|E) at the fixed original witness.
All 5,551 recorded classes admitted the k=4, lambda=1 Shannon extension;
the batch completed in 403.3 seconds. The defect distribution was
4,997 classes with D=0, eight with D=2/33, 114 with D=8/33,
36 with D=10/33, and 396 with D=16/33. These are numerical feasibility
observations, not exact exclusion certificates. No conclusion beyond the
recorded tested scope should be drawn from this scan.

For D=0, a finite-k bound still permits residual J/k. The separate
`zero_defect_scan.py` therefore tests exact Double Markov extensions at
those fixed witness coordinates by minimizing r+e directly. It does not
assume that D=0 holds for arbitrary schemes. If a fixed-profile violation
were found, a large finite k would be needed to derive a globally valid
improvement and an exact certificate before making any universal claim.
The scan completed all 4,997 zero-defect classes in 301.4 seconds with no
positive minimum above numerical tolerance. The numerical records are
`zero_defect_scan.json`; this result is not promoted to an exact exclusion
theorem. No improved universal lower bound was obtained in these scans.

The separate `central_weight_scan.json` records 88 parameter combinations:
k in {2,3,4,5,6,8,12,16} and lambda in
{1/8,1/4,1/2,3/4,1,5/4,3/2,2,3,4,8}. The largest numerical lower bound
remains 50/33, at k=4, lambda=1. This is a bounded parameter scan only, not
an exclusion of every possible weighting.

All computation uses existing local SciPy, bounded to 90 seconds per LP and
less than ten minutes per batch. No paid or remote computation is used.
