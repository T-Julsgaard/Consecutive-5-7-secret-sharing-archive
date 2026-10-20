# Focused piece 12: global compatibility and a critical research reset

20 October 2026, Europe/Copenhagen. **No improved main bound, endpoint
exclusion, or competitive nonlinear construction was established.**

    50/33 <= c(5,7) <= 8/5.

The linear and finite homomorphic optimum remains 8/5. The unrestricted
problem remains open. The manuscript and output match the stable branch
`stable/verified-frontier-2026-10-19` at 8871149 exactly.

## Purpose and exact global outcomes

Piece 11 excluded both fixed nonlinear cores even with coupled block
encodings. This piece investigated whether FULL cyclic conditions force
one of its sufficient obstructions, then conducted the requested deep
creative review. No fixed-core W search was repeated.

**The scalar two-row relaxation is feasible at every endpoint scale.**
For exact finite alphabet-endpoint attainment, the share alphabet is b^50,
secret b^33, full uniform support b^267, and secret slice b^234. Adjacent
two-erasure fibers have b^17 rows of one secret; nonadjacent fibers have
one row per secret. All six-coordinate projections determine the row.
The associated counting constraints give no contradiction.

A candidate table passes all 768 specified scalar agreement/ANOVA
nonnegativity rows for EVERY integer b>=2: after b=t+2, each polynomial
has only nonnegative coefficients. An independent checker verifies 512
inverse-transform identities, 256 difference identities, symbolic
normalization, and all signs. The extra uniform exceptional-four ansatz
is not forced by entropy. This is neither an actual distribution nor
complete multi-row PSD feasibility. Scope: `sprint12_global_support.md`.

**Natural residual auxiliaries have a general Shannon barrier.**
Every authorized basis Y_i admits an independent completion residual on
the almost-entropic closure by conditional source coding. But for ANY
original polymatroid h, direct sum and truncation supply

    h_extension(A,J)=min(h(A)+sum_(i in J)[H-h(Y_i)],H).

All required residual equalities hold and h is preserved. The endpoint
specialization min(h(A)+17|J|,267) passes all 860,175 elemental Shannon
rows exactly. These equalities alone cannot improve a Shannon bound.
The extension is not asserted almost entropic or realizable.

**Actual schemes distinguish the two proposed obstructions.**
Both F17/F101 constructions have secret-entropy statistics in all fourteen
conditioning contexts. Their two-dimensional conditional common parts
simultaneously refute the proposed strong UV ribbon in every context.
The qualitative global conditions alone therefore cannot force that
ribbon. A theorem using the numerical endpoint or another mechanism is
still possible. All 256 literal variable groups give minimum endpoint
statistic budget 16/33, above the needed interaction 7/33; useful new
functions or justified auxiliaries remain unexcluded.

For the already excluded alternative local core, a conditional Shearer
argument also proves H(A)>=49t-2H(S|A,T) for every deterministic block
statistic. Approximate decoding cannot compress that fixed source to a
33t secret-rate statistic. This is not a global cyclic obstruction.
Proofs and precise availability distinctions: `sprint12_global_entropy.md`.

## Deep review and a tested next proof target

In the established local context define

    Delta=I(U;V)-I(U;V|W),
    L=I(U;W|V)+I(V;W|U), J=I(U;V).

At the endpoint Delta=7, L=2, J=16 in units H(S)/33. The weaker conjecture
Delta<=3L would exclude it, since 7>6, without requiring Q's Delta<=0.
Both fixed cores satisfy stronger bounds; that does not prove universality.
All local privacy, completion, independence and Markov premises matter.

We tested the most direct derivation rather than assuming it works.
An exact eight-Shannon-term identity, combined with the EXISTING extension
lemma, gives Delta<=(k-1)L/2+J/k for every positive integer k. Its endpoint
value k-1+16/k is minimized at k=4, giving EXACTLY 7. Thus it saturates
the endpoint and gives no exclusion. This is the same source mechanism
as the old 50/33 theorem, not a new bound. Exact coefficient verification
and separate analytical review: `sprint12_leakage_stress_test.md`.

The recommended next proof step is to prove or refute the weaker tradeoff
using the FULL secrecy/completion structure. An auxiliary-information
region retaining secrecy against T, U and V is a possible tool; an ordinary
UV ribbon ignores essential restrictions. No applicable secure-sampling
reduction or new auxiliary availability theorem has been established.
The tested derivation shows exactly where a new ingredient is required.

## Construction counterpart and stop criteria

Design compatible nonlinear decoders first. One concrete sufficient
scaffold colors five-tuples over nine symbols by four secrets. A permitted
seven-share row must have all seven cyclic windows decode the same secret:
it is a monochromatic length-seven closed walk in a de Bruijn graph.
Rational weights must then equalize EVERY one of the fourteen maximal
private projections across secrets. A successful design would attain
log(9)/log(4)<8/5. No coloring or weights were found. This is a candidate
family, not a universal normal form or evidence of existence. Piece 5's
nonuniform balancing tools are already available; the compatible decoder
seed remains missing. Earlier ideal cellular-automaton schemes cannot
be assumed private on the required nonconsecutive coalitions.

Do not enlarge the scalar two-row model, residual-only Shannon model,
excluded uniform affine supports, or the two fixed cores. A larger
operator/PSD search needs an actual new cross-context relation first.
The independent review gives four routes, adversarial tests and explicit
stop criteria: `sprint12_creative_independent.md`.

Any affirmative endpoint exclusion must cover the closed almost-entropic
face or uniformly control approaching schemes before claiming an infimum
improvement. Even excluding 50/33 would not by itself prove the value 8/5.

## Verification and preservation

All checks pass using bounded local CPU and the Python standard library:

    python research_sprint12/support/check_collision_relaxation.py
    python research_sprint12/audit/check_collision_certificate.py
    python research_sprint12/entropy/check_global_actual_obstructions.py
    python research_sprint12/entropy/check_basis_residual_extension.py
    python research_sprint12/audit/check_leakage_identity.py

Independent checks and review are AI-assisted, not human peer review.
The source audit credits prior source coding, tension regions and extension
machinery; no historical-priority claim is made. No manuscript integration,
stable-branch modification, push or publication. Stop after this piece.
