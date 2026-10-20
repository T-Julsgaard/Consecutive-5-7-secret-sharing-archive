# Focused piece 10: the quantitative local problem and a nonlinear control

20 October 2026. **The unrestricted bounds remain 50/33 <= c(5,7) <= 8/5.**
No full endpoint realization, endpoint exclusion, improved infimum bound, or
better cyclic scheme was established. The verified paper and stable branch
are preserved. This piece stops at a reproducible local checkpoint.

## Research question and result

Piece 9 ruled out a bottleneck proof based solely on qualitative cyclic
properties. This piece investigated the missing numerical correlations
instead, concentrating on E=(X1,X2,X4) and U=X0,V=X5,T=X3,W=X6.

The candidate endpoint reduces to the known four-participant access structure
with minimal authorized sets UT,VT,UVW (Stinson 1992, structure #12). Its full
five-label entropy profile is more restrictive than that access structure's
ordinary 3/2 complexity. In units H(S)/33 it requires

    S=33; U=V=T=50; W=42;
    UT=VT=100; UV=UW=VW=TW=84;
    every residual triple, and full=117.

Every private pair plus S determines the full tuple; UT and VT are independent,
and I(U;V|S,T,E)=0. These are necessary endpoint relations, not a realized law.
The classical Capocelli pair bound has slack 1/33, so it gives no contradiction.

The strongest concrete control here is an ACTUAL nonlinear law realizing all
sixteen coordinates on S,U,V,T at integer scale 33. It has a 33-bit secret,
50-bit U,V,T, total entropy 117 bits and I(U;V)=16 bits. Its UV support graph
is connected, hence the only deterministic common functions of U and V are
constant. The law satisfies the secret privacy, both pair decoders, private
UV completion and exact Markov relation. Two independently implemented
finite enumerators check its elementary blocks and every marginal coordinate.

This defeats a deterministic-common-part shortcut at the exact numerical
three-share marginal, beyond a generic probability counterexample. It does
NOT provide W, realize the full conditional profile, or yield a cyclic scheme.
Its significance is to identify where a genuinely nonlinear argument is needed.

## What was proved and exactly what the tests exclude

1. **Independent padding classification.** Every independent noise layer
   preserving authorized-five independence and private-five reversibility has
   H(Y_A)=min(|A|,5)q. This holds for arbitrary finite nonlinear/nonuniform noise.
   Appending it changes (D,J,r) by (2q,0,q), so it cannot invalidate r<=D or J<=D
   when the base satisfies them. Coupled changes of source and decoders remain
   outside this theorem. Proof: sprint10_probability_controls.md.

2. **Local linear obstruction.** A quotient-and-lift argument excludes the
   displayed five-label profile for linear sources. Its decisive dimensions
   are 9,8,7 at the integer scale. This explains the already known distinction
   from the linear optimum; it adds no universal bound. The common-subspace
   step does not generalize merely from conditional independence.

3. **Specified copy relaxation remains feasible.** Jointly copy (U,V) over
   (S,T), retaining W. A seven-label exact rational vector satisfies all 44
   original/copy equalities, all 679 elemental Shannon rows, and all 3,360
   distinct atomic Zhang--Yeung substitutions with arbitrary remaining-label
   conditioning. The minimum slacks are zero. A separate implementation
   rebuilds these constraints and rejects an altered-coordinate control.
   These exact feasible constraints cannot exclude the endpoint. The result
   does not assert feasibility of all information inequalities, an almost-
   entropic realization, or a finite probability distribution.

4. **Finite combinatorial target.** Under exact finite alphabet-endpoint
   attainment and piece 6's uniformity result, the remaining local task is
   compatible biclique partitions and secret-dependent W colorings of a
   regular bipartite UV support graph. The graph has b^50 vertices on each
   side, degree b^34, and b^17 by b^17 rectangles. W requires simultaneously
   fixed palettes, proper colorings, rainbow rectangles and different colors
   across secrets on each edge. The required W entropy is an average over E;
   it is not imposed separately at each E value. These are necessary finite
   conditions, not a robust endpoint exclusion.

Root manually reviewed the independent-padding slack identity, the linear
lift proof, the conditional copy/compactness argument and the palette counts.
The nonlinear control and copy certificate received separately implemented
checks. These are independent AI-assisted implementations, not human peer review.

## The precise next target

Under the full local privacy, decoding, private completion, UT/VT independence
and Markov premises, determine whether

    H(W|E)+H(U|E)+H(V|E)+H(S) <= 2 H(UV|E)                 (Q)

holds for arbitrary variables, or find an actual counterexample. This is the
previous r<=D target, now isolated in a fully specified smaller information
problem; it is not a newly proved inequality. In general

    r-D = I(U;V|E)-I(U;V|W,E).

Thus (Q) asks whether those secret-sharing requirements force nonpositive
triple interaction information. The endpoint violates (Q) by 7/33; the actual
F17 conditional profile saturates it. A proof must use simultaneous W
compatibility: the exact nonlinear S,U,V,T control shows why replacing UV
correlation by a common component is not justified.

For improving the unrestricted infimum, the useful positive result is a
closed almost-entropic version or a robust normalized inequality with controlled
defect penalties. Proving only finite endpoint impossibility is insufficient.
A nonlinear W completion would be a meaningful mechanism to investigate, but
would still need to extend to all seven participants. Do not repeat a large
copy search without a new structural argument or a falsifiable target.

## Reproduction

Run from the repository root with standard-library Python:

    python research_sprint10/candidates/local_profile.py
    python research_sprint10/candidates/check_markov_commonpart.py
    python research_sprint10/controls/check_independent_padding.py
    python research_sprint10/root/copy_challenge.py
    python research_sprint10/controls/check_local_copy.py
    python research_sprint10/root/nonlinear_core.py
    python research_sprint10/candidates/check_nonlinear_core_review.py

Only rediscovery of the saved copy point requires SciPy:

    python research_sprint10/root/copy_challenge.py --discover

The solver is capped at 20 seconds; the completed run took a few seconds.
All proof checks are exact rational/integer calculations. The nonlinear source
is verified through 128 and 32 elementary outcomes, with tensor additivity
rather than enumeration of 2^117 outcomes.

Supporting notes: sprint10_quantitative_candidates.md,
sprint10_nonlinear_core.md, sprint10_nonlinear_core_review.md,
sprint10_local_copy_audit.md, sprint10_probability_controls.md.
No push, publication, PDF edit or stable-branch change.
