# Focused piece 13: a robust correlation condition and an actual decoder test

20 October 2026, Europe/Copenhagen. Both directions authorized after piece 12
were initiated and subjected to exact independent checks. **The unrestricted
bounds remain 50/33 <= c(5,7) <= 8/5.** L3 is neither proved nor refuted, and
no competitive nonlinear scheme was found. The stable manuscript is unchanged.

## 1. An affirmative, robust proof-side reduction

Use the established local context E,U,V,T,W,S. Suppress E initially, and put

    Delta=I(U;V)-I(U;V|W),
    L=I(U;W|V)+I(V;W|U),
    G=I(U;T)+I(U;V|S,T)+I(S;W|T).

For ANY stochastic auxiliary A generated from UV independently of STW given
UV, an exact seven-term Shannon identity gives

    I(A;W) <= I(A;V|U)+I(A;U|V)+G.

The interaction-information decomposition consequently proves

    Delta <= C1(U;V)+G,                            (1)

where C1 is the EXISTING minimum of
I(A;V|U)+I(A;U|V)+I(U;V|A) over stochastic channels P(A|UV). It is the
minimum tension sum, defined in Banerjee--Griffith (2015), equation (11).
The quantity and standard common-information methods are prior work;
this piece derives their application with the stated secret-sharing defects.

Equation (1) is valid for arbitrary finite joint laws with the displayed
defect budget, not merely exact endpoint schemes. The common-conditioned
version allows the auxiliary channel to depend on E. The forced endpoint
has Delta_E/H(S)=7/33 and G_E/H(S)=0. Hence any profile-converging sequence
approaching that face must have

    liminf C1(U;V|E)/H(S) >= 7/33.                 (2)

This uses the finite inequality at each stage, so it assumes neither fixed
alphabets nor continuity of C1. For unsymmetrized original schemes, average
the fourteen context inequalities to obtain an averaged necessary condition.
Alternatively take independent products of the fourteen relabeled schemes
first; this balances the profile without worsening the maximum alphabet ratio.
Do not assert that every named original context has the averaged profile.

This is a robust NECESSARY condition, not an infimum improvement. No global
upper estimate contradicting (2) is established. Exact seven- and ten-CMI
certificates and a separate conditioned-coordinate implementation verify
the reduction. Proof and scope: `sprint13_leakage.md`; independent audit:
`sprint13_rectangle_review.md`.

## 2. Two tempting proof shortcuts are ruled out by actual schemes

The generic leakage coefficient one cannot be lowered even within the
legitimate tightened source construction. In both actual F17/F101 schemes,
every one of fourteen contexts has an explicit K with

    I(K;W)=2, H(K|U)=H(K|V)=1,
    H(K|UV)=H(K|W)=0.

Every one of the earlier eight defects vanishes. Raw conditional copies
are (E,K,fresh five-dimensional noise); source tightening leaves all
nonzero source stages equal to (E,K). Thus this is an actual stationary
source control, not just a feasible entropy profile. A new joint tradeoff
could still exist; a uniform coefficient below one cannot.

Also, the tempting intermediate estimate C1(U;V)<=3L is FALSE under all
local premises. The old quaternary completion has L=Delta=0, but its UV
graph is connected with I(U;V)=1 bit. C1 is strictly positive: if its
attained minimum were zero, the two auxiliary Markov conditions would
make A independent of UV on this connected graph, leaving the third term
equal to one. Compact attainment uses the cited finite auxiliary cardinality
bound. No numerical minimization is used. This does NOT refute Delta<=3L.
It prevents promoting a valid tension reduction into an invalid short proof.

A separate affirmative source criterion survives: an exact common label
A=f(U)=f(V) is independent of admissible W. Therefore
Delta=I(U;V|A)-I(U;V|A,W). If UV is a mixture of disjoint product blocks,
Q holds even with nonlinear remaining variables and decoders. Such a
label is not guaranteed generally; endpoint common labels must satisfy
H(A|E)/H(S)<=9/33. These are sufficient/necessary source criteria, not
an unrestricted lower bound.

