# Sprint 7: a closed entropy bridge for approximate common information

This piece derives a dimension-independent inequality that was missing from
the finite component argument of Sprint 6. It does **not** improve the
unrestricted interval `50/33 <= c(5,7) <= 8/5`, prove endpoint nonattainment,
or supply a nonlinear construction. The theorem is a consequence of the
existing source-extension certificate, rather than a new source-extension
principle. No historical-priority claim is made.

## 1. Quantitative theorem

Let `(S,X0,...,X6)` be any finite perfect scheme for cyclic `(5,7)`. Neither
a uniform secret nor a symmetry assumption is needed. Write

    a = 50/33, b = 89/11,
    delta = (1/7) sum_i H(Xi) - a H(S) >= 0.

Let `Z` be any jointly distributed finite auxiliary variable, and put

    eta = max_U H(Z | X_U),

where the maximum runs over the fourteen maximal private five-sets, the
complements of nonadjacent participant pairs. Then

    I(X_P;Z) + (18/7) sum_i I(Xi;Z) + 21 I(S;Z)
                  <= 57 delta + (620/11) eta.                (B)

The same inequality holds for an almost-entropic extension satisfying the
exact original perfectness equations. All its terms are entropy coordinates
or a finite maximum of such coordinates. There is no conversion from small
conditional entropy to a high-probability decoder.

