# A six-participant obstruction gives an infinite family of uniform gaps

20 October 2026. This extends the scope of the existing lower bound; it does
not raise the numerical lower bound for c(5,7). The proof uses the same
conditional almost-entropic extension lemma as notes/universal_gap.md.

## The family theorem

**Theorem.** For integers j>=2 and k>=2j+1, every finite perfect cyclic
(k,k+j) scheme satisfies

    max_i H(X_i)/H(S) >= 50/33.

Consequently c(k,k+j)>=50/33. In particular,

    c(k,k+2)>=50/33>3/2,  for every k>=5;
    c(k,k+3)>=50/33>3/2,  for every k>=7.

The first family, combined with the prior exact line value
ell(k,k+2)=3/2, proves ell(k,k+2)<c(k,k+2) uniformly for k>=5. This answers
the qualitative line-versus-circle question in Herranz--Saez (2025), Section
5.1 and Section 6, throughout that family. It does not determine its exact
cyclic ratios. For j>=4, their Theorem 10 already gives a stronger numerical
lower bound, so the general statement is not presented as an improvement there.

## The fixed six-participant lemma

Let R={0,1,2,3,4,5}. Define an access structure Lambda by its five minimal
authorized sets

    R minus {i,i+1},  0<=i<5.

Thus a coalition is authorized exactly when its omitted participants are
empty, a singleton, or one adjacent pair of the path 0-1-2-3-4-5.
In graph terminology Lambda is the dual of complement(P6), but the proof
below uses Lambda directly and assumes no unrestricted complexity duality.

**Lemma.** Every finite perfect Lambda law satisfies the weighted entropy bound

    25[H(X0)+H(X5)] + 8[H(X2)+H(X3)] >= 100 H(S).       (F1)

In particular its maximum entropy ratio is at least 100/66=50/33.

Normalize H(S)=1. Average the entropy profile with its path reflection
i -> 5-i, leaving the secret fixed. The almost-entropic cone is convex,
and all perfectness equations are preserved. It is sufficient to prove

    (25/33)h0+(8/33)h2 >= 50/33                         (F2)

on this reflection-invariant profile; h0 and h2 are respectively the
averages of the two endpoint entropies and of the two middle entropies.

Apply the conditional extension lemma from Section 8 of the manuscript to

    E=X_{3,4}, x=X_{2,3,4}, y=X_{0,3,4}, a=X_{1,3,4}.

It preserves the secret and all six shares, and supplies an almost-entropic
auxiliary W with H(E|W)=H(W|x,y)=0 and

    L=(5/2)D+(1/4)J-r-e >= 0,
    D=I(a;x|y)+I(a;y|x), J=I(x;y|E),
    r=I(a;x,y|W), e=H(W|x)+H(W|y).

The exact certificate family_bounds/six_minor_certificate.json combines
L with 30 elemental Shannon inequalities. Their positive weighted sum is
exactly the left side of (F2) minus 50/33. There are no linear-rank premises,
no finite common-part assumption, and no stationarity condition. The source
construction and conditional refinement are the same as in the existing
seven-person proof, with different tuples and a new certificate.

The standalone checker independently expands all terms into entropy
coordinates, imposes only perfectness, reflection, and the two stated
functional dependencies, and verifies the rational identity. It also tests
an exact relaxation witness against all 1,800 elemental eight-label Shannon
rows. The witness is not claimed entropic. Three corrupted certificate
controls are rejected. The 31 weights are printed in manuscript Appendix C.

## Conditioning transfers the lemma without an entropy-max shortcut

Put n=k+j, and select, in order, the six participants

    r=(0,1,j,j+1,2j,2j+1).

Let B be all other participants. The five internal gaps between selected
positions are 1,j-1,1,j-1,1. Every two consecutive internal gaps sum to j.
The outer cyclic gap is n-(2j+1)=k-j-1>=j.

A coalition in the original structure is authorized exactly when all of
its missing positions fit in a cyclic interval of j positions. Such an
interval has span j-1. Among selected positions it therefore contains at
most two, and if it contains two they must be consecutive in the displayed
path. Conversely every displayed consecutive pair fits in such an interval.
Thus B union A is authorized exactly when A has the Lambda access rule.
In particular B itself is private.

For each positive-probability value b of X_B, condition on X_B=b. The secret
retains its original distribution because B is private; privacy and recovery
for the six remaining shares are exactly those of Lambda. Apply (F1) to this
conditional law, then average over b:

    25[H(X_r0|X_B)+H(X_r5|X_B)]
      +8[H(X_r2|X_B)+H(X_r3|X_B)] >= 100 H(S).

Conditional entropy is at most unconditional entropy. The sum of coefficients
is 66, proving the theorem. This averaging is necessary for the entropy
claim: the maximum of conditional share entropies need not commute with
averaging. For the alphabet objective, take a uniform secret and use
H(X_i)<=log|alphabet(X_i)|, then take the infimum. The constant is uniform
over alphabets and excludes approaching 3/2, not just finite attainment.

Rotating the six selected positions and summing also proves the stronger
average-share bound sum_i H(X_i)/n >= (50/33)H(S).

## Checks, controls, and unsuccessful work

    python family_bounds/check_six_minor.py
    python family_bounds/check_embedding.py

The second checker uses literal cyclic consecutive runs for all 64 contracted
coalitions on 152 parameter pairs: j=2,...,20 and k=2j+1,...,2j+8. At each
excluded boundary k=2j it detects the extra endpoint-pair authorization.
These finite checks support the gap proof; they do not replace its all-size
argument. An actual F17 positive control reveals participant 6 of the saved
seven-person scheme, checks all 64 conditional access equations by exact
ranks, and obtains weighted sides 528>=500 in field-symbol units.

The initial construction generalization did not improve the nine-person
upper bound. A bounded LP over cyclic independent-set atom orbits with an
MDS quotient reproduced 13/8 for n=9. A direct Shannon LP gave 3/2 for
n=5,...,11. Neither failure rules out better constructions or stronger
entropy arguments. Testing the conditional extension first suggested the
family pattern for n=8,...,12; the fixed six-person proof then removed the
size restriction. No theorem is inferred solely from the floating searches.

## Provenance and limits

The primary-source comparison on 20 October 2026 checked Herranz--Saez,
Theorem 6, Theorem 10, Section 5.1, and Section 6, plus bounded searches for
the cyclic family and the six-person dual structure. No matching family
statement was located; exhaustive historical priority is not asserted.
The general extension machinery remains credited to Csirmaz (2026), with
the conditional quantitative refinement developed in this research package.

This is a separately implemented exact verification and a new derivation in
this chat, not independent human review. The numerical interval for c(5,7)
remains [50/33,8/5]. The contribution is an infinite-family theorem and a
reusable weighted six-participant obstruction, rather than another attempt
to exclude a finite endpoint support.
