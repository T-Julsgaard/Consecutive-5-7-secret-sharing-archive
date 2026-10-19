# Second sprint: independent audit of coupled source families

This note establishes extension premises and rules out an invalid stronger
premise. It does not change the verified interval
`50/33 <= c(5,7) <= 8/5`.

The counterexamples concern the specific simultaneous construction with
families sampled conditionally independently given the original tuple
and then individually tightened. They refute claims that its resulting
profile automatically obeys the stronger cross-family equations or
either fixed inequality direction. They do not prove that no differently
coupled auxiliary extension could satisfy additional useful constraints;
that would require a separate existence theorem or obstruction.

## Simultaneous existence

Let `N` denote the complete original tuple. For finitely many families `t`,
choose an original support `M_t`, an original target `a_t`, and a finite
number of sources `R_t,i`. Given `N`, sample all the sources independently,
with the conditional law of `R_t,i` equal to the law of `a_t` given `M_t`.
Write `c_t=H(a_t|M_t)`.

For every individual source `r=R_t,i`, its conditional law given all other
labels still depends only on `M_t`. Therefore

    H(r | all other labels) = c_t.

Apply the almost-entropic coordinate tightening from Csirmaz, *Revisiting
the Stability of the Ingleton Inequality: A Tropicalization-Free Approach*,
arXiv:2607.16773v1, Lemma 5, to each source in turn. Earlier source
subtractions cancel in each later conditional entropy: both coordinates
of that entropy contain every earlier source label. The rate of every
later tightening is consequently still its original `c_t`. The final
profile is

    g(T, selected sources)
      = f(T, selected sources) - sum(c_t over selected sources),

where `T` is any original subtuple. It is almost entropic, preserves the
entire original marginal, and each transformed source `V_t,i` satisfies
`H_g(V_t,i|M_t)=0`.

The construction is invariant under independent permutations within each
source family. Hence the complete Shannon system can be represented by
coordinates `h(T,k_1,...,k_d)`, where `k_t` is the number of sources selected
from family `t`. This symmetry does not exchange different families or
original participants.

For an almost-entropic original profile the same statement follows by
finite entropic approximation, constructing and tightening all the
finitely many sources at each approximation, then taking a convergent
subsequence. All auxiliary entropies are bounded by finite sums of the
target entropies. No infinite-stage convergence assertion is needed.

## Which copy equations are justified

Within the marginal consisting of `M_t`, original `a_t`, and its own source
family, the original target and unreduced sources are conditionally IID
given `M_t`. Thus, for `T` contained in `M_t`,

    h(T,k e_t) = h(T union {a_t},(k-1)e_t) - c_t.

It is also legitimate to include other sources whose *entire bases* are
contained in `M_t`: their sampling laws then depend on the retained
original tuple only through `M_t`. The rotated five-participant bases all
have the same cardinality and are distinct, so that observation does not
add a cross-family equation in the models under consideration.

In general the displayed equation cannot retain a positive source count
from a different family on both sides. That family's base may contain
`a_t` or information correlated with its innovation beyond `M_t`. Replacing
the original `a_t` by a fresh conditionally independent copy then changes
its correlation with the other-family sources.

## Exact counterexample using the existing F17 construction

The independent program
`research_sprint2/audit/check_cross_context.py` uses only the standard
library and implements its own finite-field elimination, nullspace, and
intersection operations. It imports no construction-side or LP-side
linear algebra.

For linear original variables, the tightened source for target row space
`A` over support row space `M` can be realized by their intersection
`A intersect M`. Indeed an unreduced conditional copy consists of those
common coordinates and fresh independent noise of dimension
`dim(A)-dim(A intersect M)`; subtracting that noise from all coordinates
containing the source gives exactly the intersection source profile.
All sources can be constructed this way simultaneously.

On `constructions/cyclic_5_7_8_5.json`, take family zero with original
participant masks `M=55`, `a=64`. Its noise rate is five F17 dimensions.
Take another family with `M'=118`, `a'=8`. Let `V` and `W` be their two
intersection sources. With original context `T=M`, exact ranks give

    H(T,V,W)             = 41,
    H(T,a,W) - H(a|M)    = 38.

Thus the proposed cross-family copy equation would exclude our actual
verified perfect scheme. These units are F17 dimensions, before dividing
by the five-dimensional secret entropy. The scheme is not assumed
dihedrally symmetric for this counterexample.

The program checks all 1,344 contexts formed by two distinct rotated
families and a subset `T` of the first support. All ordinary own-family
copy equations pass. Exactly 84 of the stronger cross-context equations
fail. This is a counterexample to a proposed proof premise, not a new
secret-sharing lower bound.

The failure also survives legitimate dihedral symmetrization of the
original secret-sharing scheme. On the independent concatenation of its
14 dihedral images the corresponding two sides are 574 and 532 F17
dimensions; the secret has dimension 70. Each component contributes the
same positive discrepancy of three dimensions. More generally, with
`T=M` the discrepancy is `I(a;W|M)`, so positive discrepancies cannot
cancel under independent concatenation. Original dihedral symmetry
therefore does not rescue the proposed cross-family equation.

## Neither inequality direction is universal

The previous rank counterexample has positive discrepancy. A nonlinear
noise augmentation supplies a negative one, so replacing the proposed
equation by a fixed inequality direction is not generally valid either.

Let `A` and `S` be independent Bernoulli variables with parameter `1/4`,
and put `M=A xor S`. Let `R` be a fresh conditional copy of `A` over `M`.
The first source uses target `A` and base `M`. The second uses target `S`
and base `(A,M)`; its noise is zero and its source `W` is exactly `S`.
After individual tightening, the empty-original-context discrepancy is

    H_g(V,W) - H_g(A,W) + H(A|M)
      = H_f(R,S) - H_f(A,S)
      = I(A;S) - I(R;S)
      = -I(R;S) < 0.