In particular, if `Z` is a function of all shares,

    H(Z) <= 57 delta + (620/11) eta.                         (B')

For an exactly common function of every maximal private coalition, `eta=0`.
Thus `H(Z)<=57 delta`, which controls the **joint component entropy**, not
only the individual losses `I(Xi;Z)`. At the endpoint the component label
has zero entropy. This strengthens the limited quantitative statement in
`sprint6_endpoint_review.md` by using a previously unextracted affine
joint-entropy estimate. It does not imply uniformity of a nearly optimal
probability law or existence of a nonconstant approximately common function.

## 2. Closed joint-entropy estimates from the face certificate

The exact face identity (F) in `sprint1_global_theory.md` gives

    G0 <= 4 delta,

where `G0` is the sum of the positive weighted Shannon terms of the saved
50/33 certificate, with the initial auxiliary replaced by `E={1,2,4}`.
It applies after dihedrally averaging the entropy profile. This makes
singleton entropy the average above and leaves full joint entropy unchanged.

The rank-17 original face is used quantitatively, rather than merely as
an endpoint uniqueness statement. Exact rational elimination expresses

    H(X_P)-b H(S) = 6 delta + sum_j c_j L_j,

where `L_j` are nonnegative Shannon terms from `G0`. For their positive
certificate weights `w_j`, the displayed representation has

    min(0,c_j/w_j) = -6,
    max(0,c_j/w_j) = 33/4.

Consequently

    b H(S)-18 delta <= H(X_P) <= b H(S)+39 delta.            (J)

`research_sprint7/bridge/face_stability.py` independently regenerates the
access rule and dihedral entropy substitutions, reconstructs the source
rows from the saved 24-term certificate, checks the complete exact row
identity, and records estimates for all seventeen share-set orbits.
The general extension theorem behind (F) remains the already audited
mathematical premise; this script is an arithmetic audit.

An immediate proof for exact common functions is already possible. Such
a `Z` is independent of `S`, and conditioning on it preserves perfectness.
For each conditional scheme its average excess `delta_z` is nonnegative,
and

    E delta_z = delta - (1/7) sum_i I(Xi;Z) <= delta.

Apply the lower estimate (J) in each conditional scheme and its upper
estimate to the original scheme. Since `Z` is a function of `X_P`, this
gives `H(Z)<=57 delta`. Reversible private fibers are not needed for this
part: a support-component label is always a function of every private
projection, and any such function preserves perfectness under conditioning.

## 3. Lifting the certificate before assuming privacy

To handle approximate common functions, conditioning on `Z` must be allowed
to introduce private leakage. One must **not** assume that the conditioned
profile remains perfect.

For a profile with exact reconstruction but arbitrary private leakage,
define `rho_A=I(S;X_A)`. Each occurrence of a private secret-containing
entropy is substituted as

    H(S,X_A)=H(X_A)+H(S)-rho_A.

All `rho_A` in the following table are averages over the fourteen dihedral
participant permutations. The representative masks retain the repository's
bit convention, bit `i` representing participant `i`.

The original source construction does not require privacy. Repeating its
four-stage telescoping derivation therefore yields

    33 (delta-R) = a sum of nonnegative source/Shannon losses,
    G0 <= 4 (delta-R),                                  (F_rho)

with the coefficients `R_A` below. The full-entropy representation now
has an additional remainder `T=sum_A T_A rho_A`. The exact lower bound is

    H(X_P) >= b H(S)-18 delta + sum_A ell_A rho_A,          (J_rho)

where `ell_A=T_A+24 R_A`.

| A | R_A | T_A | ell_A |
|---|---:|---:|---:|
| 1 | 37/33 | -6 | 230/11 |
| 9 | -4/33 | 0 | -32/11 |
| 11 | 14/33 | -1 | 101/11 |
| 15 | -13/33 | 1 | -93/11 |
| 19 | 5/22 | 0 | 60/11 |
| 21 | 5/22 | -1 | 49/11 |
| 23 | -53/66 | 3 | -179/11 |
| 27 | -5/66 | 0 | -20/11 |
| 47 | -4/11 | 0 | -96/11 |
| 55 | -25/33 | 0 | -200/11 |

The sum of the magnitudes of the negative `ell_A` is exactly `620/11`.
The checker `approximate_common_information.py` reproduces every weighted
Shannon expression at each of four separate auxiliary labels. Before any
privacy substitutions it verifies that every certificate remainder is the
same original-coordinate expression `R`. It independently expands `T`,
`ell`, and the corresponding upper-bound correction. It invokes neither
a solver nor floating-point tolerances.

The auxiliary chain used in (F_rho) is still legitimate: its construction
requires only the specified deterministic overlaps, the copy/reduction
principle, and Shannon inequalities, not private-coalition independence.
In particular `D-D_i>=0`, `iD-e_i>=0`, and `J4>=0` remain true. Omitting
rows that were identically zero under perfectness from the chosen
full-entropy representation is harmless: their representation coefficient
is zero, and they remain nonnegative terms of the full `G0` budget.

## 4. Proof of the approximate common-information inequality

Return to an originally perfect scheme and condition its entropy profile
on an arbitrary `Z`. Reconstruction remains exact. Put

    j=I(S;Z), i=(1/7) sum_v I(Xv;Z),
    delta_Z=delta-i+a j.

For any private `A`, enclose it in a maximal private `U`. Conditional
data processing and the original independence `S independent X_U` give

    I(S;X_A|Z) <= I(S;X_U|Z)
               = I(S;Z|X_U)-I(S;Z)
              <= H(Z|X_U)-j <= eta-j.                    (P)

In particular `eta>=j`. These same inequalities hold after averaging over
participant permutations while keeping `Z` fixed. The privacy correction
in (J_rho), applied to the conditioned profile, is bounded below by
`-(620/11)(eta-j)`. Hence

    H(X_P|Z) >= b(H(S)-j)-18(delta-i+a j)
                                 -(620/11)(eta-j)
                = b H(S)-18 delta+18 i+21 j-(620/11)eta.

Subtract this inequality from the original upper estimate (J). The result
is exactly (B).

For an almost-entropic input, entropy contraction by `Z` is legitimate:
for a finite distribution its conditional entropy profile is a nonnegative
combination of entropic conditional profiles, and the almost-entropic cone
is convex and closed. Contraction is a continuous linear map, so it also
preserves almost-entropic limits. Exact reconstruction is inherited because
`0<=H(S|X_A,Z)<=H(S|X_A)=0`. Apply (J_rho), whose source extension is valid
directly on the almost-entropic cone. No fixed-alphabet limiting law,
support-component convergence, or finite conditional decoder is needed.

## 5. A bounded decisive test, with no new separating cut

We tested three necessary inequalities on the **final** Sprint 5 adaptive
four-plus-two-copy exact profile:

1. the conditioned source budget `delta_Z-R_Z>=0`;
2. the conditioned full-entropy bound (J_rho), retaining all signed
   coefficients rather than replacing them by the worst-case `eta`;
3. inequality (B).

All **3,840 literal auxiliary aggregates** pass exactly, covering all
original masks and all within-family copy counts. This is every literal
aggregate modulo the declared exchangeability of the input, not a claim
about every possible newly constructed auxiliary. Participant averaging
is performed with `Z` fixed; its orientation is never averaged away.
The exact common denominator is `58989212521094492736`. The local run
took less than one second. No new optimization or larger search was used.

Thus this is a closed stability theorem with an exact proof and a useful
scope correction, but the currently strongest endpoint relaxation survives
it in this literal-auxiliary scope. There is no evidence here that the
relaxation is realizable by actual random variables.

As a further check on expectations, set `Z=X_P` in the forced endpoint
profile. Then `eta=H(S)`, and the left side of (B) is

    (89/11+18*50/33+21) H(S) = (620/11) H(S).

It saturates the displayed inequality. Taking the full tuple as the
auxiliary therefore cannot turn this particular bridge into an endpoint
contradiction.

## 6. A perfect-scheme control against uniform-law approximation

There is a stronger obstruction than the earlier example of a small
normalized conditional entropy with poor prediction probability. Exact
privacy, exact recovery, and the actual alphabet objective do not make
uniform full-support laws a necessary approximate property.

Given any perfect scheme with a uniformly chosen secret, independently
append to one share a random variable `W_k` with

    P(W_k=0)=1/2,
    P(W_k=j)=1/(2*2^k), 1<=j<=2^k.

Privacy and recovery remain exact. The secret law is unchanged. Its
entropy overhead is `1+k/2` bits and the added alphabet has `2^k+1`
symbols. Tensor the original scheme first if needed, and choose
`k=o(log_2|S|)` while `k` tends to infinity. Then both the normalized
entropy overhead and the alphabet-log ratio overhead tend to zero.

The actual full support is the product of the old full support and
`supp(W_k)`. Uniform sampling on that support has a uniform `W_k`
marginal. By marginalization, the total variation distance of the true
full law from this uniform law is at least

    ||P_W - Uniform(supp W)||_TV = 1/2-1/(2^k+1),

which tends to `1/2`, not zero. This argument holds even if the old full
law itself was nonuniform.

Consequently, **if** schemes approach `50/33`, a padded approaching
sequence can have all the same limiting normalized entropy coordinates
and remain far from uniform on its own actual full support. This is a
conditional transformation, not evidence that an approaching sequence
exists. An unconditional instance is obtained from `k^2` independent
blocks of the verified F17 scheme: its ratio approaches `8/5` while the
same total-variation obstruction persists. Here the alphabet-ratio
overhead is at most `(k+1)/(20 k^2)` because `log_2(17)>4`.

The exact checker `check_noise_padding.py` verifies the rational noise
distance and entropy formulas for ten values of `k`, and verifies privacy
and recovery after padding a tiny two-out-of-two control scheme. The
proof of the transformation for an arbitrary access structure is the
independence argument above. This example does not exclude removing
extraneous randomness or finding an equivalent uniform representative.
It specifically refutes approximation of the **given probability law**
by uniform sampling on its full support as a necessary consequence of
normalized entropy-face stability. Inequality (B) makes no such claim.

## 7. What is still missing

The theorem rules out a positive-entropy approximately common label near
the endpoint **if** its conditional entropies across all maximal private
coalitions are negligible. It does not construct such a label. Exact
support-component labels can be constant, and small reversible-fiber
errors do not by themselves supply a nontrivial, approximately common
function. This is the remaining extraction problem.

A potentially decisive next argument would construct an auxiliary that
is a function of all shares, `H(Z|X_P)=0`, with

    H(Z)>=gamma H(S),    eta<=kappa delta

for fixed positive `gamma` and finite `kappa`, uniformly near the endpoint.
Then (B') would force the genuine infimum gap

    delta/H(S) >= gamma/(57+(620/11)kappa).

No such auxiliary is currently proved to exist, and the known literal
copy aggregates do not supply one. Conversely, a nonlinear construction
is not required to contain such a label. The bound remains agnostic about
which of a stronger universal bound or a better construction is true.

Reproduce the exact checks with the Python standard library:

```
python research_sprint7/bridge/face_stability.py
python research_sprint7/bridge/approximate_common_information.py
python research_sprint7/bridge/screen_conditioned_bridge.py research_sprint5/adaptive_s3_4_2_cuts_exact.json
python research_sprint7/bridge/check_noise_padding.py
```
