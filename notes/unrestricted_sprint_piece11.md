# Focused piece 11: fourth-share compatibility

20 October 2026. **The unrestricted bounds remain 50/33 <= c(5,7) <= 8/5.**
The proposed local inequality Q remains unproved for arbitrary nonlinear
schemes. This piece proves that two explicit nonlinear endpoint cores cannot
be completed to the required five-label profile, including arbitrary coupling
across all their blocks and all tensor powers. Neither obstruction is asserted
for every possible source law. The stable manuscript is unchanged.

## The mathematical question

Conditioning E=(X1,X2,X4), use U=X0,V=X5,T=X3,W=X6. The residual access
structure has minimal authorized sets UT,VT,UVW. Every maximal private pair
UV,UW,VW,TW together with S must determine the full source at the candidate
endpoint. The exact endpoint profile, in integer units, is

    H(S)=33, H(U)=H(V)=H(T)=50, H(W)=42,
    H(UV)=H(UW)=H(VW)=H(TW)=84,
    H(UT)=H(VT)=100, every residual triple/full=117.

The candidate inequality is Q: H(W)+H(U)+H(V)+H(S)<=2H(UV), equivalently
I(U;V)-I(U;V|W)<=0 under the stated privacy and completion conditions. It
would bound W by 35 rather than the required 42. A universal or closed-face
proof would be valuable; the following two source-specific results do not
provide that universal step.

## 1. Actual fourth-share completions: 30 of 32 coordinates

For the old elementary cores, sample S,c uniformly in Z_m and k,i,j as
independent uniform bits, and set U=(S-c,i), V=(S-c-k*g(j),j), T=(c,k), where
g(j)=1+j for m=4 and g(j)=1 for m=2. Explicit valid fourth shares are

    m=4: W=S+(i xor k)+2*(j xor k) mod4,
    m=2: W=(i xor k xor S, j xor k).

All local privacy, recovery and private completion requirements hold. Each
elementary W has exactly two bits. The product of sixteen m=4 blocks and one
m=2 block matches 30 of the endpoint's 32 entropy coordinates: W is 34 rather
than 42, and SW is 67 rather than 75. Every other coordinate matches.

Moreover every admissible completion of either fixed elementary core has
exactly two W bits. For m=4, the UV graph is connected with degree equal to
the secret alphabet size. Each W palette must contain all neighbors of its
vertices, forcing the entire graph. For m=2, balanced palettes exclude sizes
one, two and three per secret; the remaining color classes all have eight
rows. An independent exact enumeration confirms all 112 possible binary
color classes. These separate maxima cannot simply be added for coupled W.

The auxiliary target J<=D is FALSE under the local qualitative premises:
the four-secret completion has D=0,J=1,r=0. It is not a counterexample under
all seven cyclic participants. The principal r<=D target survives these tests.

## 2. A joint W cannot repair the old core

An elementary universal inequality bounds positive triple interaction
information by a sufficient-statistic budget:

    I(U;V)-I(U;V|W)
      <= H(A)-H(S)+H(S|A,T)+I(S;T,W)+I(U;V|A)+H(A|U).

An exact identity expresses the difference as eight nonnegative Shannon
terms. Two independent coefficient representations verify the identity,
including common conditioning. It is valid on the almost-entropic closure.

For the old full product, A is the tuple of U's first coordinates. It is a
U-statistic with H(A)=H(S)=33, it decodes S with T, and U and V are independent
given A. TW privacy makes the entire budget zero, proving Q for every
admissible W. Therefore H(W)<=35, with no assumption that W factors by block.
All tensor powers satisfy H(W)<=35t, excluding the target 42t. The explicit
34-bit completion gives a lower example; the exact maximum between 34 and 35
is not determined or needed here.

This is a general sufficient-condition lemma, not a proof that every possible
cyclic scheme has the required statistic A. Generic Markov independence does
not supply it.

## 3. An alternative core escapes that premise but is also obstructed

A distinct elementary nonlinear core is

    U=(S-c-i*k mod4,i),
    V=(S-c-(2+j)*k mod4,j), T=(c,k).

It has exactly the same S,U,V,T entropy profile and all required core
independence, privacy and decoding properties. Every U decoder row, and every
V decoder row, is different. Its minimum deterministic statistic decoding S
with T needs three bits, rather than the two-bit secret. In the 16+1 product
the corresponding minimum is 49 bits, rather than 33. An explicit two-bit W
also completes each elementary core, so the short-statistic extraction fails
even under all local qualitative premises. This does not refute Q.