## 3. A concrete nonlinear decoder was tested and rigorously excluded

The nine-symbol seed uses the nonidentity involutions of S4. A consecutive
five-share decoder multiplies its permutations and applies the product
to a fixed anchor among four states. Four secret colors give a prospective
ratio log(9)/log(4)<8/5. All seven decoders are explicitly specified.

The exact 9^7-word scan finds supports of sizes 2187,408,408,408. Privacy
support pruning eliminates every row; no weight optimization is needed.
The useful result is a GENERAL proof covering this entire decoder mechanism:
for cyclic permutation letters on r states, window length k and cycle
length n, if gcd(n,k)=gcd(k,lcm(1,...,r))=1, every window fixing the anchor
forces every individual letter to fix it. For n=7,k=5,r=4 this applies.
Singleton privacy then propagates the anchor-secret restriction to every
secret, making any other secret impossible.

The theorem permits arbitrary participant alphabets, participant-dependent
maps into Sym(4), correlations and probability weights. It does not cover
general contextual decoders or position-dependent output interpretations.
Sharp-assumption controls show why five action states or noncoprime cycle
lengths escape the lemma. A second four-color conjugacy-class decoder
proposal fails through a visible singleton parity invariant. Both proofs
are elementary and independently audited; no historical novelty is asserted.

Details: `sprint13_nonlinear_decoder.md`. This is a mechanism-level privacy
obstruction, not a theorem excluding all four-secret/nine-symbol schemes.

## 4. A complete finite local interface for the next decisive test

`sprint13_rectangle_normal_form.md` proves a necessary-and-sufficient
description of ALL finite local laws under the stated full local premises,
with uniform secret and arbitrary positive share probabilities. Independent
UT and VT decoding supplies balanced partitions; conditional independence
forces the core law to be the product of the three marginal weights on
each allowed decoder rectangle. UV privacy requires the same support
decomposed for every secret. W must satisfy unique-completion labels and
exact weight balances for UW,VW,TW.

This is not a restriction to the two old cores. Conversely it is not a
classification of arbitrary global schemes away from the endpoint, nor
an automatically valid almost-entropic support description. Two independent
probability implementations accept actual uniform and nonuniform controls
and reject broken privacy, decoding and probability examples.

The next useful object is an actual new rectangle/label design or a new
compatibility inequality for those labels. On the global construction
side, a new decoder must avoid the proved anchor/parity invariants and
pass all fourteen private projections. Nonassociative or contextual
mechanisms remain possible but no successful seed is known. Do not rerun
the anchored-product family, generic leakage-coefficient optimization,
the false standalone tension cap, or the previously exhausted cores.
Do not scale a blind search merely because these ingredients are now explicit.

## Reproduction and preservation

Standard-library exact checks:

    python research_sprint13/leakage/check_stationary_source.py
    python research_sprint13/leakage/check_common_part_identity.py
    python research_sprint13/leakage/check_stochastic_tension.py
    python research_sprint13/root/check_rectangle_normal_form.py
    python research_sprint13/review/check_rectangle_review.py
    python research_sprint13/review/check_stationary_review.py
    python research_sprint13/review/check_stochastic_tension_review.py
    python research_sprint13/nonlinear/audit_involution_automaton.py
    python research_sprint13/nonlinear/check_decoder_obstructions.py

The archived discovery scan `nonlinear/involution_seed.py` additionally
requires NumPy; it was bounded to 4,782,969 words and took about seven seconds.
The proofs do not depend on floating-point optimization or that scan.
All checks pass. Independent reviews are AI-assisted, not human peer review.
The paper/output match stable 8871149 exactly. All commits remain local;
no push, publication or manuscript integration. Stop after this piece.
