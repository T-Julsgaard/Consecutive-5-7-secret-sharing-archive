# Sprint 5: audit of sequential adaptive source extensions

20 October 2026. This note establishes a new necessary extension premise,
not a new bound. The two-family extension below is sequential. It does
not impose the cross-family recurrence disproved for simultaneous sources
in Sprint 2.

## The extension and its equations

Let N be the eight original labels. For original target a0 and support
M0, first construct m0 conditionally independent copies of a0 over M0 and
individually tighten them. The resulting almost-entropic profile g on
(N,V1,...,Vm0) preserves N, obeys H(Vi|M0)=0, and may be made invariant
under permutations of V. Put c0=H(a0|M0). Its own-family equations are

    H(T,V_[k]) = H(T,a0,V_[k-1]) - c0,  T subset M0.

They hold in this first marginal, before any later W is retained.

Choose another original target a1 and original support M1. The actual
second conditioning base is

    B1 = (M1, V1,...,Vm0),

not M1 alone. Construct m1 conditionally IID copies Rj of a1 over B1,
independent of all remaining old labels conditional on B1. Individually
tighten Rj by c1=H(a1|B1), giving Wj. Then

    H(Wj|M1,V_all)=0,

and, for T subset M1, ANY subset J of the earlier V labels, and l>=1,

    H(T,V_J,W_[l]) = H(T,a1,V_J,W_[l-1]) - c1.

Proof: conditional on B1, a1 and all Rj have the same product conditional
law. The retained variables (T,V_J) are part of B1, so their joint law
with that exchangeable tuple is invariant when a1 and one Rj exchange.
Subtracting l*c1 on the left and (l-1)*c1 on the right gives the equation.
This proof does not require retaining every V in the entropy expression;
it does require that every V belongs to the conditioning base used by the
sampler. It does not justify retaining W in earlier V recurrences.

Each later Rj satisfies H(Rj|all other labels)=c1 before tightening. Prior
W-coordinate subtractions cancel in subsequent conditional entropies, so
all individual tightening amounts remain c1. Thus the final profile is
almost entropic and preserves the entire first-stage marginal.

In particular, the later sources need not be functions of M1 alone.
Earlier V remain functions of M0 in every larger context, by Shannon
monotonicity of conditional entropy. Consequently W are also functions
of (M1,M0), but no stronger original-only support is assumed.

## Almost-entropic approximation and permutation symmetry

The first tightened profile need not be entropic. Take a sequence of
scaled finite entropic profiles converging to it. For each approximation,
perform the second conditional-copy construction and individual
tightenings. The coordinate-tightening theorem applies at every finite
stage. The second-stage c1 values converge because they are differences
of existing entropy coordinates.

Entropy symmetry of the first marginal alone is insufficient to assert
that its distribution, or its conditional sampler, is invariant under
permutations of V. This is repaired after constructing the full second
extension: average that complete profile over every V permutation.
The first marginal is unchanged in the limit. All later equations indexed
by arbitrary V subsets, all support equations, and c1 are invariant under
this averaging. Independent concatenation realizes sums at the entropic
approximation level; closure and positive scaling give the stated
almost-entropic average. The W permutations may be averaged too.

For each finite m0,m1 the auxiliary coordinates are uniformly bounded.
Indeed H(Vi)<=H(a0) and H(Wj)<=H(a1), since an untightened source has the
target entropy and its tightening amount is nonnegative. Every joint
entropy is bounded by the sum of its singleton entropies. A convergent
subsequence of the full finite extension therefore exists, and all the
stated equalities survive. No exchange of an infinite source limit with
an entropic realization, and no infinite exchangeability theorem, is used.

## What endpoint infeasibility would mean

Any actual scheme has this finite almost-entropic extension. A feasible
rational Shannon or finite non-Shannon relaxation would establish only
that the selected necessary constraints coexist. It would not establish
an almost-entropic profile or a scheme.

