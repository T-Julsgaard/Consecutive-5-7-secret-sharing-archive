# Stronger bounds and an exact comparison threshold for c(k,k+3)

20 October 2026. These are arbitrary-scheme lower bounds proved solely by
Shannon inequalities, perfectness, symmetry averaging, and conditioning.
They do not depend on the almost-entropic extension lemma used for 50/33.
They concern a different family from c(5,7), whose interval is unchanged.

## Results

**Theorem.** Every finite perfect cyclic scheme satisfies

    c(k,k+3) >= 7/4,       k>=5;
    c(k,k+3) >= 37/20,     k>=7.

There is also the individual improvement c(9,12)>=89/48, slightly stronger
than 37/20. All statements hold for average share entropy as well as maximum
share entropy, after normalization by H(S), and therefore for the maximum
alphabet-log objective with a uniform secret.

The 2025 paper's Theorem 10 gives 3/2 on this family. Our earlier family
theorem gave only 50/33 for k>=7 and did not cover k=5,6. Thus this is a
substantial improvement in the three-extra-participant family, rather than
another derivation of the same constant.

| Parameters | Bound reported in 2025 | Earlier package bound | New bound |
|---|---:|---:|---:|
| k=5,6; n=k+3 | 3/2 | 3/2 | 7/4 |
| k>=7; n=k+3 | 3/2 | 50/33 | 37/20 |
| k=9,n=12 | 3/2 | 50/33 | 89/48 |

The standard star-cover upper bound c(5,8)<=2 has also been regenerated and
verified exactly, giving the explicit interval 7/4<=c(5,8)<=2. This upper
construction is prior methodology and is not presented as a new result.

## A complete change of direction in the line-versus-circle comparison

Herranz--Saez (2025), Theorem 6, gives ell(k,k+3)=5/3 for k>=3.
Their Section 4.2 and Proposition 3 give c(3,6)=c(4,7)=3/2. Consequently

    c(k,k+3) < ell(k,k+3),   k=3,4;
    c(k,k+3) > ell(k,k+3),   every k>=5.

The direction of this comparison is now determined for every k>=3 in the
three-extra-participant family. This does not determine its exact cyclic
ratios at k>=5. The analogous two-extra-participant strict family from the
previous theorem remains valid.

## The fixed ten-participant inequality

On R={0,...,9}, let Pi have the eight minimal authorized sets

    R minus {i,i+1,i+2},  0<=i<=7.

The exact Shannon certificate proves, for every perfect Pi law,

     7[H(X0)+H(X9)] + [H(X1)+H(X8)]
    +6[H(X2)+H(X7)] +2[H(X3)+H(X6)]
    +4[H(X4)+H(X5)] >= 74 H(S).                     (T1)

All coefficients are positive and sum to 40. Thus Pi's maximum entropy
ratio is at least 74/40=37/20. This is a weighted inequality, not just a
pointwise maximum bound, which makes conditioning safe.

Normalize H(S)=1 and average the entropy profile with its path reflection
i -> 9-i. Only original entropy coordinates are identified. For each
coalition A, substitute H(S,X_A)=H(X_A) for authorized A, and
H(S,X_A)=H(X_A)+1 for private A. An exact positive sum of 198 elemental
Shannon inequalities is

    (7/20)h0+(1/20)h1+(3/10)h2+(1/10)h3+(1/5)h4-37/20,

where h_i=[H(X_i)+H(X_{9-i})]/2. The full rational weights, labels and
an exact relaxation witness are in
family_bounds/shannon_certificates/shannon_path_10_j3.json.
Multiplying by 40 proves (T1).

## Transfer to every larger circle

Take n=k+3>=12 and retain participants 0,...,9. Reveal the shares of all
other participants B={10,...,n-1}. A coalition reconstructs precisely when
all its missing positions fit in three consecutive cyclic positions.
The outer gap from retained position 9 to retained position 0 is n-9>=3.
An interval spanning at most two steps cannot contain both path ends.
Therefore a missing set of retained positions fits into three cyclic
positions exactly when it fits into an internal triple {i,i+1,i+2} of the
ten-position path. This proves that B union A is authorized exactly when
A is authorized in Pi. In particular B is private.