A different proof excludes a jointly coupled endpoint W for this source.
An exact rational PSD certificate for its eight-by-eight UV adjacency, plus
an elementary Lp convexity bound, proves an L^(3/2)-to-L^2 contraction.
Mixed-norm Minkowski tensorization preserves the constant for arbitrary
functions of every block. The resulting fixed-source information inequality is

    I(W;UV) >= (1/2)I(W;U)+(2/3)I(W;V), for EVERY auxiliary W.

The norm-to-information implication is a standard hypercontractivity-ribbon
method. A self-contained Gibbs/relative-entropy proof is included. The exact
source certificate and its application are verified here; no new general
hypercontractivity theorem is claimed.

At the desired profile the left side is 9 and the right side is 28/3, an exact
violation of 1/3 bit. With the private-completion entropy relations, the
inequality yields H(W)<=40, and H(W)<=40t for all independent tensor powers,
allowing arbitrary W coupling. A separate palette proof gives the same bound
and at most 2^(40t) positive W values.

The second matrix checker reconstructs adjacency from all 128 source outcomes
and verifies all 255 principal minors in BOTH orientations, independently of
the first implementation's rational LDL decomposition. The derivative,
Minkowski, Gibbs and palette arguments receive separate analytical review.
These are independent AI-assisted checks, not human peer review.

## 4. What the limitations now say

Q is valid for linear sources under the stated local hypotheses, by the
common-subspace/lift argument. No unrestricted proof or actual counterexample
was found. The two source-specific obstructions are uniform in block length,
so they are stronger than finite nonattainment of these particular sources.
They do not exclude other distributions with the same entropy profile or
schemes approaching 50/33 with changing source laws.

A bounded exact scan now covers all 17^5=1,419,857 overlapping four-group and
common-conditioner substitutions on the LOCAL five-label endpoint. Every
four-label restriction lies inside the Ingleton inner cone, so all universal
four-variable homogeneous inequalities already hold. The specified known
five-variable MEM families also survive by their published structural lemma.
This is a local method barrier, not five-variable almost-entropic realization.

A small exact S3/S4 coset counterexample check has zero complete instances
under all the premises; it is vacuous for Q and supplies no evidence of its
universal validity. It is recorded to avoid repeating this test or escalating
to larger groups without a specific mechanism.

## Research decision

Do not continue trying to add W to either of these fixed nonlinear sources:
both fail the required entropy balance even with arbitrary coupled encodings.
Do not infer a universal lower bound from their failure.

The promising general question is whether the FULL cyclic requirements force
either a low-budget sufficient statistic or an adequate auxiliary-information
ribbon in at least one conditioning context, or whether an actual nonlinear
scheme can avoid both. These are alternative sufficient obstructions, not a
proved exhaustive dichotomy. Unlike another larger construction search, this
retains a precise criterion tied to the full seven-participant problem.

For a finite uniform endpoint graph, an L^p-to-L^2 contraction with p<8/5
would already exclude the W profile: it would require
9 >= 8*(1/2+1/p), which is false. Here p is an OPERATOR NORM EXPONENT, not
a proved secret-sharing optimum. No such uniform contraction has been derived
for every possible endpoint graph. Weakly mixing graphs would need a different
structural argument. Any final infimum improvement must control arbitrary
normalized approaching schemes, not just fixed finite templates.

## Reproduction

All new checks use the Python standard library and bounded local CPU:

    python research_sprint11/completion/check_W_completion.py
    python research_sprint11/root/check_sufficient_statistic_identity.py
    python research_sprint11/completion/check_statistic_identity_review.py
    python research_sprint11/inequality/check_decoder_rich_core.py
    python research_sprint11/inequality/check_core_hypercontractivity.py
    python research_sprint11/completion/check_hypercontractive_review.py
    python research_sprint11/inequality/check_local_four_group_barrier.py
    python research_sprint11/inequality/check_small_coset_controls.py

Supporting proofs and reviews:
sprint11_W_completion.md, sprint11_sufficient_statistic.md,
sprint11_statistic_review.md, sprint11_inequality.md,
sprint11_core_hypercontractivity.md, sprint11_hypercontractive_review.md.

No manuscript integration, stable-branch change, push or publication.