Conversely, EXACT infeasibility of one such finite closed relaxation at
50/33 would rule out schemes approaching 50/33, not just schemes attaining
it. Normalize H(S)=1 and assume a sequence with maximum share entropy
converging to 50/33. All original and auxiliary coordinates above are
uniformly bounded. Legitimate dihedral symmetrization preserves perfect
sharing and the objective. A convergent subsequence of these finite
extensions would satisfy the endpoint relaxation, a contradiction.
An exact rational separation certificate is preferable because it also
gives an explicit stronger bound. Numerical infeasibility alone is not
such a certificate.

## Independent checker

`research_sprint5/audit/check_adaptive_profile.py` uses only the standard
library and imports no LP generator, project entropy model, or solver.
For full rational input coordinates it enumerates every elemental Shannon
row in the two count orbits, verifies original perfectness and dihedral
symmetry, verifies both functional premises with the correct bases, and
checks the earlier and later recurrences in their respective valid
contexts. Optional conditioned information rows use literal disjoint
labels and the existing explicitly saved inequality specifications.
Neither numerical closeness nor a solver status is accepted as proof.

The positive control `test_adaptive_profile.py` computes the complete
profile of the verified F17 scheme concatenated over all fourteen
dihedral images, with linear intersection sources and two copies in each
family. The independent checker passes 30,986 elemental Shannon rows,
96 support equations and 256 copy equations at ratio 8/5. In every one
of the fourteen components the later adaptive intersection source has
three more dimensions than the source conditioned on M1 alone. This
confirms that the adaptive construction really changes the source, rather
than merely imposing the previously invalid extra equation on an old
simultaneous source. A deliberately negative entropy is rejected.

The exact candidate `adaptive_s3_4_2_exact.json` independently passes
55,050 elemental Shannon rows, 144 support equations, 448 copy equations,
81 conditioned information inequalities, and 101 endpoint face checks
(17 original values and 84 first-family checks). The information manifest
is checked for completeness against all applicable saved inequalities and
every represented other-family conditioner count. Its later noise is
17/33, whereas H(a1|M1) on the original marginal is one. The endpoint is
therefore feasible for this genuine adaptive 4+2 relaxation. This does
not establish any almost-entropic realization.

Three subsequently discovered literal mixed-family Zhang--Yeung
substitutions violate that first rational witness. The separate standard
library audit `check_mixed_screen.py` recomputes their exact negative
slacks independently. Thus that particular first witness is demonstrably
not almost entropic; this observation does not exclude all endpoint
extensions. After adding the three universally valid inequalities,
`adaptive_s3_4_2_cuts_exact.json` again passes the full independent checker
at 50/33, with three additional mixed-ZY checks. This is a stronger finite
feasibility certificate, not a claim that every possible mixed substitution
or every universally valid entropy inequality is satisfied.

Finally `check_all_mixed_zy.py` independently enumerates the ENTIRE
distinct-atomic mixed-family Zhang--Yeung scope on that strengthened
witness, using only exact Python integers after multiplication by the
common denominator 58989212521094492736. All 475,648 ordered atom-type
rows, including harmless duplicates, pass; the minimum slack is zero.
The scope includes both families among the four distinct atomic labels,
every disjoint original conditioner, and every count of remaining
source conditioners. Its complete count is independently explained by
atom multiplicities (V,W,original):

    (1,1,2): 344064; (1,2,1): 49152; (2,1,1): 73728;
    (2,2,0): 4608; (3,1,0): 4096.

This audit took approximately two seconds on bounded local CPU. The
root screen's smaller 316,416 count removes some polynomial duplicates;
the exact audit deliberately permits them. The result is not a test of
grouped-variable substitutions, all higher-variable inequalities, or
every single-family atomic Zhang--Yeung substitution. No all-horizon
adaptive extension theorem follows from a 4+2 witness.

This audit is AI-assisted and does not substitute for human review of
the cited almost-entropic tightening theorem.