Condition on each positive-probability value of X_B. The secret's
distribution is preserved and the remaining law perfectly realizes Pi.
Apply (T1), average over X_B, and then remove conditioning using
H(X_i|X_B)<=H(X_i). The coefficient sum 40 proves the lower bound 37/20
for every n>=12, hence k>=9. Rotate the retained path and sum to obtain
the same lower bound on average share entropy. No maximum is interchanged
with a conditional expectation.

The two remaining cases k=7,8 correspond to n=10,11. Their separate exact
cyclic certificates give 37/20 directly. For k=5,6 (n=8,9), exact cyclic
certificates give 7/4. This establishes the entire theorem. The n=12
cyclic certificate adds the individual bound 89/48.

## Exact certificates and separate verification

| Instance | Bound | Shannon terms | Full elemental rows checked |
|---|---:|---:|---:|
| cyclic n=8,j=3 | 7/4 | 24 | 4,617 |
| cyclic n=9,j=3 | 7/4 | 28 | 11,530 |
| cyclic n=10,j=3 | 37/20 | 54 | 28,171 |
| cyclic n=11,j=3 | 37/20 | 81 | 67,596 |
| cyclic n=12,j=3 | 89/48 | 130 | 159,757 |
| ten-position path, j=3 | 37/20 | 198 | 28,171 |

    python family_bounds/check_shannon_family.py
    python family_bounds/check_three_gap_transfer.py

The first checker uses only the standard library and imports no discovery
code. Discovery uses complements of omitted intervals; the checker instead
derives every authorization entry from literal consecutive recovery runs,
including an independently specified larger-circle contraction for the
path instance. It checks every positive rational certificate coefficient,
the complete linear identity, nonnegative share weights summing to one,
and every elemental Shannon inequality of each primal witness. In total
299,842 witness rows pass, and six corrupted-certificate controls fail.

The witness on the ten-position path certifies its Shannon-relaxation
optimum exactly. It does not certify a realizable perfect scheme or rule
out stronger nonlinear lower bounds. In particular it is a barrier only
for this fixed minor with Shannon inequalities, not for all cyclic proofs.

The second checker verifies all 1,024 contracted coalitions for each n from
12 through 30 (19,456 checks), and rejects the excluded n=10,11 boundary
controls. These support the all-size gap proof above rather than replacing
it. Actual standard linear controls reproduce c(4,7)=3/2 and c(5,8)<=2 over
F17; their graph schemes and explicit code duals pass every coalition check.

Discovery/regeneration requires NumPy and SciPy:

    python family_bounds/generate_shannon_family.py --n 10 --j 3 --path --output tmp/path10.json

All publication certificates themselves are exact and need no solver.

## Attempt history and stopping point

A bounded coefficient scan on the existing six-participant extension, and
an exploratory LP combining 90 reflection-distinct four-hole source contexts,
did not improve 50/33. The useful change was to test the neighboring j=3
family with its actual access rule, where plain Shannon inequalities are
already stronger. The ten-position path then supplied the all-size proof.
Larger path searches at 11 and 12 positions returned the same numerical
constant. They are not used as exact certificates; the run was stopped
without a completed 13-position result.
No unbounded enumeration or external compute was used.

A raw-error expansion of the older six-person certificate was also explored,
but no approximate-scheme theorem is part of this revision. The main outcome
is the stronger exact j=3 family and its comparison threshold.

## Literature and scope

The 2025 primary source was rechecked at Theorem 6, Theorem 10, Section 4.2,
Proposition 3, and Section 5.1. Bounded searches for 37/20, 89/48, seven-fourths
consecutive sharing, and the corresponding graph/path formulations found no
matching family statement. We claim an improvement over the reported 2025
bounds, with historical priority still qualified by this bounded audit.
No unrestricted complexity duality is used. These checks and derivations
are AI-assisted and do not constitute independent human peer review.
