# Piece 13: the leakage coefficient is sharp even for the actual source extension

20 October 2026. This is a bounded stress test of a proposed proof mechanism.
It establishes neither a new secret-sharing bound nor a counterexample to L3.
The unrestricted interval remains `50/33 <= c(5,7) <= 8/5`.

## The question being tested

Use the full local premises and notation of `sprint11_inequality.md`, with
the common conditioner E suppressed. Set

    Delta = I(U;V)-I(U;V|W),
    L = I(U;W|V)+I(V;W|U).

The unproved target L3 is `Delta <= 3L`. At the proposed endpoint its two
sides are 7 and 6 in units H(S)/33. The eight-term identity audited in
`sprint12_leakage_stress_test.md` proves, for every auxiliary K,

    I(K;W) <= H(K|U)+H(K|V).

The identity uses only some of the full privacy and completion conditions.
One possible improvement was therefore to use the remaining premises to
reduce its coefficient. This test rules out that particular improvement,
even if K is required to come from the established source construction.

## An actual finite witness satisfying every local premise

Take the existing explicit F17 scheme and condition on E={1,2,4}, with
U=X0, V=X5, T=X3, W=X6. All dimensions below are in units log2(17).
The same calculation holds over F101 and in all fourteen rotations and
reflections of this context.

    H(S)=5, H(U)=H(V)=H(T)=8, H(W)=7,
    H(UV)=H(UW)=H(VW)=H(TW)=14,
    H(UT)=H(VT)=16, H(SUVTW)=19.

All displayed entropies are conditional on E. The checker verifies UT,
VT and UVW recovery, privacy of UV, UW, VW and TW, completion by S and
each of those four private pairs, U independent of T, V independent of T,
and I(U;V|S,T)=0. This is an actual seven-participant perfect scheme;
none of these assertions relies on a feasible abstract entropy vector.

For uniform linear variables, intersections of row spaces give common
linear statistics. The conditional intersection of U and W has dimension
one, as does that of V and W. Select one coordinate from each intersection
outside the E row space and call the two-coordinate tuple K. Exact row
reduction gives

    H(K)=2,
    H(K|U)=H(K|V)=1,
    H(K|UV)=H(K|W)=0,
    I(K;W)=2.

Consequently `I(K;W)=H(K|U)+H(K|V)` with both leakage terms positive and
equal. Every one of the eight nonnegative defects in the earlier identity
is exactly zero. No universal replacement of its right side by
`c*(H(K|U)+H(K|V))` with c<1 is possible under the full local premises.
UW and VW privacy do not repair such a uniform coefficient reduction.
The witness has Delta=0 and L=2, so it is not a counterexample to L3.

## Why this is also a genuine source-extension witness

An arbitrary auxiliary might fail the additional constraints of the
Csirmaz source reduction. Here those additional constraints can be checked
and the underlying raw copies can be realized explicitly.

The intersection of the conditional row spaces of UV and W has dimension
`I(W;UV)=2`. K spans this whole intersection. A linear change of coordinates
on W, allowing the known E coordinates, writes a raw conditional copy of W
over (E,U,V) as

    R_i = (E,K,Z_i),

where Z_i is a fresh uniform five-dimensional vector. The Z_i are mutually
independent and independent of the entire original source. This represents
the correct conditional law: given E,U,V the K component is fixed and the
other five W coordinates are uniform. In particular the copies retain all
original spectators and are conditionally IID with the required law.

For any nonempty set J of copy indices and any tuple A of original labels,

    H(A,R_J) = H(A,E,K)+5*|J|.

Subtracting five from every coordinate containing each individual source
label, exactly as in the source tightening operation, leaves the ordinary
finite distribution in which every tightened source is (E,K). Original
coordinates are unchanged. This is stronger than checking a few entropy
equations: the full spectator-preserving tightened profile is entropic in
this particular example.

Writing the aggregate source K_0 as the constant after conditioning on E,
and K_i=K for every i>=1, the exact support recurrences are

    H(A,K_1)=H(A,W)-5,
    H(A,K_i)=H(A,W,K_(i-1))-5,  i>=2,

for A=empty,U,V,UV. The checker verifies both equations. The family is
nested, permutation invariant, and stationary from its first nonzero stage.
Thus the sharpness example remains valid inside the legitimate source
family, rather than only for adversarial auxiliaries unrelated to it.

## An affirmative sufficient criterion: product blocks in the UV marginal

A different use of the same identity gives a valid sufficient source-law
criterion for Q. This is an elementary application, not a claim of a new
general information inequality or a new global lower bound.

