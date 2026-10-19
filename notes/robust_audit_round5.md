# Round 5 independent source and priority audit

Date: 19 October 2026. This track independently read the complete primary
Csirmaz construction, challenged the conditional modification, screened a
higher-variable inequality family, and checked the priority of a proposed
finite-alphabet theorem. No manuscript edits were made by this track.

## Source validity and stronger recurrences

The primary source is L. Csirmaz, *Revisiting the Stability of the Ingleton
Inequality: A Tropicalization-Free Approach*, arXiv:2607.16773v1, 18 July 2026:
[primary HTML](https://arxiv.org/html/2607.16773v1). Construction 1, Claim 3,
Lemma 6 and Construction 2 are the relevant statements. The source retains
the entire original entropy profile; its additional labels need not be finite
random variables, because the construction works on the almost-entropic cone.

I found no flaw in the conditional initialization z0=E or in the sharpened
averaging argument in `notes/universal_gap.md`. The reasons are substantive:

* E is determined by M, so H(z0|J,M)=0 for every spectator tuple J. This is
  exactly the induction's required initial value. Each subsequent zi contains E.
* Claim 3's induction acquires H(E|T). That term is zero for the particular
  conditioning tuples x and y, which each determine E.
* The source applies AK reduction over the entire original label set N.
  For every original subset T, H(T,wi)=H(T,zi)-alpha_i, where
  alpha_i=H(zi|N)=i H(a|M). Thus spectators are preserved jointly with each
  individual auxiliary, rather than being silently discarded.
* This gives H(E|wi)=0 and H(wi|M)=0. In particular w0 is equivalent to E.
* The two conditional-defect identities, and r_i=D_i+q_i, are exact chain
  identities under H(wi|x,y)=0. Individual q_i need not be nonnegative.
  Only their telescoping sum is bounded. No common minimizer of separate
  error terms is assumed: the proof averages their weighted sum.

`robust_round5/audit/check_source_identities.py` independently expands the
sharpened identities as integer entropy-coordinate expressions. It imports
no project entropy or solver code.

The parent's stronger recurrence is valid. Put c=H(a|M). Construction 1 gives
H(T,z_(i+1))=H(T,a,zi) for **every literal subset T of M**. Subtracting the
two AK constants yields

    H(T,w_(i+1)) = H(T,a,wi) - c.                 (R)

For M={x,y}, the four contexts are empty, x, y and xy. The empty context and
the x/y contexts imply

    H(w_(i+1))-H(wi) = I(a;xy|wi),
    H(w_(i+1)|x)-H(wi|x) = I(a;y|x,wi),
    H(w_(i+1)|y)-H(wi|y) = I(a;x|y,wi).

These identities are stronger than a mutual-information recurrence alone.
They do **not** assert a deterministic nesting of wi inside w_(i+1). The AK
steps do not preserve arbitrary auxiliary-to-auxiliary joints. Nor is (R)
known for an arbitrary spectator T outside M.

M may instead consist of the five individual original share labels with mask
55. Take a as a separate deterministic aggregate with mask 86. The source's
partition concerns labels; overlap of a's underlying shares with M is harmless.
The other original share labels and the secret remain spectators. Then (R)
holds for all 32 literal subtuples of M simultaneously, with c=H(A86|X55).
Taking M as all seven original shares is also valid, but then c=0 and the
first stage is equivalent to the ordinary aggregate (a,E); it is not a free
small-defect extension.

## Symmetry restriction and exact family screening

Source Theorem 10 itself can be applied directly to any four aggregate
marginal, because its conclusion is an inequality on those four labels.
However, its symmetry proof does not authorize a full-profile auxiliary
symmetry obtained by swapping two distinct aggregate targets and fixing all
original share labels. Deterministic aggregate relations generally forbid
that swap. Equal singleton entropies are insufficient.

An exact enumeration of the 14 dihedral permutations shows that the stabilizer
of E22 and the unordered pair {B23,C54} contains only the identity. Thus this
particular choice has no dihedral interchange of distinct targets while
preserving its conditioning groups. This rules out that proposed symmetry
shortcut, not the use of Theorem 10 as an ordinary four-variable inequality.

I screened source Theorem 11's infinite six-variable family against the
entire nine-variable rational 50/33 relaxation witness. The larger screen
uses every pair x,y chosen from the nine singleton labels and the additional
aggregate masks 22,23,54,55,86 (14 distinct labels, 91 pairs); it checks both
the unconditional and E22-conditioned versions. For each such pair it
minimizes over **all 512 aggregate choices** for each of a,b,c,d. The two
Ingleton blocks separate, so this is an exact pairwise minimization, not
sampling a tiny fraction of quadruples. The complete integer range k>=1 is
covered by minimizing C+(k-1)D+J/k: for D>0 its minimizing integers neighbor
sqrt(J/D); for D=0 its infimum is C.

All 182 pair/conditioner cases pass. The focused slice x=B,y=C,a=A likewise
passes; its best tested slack is 391/297 unconditionally and 5/9 after
conditioning on E. This does not prove that all substitutions of the family
pass, because x,y are selected from the stated finite label collection. It
does give a reproducible reason not to repeat this natural slice.

Programs and exact output:

* `robust_round5/audit/source_family_screen.py` and `.json`;
* `robust_round5/audit/broader_family_screen.py` and `.json`.

The conditional family is valid: apply the homogeneous inequality to each
finite conditional distribution, average, and then pass continuously to the
almost-entropic closure. It is not an assumed lifting of an arbitrary
conditional auxiliary construction.

## Finite-alphabet discovery: correct but already implied by prior work

The proposed binary-secret/ternary-share impossibility proof is correct.
For f=P(X|0)-P(X|1), privacy removes every product Fourier component supported
on an unauthorized set. Recovery forbids opposite signs across pairs of
share tuples differing only within the complement of an authorized set.
Padding smaller share alphabets to three is legitimate. The simple q-ary
Hamming adjacency A=sum_i Mi already suffices: on a component supported on F
its eigenvalue is 14-3|F|. Every remaining F has at least five labels, so the
quadratic form is strictly negative for nonzero f; recovery makes it
nonnegative. This contradiction uses no uniformity of the share distribution.

**Priority correction:** this conclusion is already an immediate corollary of
Andrej Bogdanov, Siyao Guo and Ilan Komargodski, *Threshold Secret Sharing
Requires a Linear-Size Alphabet*, Theory of Computing 16(2), 2020, Theorem
1.2, PDF page 3. [Journal record](https://theoryofcomputing.org/articles/v016a002/),
[primary PDF](https://theoryofcomputing.org/articles/v016a002/v016a002.pdf),
DOI 10.4086/toc.2020.v016a002.

Their theorem gives q >= (r+1)/(r-s) for a binary-secret (s,r,n)-ramp scheme.
The cyclic structure has privacy for every four-set and recovery for every
six-set, so it is a (4,6,7)-ramp scheme. Hence q>=7/2, and integral alphabets
require q>=4. The spectral calculation is a convenient specialized proof of
a known consequence; it must not be advertised as a new finite-alphabet
bound. Restricting a larger secret alphabet to two values gives the same
exclusion, without improving its novelty or its asymptotic significance.

There is also an exact stopping condition for this prior method. In the
authors' general-access game, let Alice choose uniformly among the seven
minimal five-sets. Against a five-set Bob her expected payoff is
(1-2 theta+4 theta^2)/7; against a six-set it is (2-5 theta)/7; against the
full set it is 1. All are nonnegative for theta<=2/5. Thus their relaxation
cannot exclude q>=7/2 here; its bound is exactly the known ramp threshold.

At q=4, a dihedrally invariant nonnegative spectral matrix supported on
single-coordinate and adjacent-pair changes also cannot produce the proposed
contradiction: on every authorized five-set its eigenvalue is w1+7w2>=0
(plus any nonnegative diagonal weight). This is a limitation of that specified
certificate class, not a construction with alphabet four.

`robust_round5/audit/check_alphabet_priority.py` checks these game payoffs and
spectral values exactly with fractions. No new theorem about c(5,7) follows
from this finite-alphabet audit.

## Bounded refreshed priority search

Queries included exact cyclic/consecutive secret-sharing terminology, the
ratios 50/33 and 8/5, and the new extension paper's identifier. No new primary
publication settling c(5,7) was located. This is a bounded search, not an
exhaustive priority guarantee. The 2025 Herranz--Saez paper remains the
direct source framing (k,k+2)-circle-consecutive structures as an open family:
[publisher primary text](https://link.springer.com/article/10.1007/s10623-025-01651-7).

## Degenerate selected auxiliary and convex barriers

An independent coordinate reconstruction verifies **all 512** substitutions

    h(T) = h((T without U) union E) whenever U belongs to T.

In particular the auxiliary in `sharpened_k_4.json` is entropy-equivalent to
E22: H(U)=H(E)=50/11 and U determines E. The check is
`robust_round5/audit/check_degenerate_auxiliary.py`. The selected auxiliary
is therefore not a genuinely additional variable at this relaxation witness.

The parent independently computed exact matrix ranks and found the entire
original eight-variable profile to be

    (28/33) * h_endpoint(t=23/4) + (5/33) * h_F17,dihedral-average.

I audited the resulting barrier argument. Grouping and common conditioning
are linear coordinate maps. The old endpoint passes every homogeneous
four-variable entropy inequality, by the previously verified four-variable
Shannon/Ingleton-cone argument; the F17 endpoint is entropic. Their convex
combination therefore passes every such inequality. Substituting U by E
extends the barrier to every nine-variable grouped substitution of this
selected witness, with arbitrary common conditioning. This does not cover
essentially conditional extension implications or inequalities involving
five or more grouped labels.

A similar convex argument applies to each **specified** copy-extension
feasibility class: the source-marginal and copy constraints are linear, and
the Shannon extension cone is convex. Extensions of the two endpoints can
be combined. This is not permission to assume that extensions for different
copy patterns coexist jointly, nor does it prove the mixed point entropic.

## New copy searches, exact scope and independent checks

Before detecting the degeneracy, the following fixed-witness searches were
completed. All constraints include the full elemental Shannon system.

* 1,784 one-copy cases on the selected U=E witness: copy U over every one
  of the 256 original conditioners; copy each original singleton over every
  conditioner containing U and excluding that singleton (1,024 cases); and
  copy the aggregate (U,one original singleton) over every disjoint original
  conditioner of sizes one through three (504 cases). All pass exactly.
* A broad separately labelled joint (U,one original singleton) copy batch
  was stopped after 640 exact feasible cases upon the degeneracy finding.
  Its partial records are retained rather than claimed complete.
* The potentially less redundant residual was then reduced to 80 cases:
  copied singleton outside E, conditioner disjoint from E and that singleton.
  All 80 pass exactly. Other patterns coarsen joint copies of at most three
  original components; the older endpoint's complete such tests plus the
  convex argument explain their feasibility.

The independently implemented standard-library checker
`robust_round5/audit/check_auxiliary_copies.py` verifies all 1,784 one-copy
and all 80 residual joint-copy records, checking the full ten-/eleven-variable
elemental inequalities and every conditional-copy identity from scratch.
It independently verifies complete coverage of the 1,784-case class. The
search programs also check reconstructed rational solutions using bounded
integer arithmetic; no numerical feasibility is promoted to proof.

These facts prompted a useful pivot to a genuinely nontrivial auxiliary:
the first stage W1 from `robust_round5/entropy/exact_all_8.json`, whose
entropy is 53/11 rather than 50/11. On this profile:

* The same complete 1,784-case one-copy class passes, with independent
  standard-library exact verification.
* The Csirmaz Theorem 11 screen was expanded to all 34 selected x,y labels:
  the nine singleton labels, masks 22,23,54,55,86, and the 20 free
  auxiliary-containing aggregate closures. All 1,122 pair/conditioner cases
  pass for every positive integer k and every aggregate a,b,c,d among all
  512 subsets. Only the specified x,y collection is covered.
* A source-specific AK lift also passes exactly. Add Z as a copy of original
  share 6 over M55 and impose, for all 256 original spectator subsets T,

      H(Z,E,T) = H(W1,T) + H(share6|M55).

  This is the marginal relation supplied by the source's AK reduction of
  (E,Z), beyond ordinary one-copy feasibility. The saved ten-variable
  witness and independent checker verify these additional equalities.

Principal artifacts are `copy_auxiliary_full.json`,
`joint_auxiliary_novel_four.json`, `copy_stage1_full.json`,
`copy_stage1_ak_lift.json`, and `broader_family_stage1_expanded.json` under
`robust_round5/audit/`. The stage-profile input is recorded in the JSON so
these are not silently mistaken for tests of the older selected auxiliary.
There is no new lower bound or nonlinear construction from these searches.