This is an exact strict sign: the joint table of `(R,S)` is

|         | S=0  | S=1  |
|---------|------|------|
| R=0     | 3/5  | 3/20 |
| R=1     | 3/20 | 1/10 |

Both marginals have probability `1/4` of the value one, whereas their
joint probability of two ones is `1/10`, rather than `1/16`. Thus they
are not independent and their mutual information is strictly positive.
The checker reconstructs this table using rational probabilities; no
floating-point logarithms are needed.

This counterexample embeds in a perfect scheme for the actual access
structure. Append independent secret-free noise `M` to participant 1,
`A` to participant 6, and `S` to participant 3 of the existing F17
construction. Family zero has support mask 55, which observes `M` but
neither `A` nor `S`. Family four has support mask 118, which observes
`A,M` and hence determines its target's extra variable `S`. Appending
noise independent of the secret preserves both privacy and recovery.
On the old F17 component, the two empty-context sides are both exactly
six dimensions, independently checked. Conditional copying and
tightening factor across the independent old and noise components.
Consequently the augmented perfect scheme has the negative discrepancy
displayed above.

This last augmentation does not preserve the ratio `8/5`; that is not
needed to test a purported universal proof premise. It can, however,
also be made dihedrally symmetric. Concatenate all 14 dihedral images of
the augmented perfect scheme. On each original F17 component the
empty-context discrepancy is exactly zero; the checker verifies all 14
values. In the noise components, both fixed target positions 6 and 3
are nonconstant exactly twice. In those two components they contain
`A,S` in either order, while `M` remains at participant 1. Each gives
the same negative discrepancy `-I(R;S)`. In every other component one
target is constant, and the discrepancy is zero. The total is therefore
`-2I(R;S)<0`. The checker verifies the finite placement classification.
Neither fixed inequality direction survives even the legitimate
original dihedral symmetry premise.

## Additional constraints and a possible next construction

Pre-tightening source conditional independences given the complete
original tuple become source functional relations after tightening.
Likewise, independence given each source's own support becomes the fact
that that source is a function of that support. These facts alone do not
justify an extra cross-family recurrence.

A valid adaptive extension could instead copy the next target over its
support *together with* earlier-family auxiliaries. Its noise rate would
then be the new conditional entropy `H(a_t|M_t, earlier auxiliaries)`.
After tightening, the next source is a function of that enlarged base.
It need not be a function of `M_t` alone. This is a distinct construction
requiring a new LP and a separate audit, rather than an extra identity
that can be added to the simultaneous-source model.

## Independent verification interface

`research_sprint2/audit/check_coupled_profile.py` consumes a full rational
source-count profile. It independently reconstructs original perfectness
and dihedral symmetry, every elemental Shannon row class, source
functionality in every cross-family context, and the justified own-base
copy equations. Optional conditioned Zhang--Yeung and Matús rows are
rebuilt using literal source labels and literal conditioners. It imports
no generator, LP solver, NumPy, or project entropy helper. It reports
rational primal feasibility only and does not silently trust the solver's
dual or assert any infinite-horizon extension.

An actual-construction regression input is generated by
`research_sprint2/audit/make_F17_coupled_profile.py` using independent
finite-field intersections. It has two families with two sources each
and passes 30,984 elemental Shannon rows, 144 support functional
equations, and 128 own-base copy equations at ratio `8/5`. This verifies
the checker interface against an actual valid scheme; it supplies no
new universal bound.

## Short independent code audit of the coupled generator

The inspected `research_sprint2/coupled_sources.py` has no identified
mathematical model flaw. Its closure adds the secret only when the
original participant context is authorized and resets source counts
only when the corresponding entire base is present. The original/original,
original/source, same-family source/source, and mixed-family source/source
conditional-mutual-information classes cover every elemental Shannon
row in the independent permutation quotient. Source terminal conditional
entropies are identically zero by source functionality; original terminal
conditional entropies are included explicitly.

Own-family copy equations have zero other-family counts. Information
cuts retain source intersections through their internal bitsets and may
legitimately choose conditioner copies disjoint from the displayed atomic
copies by exchangeability. The original rotations leave the secret
fixed. Both Zhang--Yeung and the displayed Matús expressions agree with
the previously audited forms. Omitting tautological constant rows and
deduplicating equal affine rows preserves the constraints.

The 17 rational fixed-face coordinates match
`research_sprint2/theory/original_face.json` in canonical-mask order.
Fixed-face infeasibility by itself would require an additional argument
before becoming a universal improved lower bound. Exact feasibility
would supply only the finite tested extension, until a separately proved
stationary continuation or other infinite-horizon argument exists.

The generator's ordinary dual check is not the correct dual of the
fixed-face/minimum-sum problem because it omits fixed-bound multipliers
and uses the original objective. The program explicitly sets
`dual_exact=False` in fixed-face mode and accepts exact primal feasibility
there, so this does not invalidate a primal-only claim. A failed rational
reconstruction or solver time limit provides no feasibility or
infeasibility certificate and must not be described as a method barrier.

The final available minimum-sum IPM output,
`research_sprint2/coupled_0_3_m3_face_simple_highs-ipm.json`, was passed to
the independent exact profile checker. It fails: the first reported
negative slack is
`I(X0;X1 | one family-zero source, two family-three sources)` with no
original conditioner, equal to `-1/162652748955730`. This tiny rational
violation is consistent with a floating-point/rationalization residual;
it is neither an exact feasible profile nor a proof of infeasibility.