Let A be an exact common function of U and V: H(A|U)=H(A|V)=0. The leakage
identity immediately gives I(A;W)=0 under U independent of T, the ST Markov
condition, and TW privacy. The exact interaction-information decomposition is

    Delta = I(A;W)+I(U;V|A)-I(U;V|A,W)
            -I(A;W|U)-I(A;W|V)+I(A;W|UV).

For this common function all three final terms vanish, giving

    Delta = I(U;V|A)-I(U;V|A,W) <= I(U;V|A).

If U and V are independent given A, this proves Q (Delta<=0) for every
admissible W, including nonlinear W and nonlinear secret and decoder laws.
Equivalently, this covers UV distributions that are mixtures of disjoint
product blocks, whose block label is determined separately by either side.
It covers every uniform linear UV marginal: its common row-space label
accounts for all mutual information, and the residual coordinates are
independent given that label. It does not say that arbitrary UV marginals
have this form.

The two auxiliary constructions here must not be confused. A is common to
U and V and is independent of admissible W. The earlier sharpness witness
K combines a common U,W coordinate with a common V,W coordinate; it is
determined by W and jointly by UV, but is not determined by either U or V.

For a general A determined jointly by UV, the same decomposition and leakage
identity instead give the rigorous bound

    Delta <= H(A|U)+H(A|V)+I(U;V|A)
             +I(U;T)+I(U;V|ST)+I(S;W|T).

This includes explicit premise defects. It suggests a potentially useful
joint extraction target, but this piece establishes no uniform small bound
on its right side for arbitrary admissible sources. For an exact common A,
I(U;V|A)=I(U;V)-H(A). Hence every realization of the proposed endpoint must
satisfy H(A)<=9/33 in normalization H(S)=1. With the original conditioner E,
use a label determined by (E,U) and (E,V), and the conclusion is
H(A|E)<=9/33. The endpoint's full UV mutual information is 16/33, so a
common label accounting for more than 9/33 is incompatible with that local
endpoint law. This does not establish that such a label exists.

This criterion also explains a useful restriction of the ribbon viewpoint.
When UV has the product-block form, the point (1,1) satisfies

    I(W;UV) >= I(W;U)+I(W;V)

for every admissible private W, since it is exactly Q. An ordinary ribbon
requiring this for every unrestricted auxiliary would fail whenever the
block label A is nonconstant: taking that auxiliary to be A would require
H(A)>=2H(A). Privacy makes W independent of A, so conditioning away the
common label is justified for admissible W. This is a sufficient criterion
for a privacy-restricted ribbon, not a universal ribbon assertion.

## A stochastic extension: a precise reduction to the minimum tension sum

The root proposed the following strengthening, independently checked here.
A need not be a deterministic function of UV. Generate it from an arbitrary
finite channel P(A|U,V), independently of (S,T,W) given UV. Put

    e_I = I(A;V|U)+I(A;U|V),
    G = I(U;T)+I(U;V|S,T)+I(S;W|T).

Then an exact seven-term identity is

    e_I+G-I(A;W)
      = I(U;T|A)+I(A;S|U,T)+I(A;S,T|V)
        +I(U;V|A,S,T)+I(A;T|W)+I(S;W|A,T)
        +I(A;U,V|S,T,W).

Every term on the right is nonnegative. One derivation starts from the
eight-term identity: write alpha=H(A|UV), subtract 2 alpha from both
sides, use H(A|UVST)=alpha, and use
H(A|STW)=alpha+I(A;UV|STW). These two equalities follow from the stated
auxiliary Markov condition. This yields I(A;W)<=e_I+G.

The interaction decomposition above still applies, and its last term
I(A;W|UV) now vanishes by that same Markov condition. Consequently

    Delta <= I(A;V|U)+I(A;U|V)+I(U;V|A)+G.

Every channel P(A|UV) admits the stipulated independent extension of the
original distribution. Taking the minimum over such channels therefore gives

    Delta <= C1(U;V)+G,

where C1 is the established minimum of
I(A;V|U)+I(A;U|V)+I(U;V|A). This quantity and its relation to saturable
sources are discussed by Banerjee and Griffith, *Synergy, Redundancy and
Common Information* (2015), equation (11) and Remark 2:
https://arxiv.org/pdf/1509.03706. Their definition permits a stochastic
auxiliary and gives the finite cardinality bound |A|<=|U|*|V|+2. The
quantity is not introduced by this research. Our calculation is a direct
application of the local privacy/Markov identity to that existing functional.

This makes the proposed tension direction mathematically concrete. The
endpoint numbers do not determine C1, which depends on the actual UV law
rather than only its three entropy coordinates. This reduction alone
provides no improvement of the main bound. The tempting further cap
C1(U;V)<=3L is in fact FALSE under the full local premises, as shown below.

