# Round 6: jointly retained source copies and reduced auxiliaries

The unrestricted interval remains **50/33 <= c(5,7) <= 8/5**. This track
tests a stronger extension model than the earlier reduced-auxiliary-only
time chain. It has found exact feasible polymatroids, not a new universal
lower bound and not a secret-sharing construction.

## Extension being modelled

Let N be the eight original labels, M=X55, E=X22, a=X64, and
c=H(a|M). Given an entropic original tuple, draw R1,...,Rm independently
from the conditional distribution of a given M, independently of N given M.
For almost-entropic original profiles the same extension follows by taking
limits of these finite entropic extensions; all auxiliary entropies are
bounded at each fixed m. Put zi=(E,R1,...,Ri).

For each i the source satisfies

    H(Q,Ri)=H(Q,a)   for all literal Q subset (M,R1,...,R(i-1)),
    I(Ri;N|M,R1,...,R(i-1))=0,
    H(zi|N)=i c.

Retain this entire source joint profile. To obtain Wi, first take a fresh
copy of zi over N, with the source labels and any previous Wj as spectators;
then apply the full-profile AK reduction to that fresh copy. This is the
same source-valid joint-existence argument used in round 5, rather than
directly reducing a nested source in the presence of later source labels.
It gives

    H(Wi|M)=0,   H(E|Wi)=0,
    H(T,Wi)=H(T,E,R1,...,Ri)-i c   for EVERY original T subset N.

The reduction equality is not asserted for spectator subsets containing Rj
or Wj: the fresh copy has the same N marginal as zi, but its joints with
those spectators need not equal those of the retained source zi. No
deterministic nesting of the Wi is assumed.

## A valid source-permutation refinement

The actual conditionally IID source profile is invariant under every
permutation of R1,...,Rm, retaining N. Each right side of the AK equality
depends only on the number of R labels present, for every original T.
After obtaining all Wi, average the joint almost-entropic profile over
permutations of R, **holding N and all Wi fixed**. The Shannon cone and all
functional dependencies are preserved, every source constraint is valid,
and each AK equality is preserved because its source marginal is
exchangeable. Consequently the entire joint entropy profile may be required
to be invariant under R permutations, even when Wi labels are held fixed.

This symmetry should not simply be assumed to follow from the displayed
copy entropy equations in a general polymatroid. Equality of entropy
marginals over M does not by itself copy the full conditional distribution.
Its validity here follows from the explicitly conditionally IID source
construction and the subsequent averaging argument.

The generator uses one entropy coordinate per R-permutation orbit. This is
an entropy symmetry, not a deterministic identification of individual Rj.

## Verified fixed-profile tests

The original marginal is the exact 50/33 profile in
`robust_round5/entropy/joint_exact_6_stationary.json`. Entropies are scaled
by 33 for integer coefficients. Every listed model includes the full
elemental Shannon system on all retained labels and all 256 original
spectator AK equalities per retained Wi.

| Source copies | Retained reductions | Source symmetry | Labels | Result |
|---|---|---|---|---|
| 2 | W1,W2 | none imposed | 12 | exact feasible |
| 3 | W1,W2,W3 | none imposed | 14 | exact feasible |
| 3 | W1,W2,W3 | all R permutations | 14 | exact feasible |
| 4 | W1,W2,W3,W4 | all R permutations | 16 | exact feasible |
| 8 | W8 only | all R permutations | 17 | exact feasible |

A nonsymmetric four-source model retaining W4 alone reached its 90-second
solver cap. The five-stage full symmetric model also reached this solver
cap. Their statuses are unknown; neither is an infeasibility result. The
symmetric eight-source final-only case is stronger in source horizon but
retains fewer reduction variables than the four-stage full model.

`robust_round6/unreduced/source_lift.py` generates these models and rational
witnesses. `check_source_lift.py` is an independent standard-library checker:
it regenerates authorization and original dihedral classes, every elemental
Shannon inequality, all copy marginals, each conditional independence, and
all original-spectator reduction identities. It imports neither the search
program nor project entropy or solver code. It checks the full unsimplified
labelled inequality system, including 1,966,096 elemental inequalities in
the four-stage full model and 4,456,465 in the eight-source final-only model.

Example reproduction:

```
python robust_round6/unreduced/source_lift.py --stages 4 --symmetric
python robust_round6/unreduced/check_source_lift.py robust_round6/unreduced/lift_4_symmetric.json
```

All searches use existing local SciPy, one numerical thread, a 90-second
solver limit per LP, and batches below ten minutes. The feasible witnesses
do not prove almost-entropicity or validity of any nonlinear construction.
These finite cases also do not establish an infinite-horizon barrier.