The entire argument also holds conditioned on E by generating A through
P(A|E,U,V), independently of (S,T,W) given (E,U,V), and conditioning every
information quantity displayed above on E.

Define C1(U;V|E) as the infimum of the three conditional CMI terms over
channels P(A|E,U,V); the auxiliary is allowed to depend on E. Put
G_E=I(U;T|E)+I(U;V|S,T,E)+I(S;W|T,E). The same exact finite-law inequality
gives Delta_E<=C1(U;V|E)+G_E. Hence every sequence whose H(S)-normalized
profiles approach the verified symmetric endpoint face must satisfy

    liminf C1(U;V|E)/H(S) >= 7/33.

Indeed Delta_E/H(S) tends to 7/33 and G_E/H(S) tends to zero. This uses no
continuity of the optimized quantity and no bound on growing alphabets.
For unsymmetrized original schemes, average the fourteen context inequalities
before applying the forced averaged face; this gives an averaged necessary
condition and at least one such context. Alternatively balance an approaching
family by independent products of its fourteen relabeled schemes, preserving
perfectness and not worsening the maximum alphabet ratio. The fixed-context
statement then applies to that balanced family. No common-function label is
asserted to persist under limits.

## A further standalone tension estimate is disproved

The actual old quaternary completion has W independent of UV, so L=Delta=0.
Its UV support is connected and I(U;V)=1 bit. Yet C1(U;V)>0. The cited
cardinality bound restricts the optimizing channel to at most 66 auxiliary
values. That is a compact set with a continuous entropy objective, so the
minimum is attained. If the minimum were zero, all three nonnegative CMI
terms would vanish. The first two give

    P(A|u,v)=P(A|u)=P(A|v)

along every positive UV edge. Connectedness makes this law constant, hence
A independent of UV. The third term would then equal I(U;V)=1 bit, a
contradiction. Thus C1(U;V)<=3L is false under all local premises.

This is not a counterexample to L3: its Delta is zero. It rules out only
that standalone intermediate cap. A bound using additional full cyclic
numerical conditions, or a relation retaining W's actual role, remains
possible. The independently implemented probability and entropy checks in
`research_sprint13/review/check_stochastic_tension_review.py` reconstruct
this control and verify its connectedness, one-bit correlation and W
independence. The positivity argument is analytic, not a numerical minimum.

## What remains possible

This result does not rule out a joint restriction on source residual
information, leakage and successive source stages. In the witness,

    (I(W;UV|K_0), e_0) = (2,0),
    (I(W;UV|K_i), e_i) = (0,2),  i>=1.

The leakage coefficient is sharp, but the existing general estimates on
growth and telescoping terms need not be simultaneously sharp on this
example. A useful new result would constrain that simultaneous behavior
near the proposed endpoint. The present test supplies no such result.
The previously certified stationary Shannon source model at 50/33 also
means that merely combining more Shannon consequences of those same
extension constraints cannot provide the missing argument.

The root's weighted decoder-rectangle representation offers a different
way to encode actual finite sources and W labelings. This note does not
claim that this representation already proves L3 or produces a candidate
violating it. A decisive next test would identify a structural restriction
on valid W labelings that yields a source-uniform inequality, or exhibit
one fully verified finite labeling violating L3. Enumerating a growing
list of entropy relaxations is not a substitute for either outcome.

## Reproducible checks and scope

`research_sprint13/leakage/check_stationary_source.py` uses only the Python
standard library and independent finite-field elimination. It imports no
construction verification module. It checks the two construction JSON
files, every listed local premise, the eight zero defects, the K ranks,
and both source recurrence types in all 28 field/context combinations.
The JSON output includes explicit K rows, so the witness is independently
reconstructible. These are AI-assisted exact checks, not human peer review.

`research_sprint13/leakage/check_common_part_identity.py` separately expands
four integer entropy identities, including the interaction decomposition,
the leakage sum, the general functional-A bound, and the common-function
conditional-information formula. Its JSON records the precise sufficient
criterion and scope. No solver or floating arithmetic is used.

`research_sprint13/leakage/check_stochastic_tension.py` independently checks
two unconditional integer coefficient identities. The first recovers the
seven-term identity after two explicit auxiliary-Markov defects vanish;
the second expresses the tension bound using ten nonnegative conditional
mutual informations after those defects and I(A;W|UV) vanish. This avoids
assuming the auxiliary is deterministic or silently discarding its noise.

Nothing here resolves whether L3 holds for arbitrary finite perfect local
schemes, whether it extends robustly to the relevant almost-entropic face,
or whether a local counterexample extends to a complete cyclic scheme.
In particular, finite endpoint exclusion alone would not prove a strict
lower bound on the unrestricted infimum. The stable manuscript is unchanged.
