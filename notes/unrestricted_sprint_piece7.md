# Focused piece 7: a closed stability argument and shared-secret completions

20 October 2026, Europe/Copenhagen. **The unrestricted optimum is still
open. No stronger bound or nonlinear construction is established.**

    50/33 <= c(5,7) <= 8/5.

The strongest result of this piece is a quantitative entropy theorem
that remains valid for approaching schemes, rather than an assertion
about finite endpoint support alone. It supplies a missing implication in
the previous research, but not the missing hypothesis needed to close the
gap. We also investigated a new shared-secret completion construction and
an operator formulation of the global compatibility problem.

## 1. What was reviewed and why this direction was chosen

The existing manuscript, exact construction, universal certificate,
equality face, and the six focused-piece checkpoints were reviewed.
The following barriers remain in force: linear/homomorphic improvement is
impossible; fixed-encoder compression and reweighting are exhausted;
the four-secret affine target is excluded; longer single-base Shannon
chains do not help; several coupled/adaptive relaxations admit exact
endpoint points; the previous cross-context copy recurrence is false;
and local decoding marginals alone need not glue to a global scheme.

The last piece's finite support-component proof had no quantitative
control of the full component entropy. We chose to work directly with
conditional entropy, instead of trying to convert small normalized
entropy into approximate deterministic functions. The new calculation
shows that a useful robustness statement was available from the existing
certificate and had not yet been extracted.

The stable manuscript branch remains
`stable/verified-frontier-2026-10-19` at
`8871149b9c1563df2f959e99fedbc9f74aa9213c`. No manuscript or PDF is edited.

## 2. The proved stability theorem

Let X denote all seven shares, and let S be the secret. Set

    delta = (sum_i H(X_i))/7 - (50/33) H(S) >= 0.

For an arbitrary jointly distributed auxiliary Z, define

    eta = max_U H(Z | X_U),

where U ranges over the fourteen maximal private five-coalitions. Then

    I(X;Z) + (18/7) sum_i I(X_i;Z) + 21 I(S;Z)
        <= 57 delta + (620/11) eta.                         (B)

This applies to finite perfect schemes, with no uniform-secret or
distributional-symmetry assumption. It also applies to almost-entropic
extensions satisfying the exact original access equations. If Z is a
function of X, a consequence is

    H(Z) <= 57 delta + (620/11) eta.                        (C)

In particular, any variable exactly available to every maximal private
coalition has entropy at most 57 delta. This corrects the earlier
limited statement that component conditioning controlled only singleton
information losses: the full common-component entropy can also be bounded.

The proof has two independently checked exact algebra steps:

1. The old source-certificate budget and rank-17 face give

       (89/11)H(S) - 18 delta <= H(X)
                                <= (89/11)H(S) + 39 delta.

2. Before imposing privacy, every secret-containing private entropy is
   written as H(X_A)+H(S)-I(S;X_A). The same source argument remains valid.
   The negative coefficients in its full-entropy lower-bound correction
   have total magnitude 620/11. After conditioning on Z, every private
   leakage is bounded by eta-I(S;Z). Subtracting the conditioned lower
   estimate from the original upper estimate yields (B).

Dihedral entropy averaging keeps Z fixed. Almost-entropic contraction by
Z is legitimate by convexity, closure and continuity; it does not require
approximating distributions with exact finite recovery. The proof uses
the previously audited source-extension theorem. It is an extraction and
conditioning of the existing certificate, not a new extension principle
or a historical-priority claim.

Full proof and signed coefficient table: `sprint7_entropy_bridge.md`.
Independent adversarial review: `sprint7_bridge_review.md`.

## 3. Exactly what is still missing from the stability route

To improve the infimum, it would suffice to extract from every scheme
near the endpoint a variable satisfying, uniformly in alphabet size,

    H(Z|X)=0,  H(Z)>=gamma H(S),  eta<=kappa delta,

for fixed gamma>0 and finite kappa. Then (C) would imply

    delta/H(S) >= gamma / (57+(620/11)kappa).

**No such extraction theorem has been proved.** A common-component label
may be constant. The new inequality does not force a nontrivial common
variable to exist. The full tuple Z=X does not help: the forced endpoint
profile exactly saturates (B) for that choice.

As a decisive bounded check, all three new conditional inequalities were
evaluated on all 3,840 literal auxiliary aggregates of the final adaptive
four-plus-two-copy endpoint profile, modulo its legitimate within-family
permutations. They all pass exactly. This rules out obtaining a new cut
merely by applying these inequalities to those existing literal aggregates.
It does not prove an almost-entropic realization or cover new auxiliaries.

An independent-noise padding argument also rejects a stronger but false
expectation: a near-optimal scheme need not approach the uniform law on
its actual full support in total variation. Append to one share an
independent variable with probabilities 1/2 and 2^k equal probabilities
1/(2*2^k). Its entropy and alphabet overhead can be negligible relative
to a growing secret, while distance from uniform on the actual support
approaches 1/2. Privacy and recovery stay exact. Applied to F17 tensor
blocks this gives actual schemes approaching 8/5; applied to a hypothetical
sequence near 50/33 it gives a conditional transformation only. It does
not rule out removing the redundant padding or finding an equivalent
uniform representative.

## 4. New closure-valid coupling: one fresh secret shared across bases

This is a different conditional sampling construction from the prior
independent or adaptive source families.

Draw T independently of (S,X), with the same law as S. For each selected
maximal private U, sample its missing pair Y^U according to the original
kernel of the missing shares given (S=T,X_U). Take these samplings
conditionally independent given (T,X). Since X_U is independent of S,

    (T, X_U, Y^U) has exactly the original full scheme law,
    H(Y^U | T,X_U) = H(X | S,X_U).

The SAME fresh T is used for all bases. Cross-family conditional copy
recurrences are not assumed. At the endpoint every Y^U is a function of
(T,X_U), but all original labels remain as spectators. Every new variable
has the original share alphabet; bounded normalized entropies provide a
compactness bridge for approaching sequences. Therefore rigorous
infeasibility of this finite closed necessary model would exclude the
endpoint limit, not just finite attainment. The premise was independently
audited in `sprint7_global_mechanism.md`.

The first exact test uses U=P minus {0,2}. After quotienting valid
functional dependencies it has 1,002 free coordinates and 16,820 distinct
Shannon rows. A rational point at the fixed endpoint exists. The separate
verifier checks its full eleven-variable profile directly:

* 28,160 elemental conditional mutual informations and 11 terminal
  conditional entropies;
* every original and refreshed marginal, and all 256 independence
  equations between T and original subsets;
* functional completion in every context, with a deliberately corrupted
  secret-coordinate control rejected.

This point also passes all three new conditional bridge inequalities for
all 2,048 literal Z aggregates. It proves feasibility only of this declared
Shannon relaxation, not an actual scheme or almost-entropic realization.

The two-base model uses omitted pairs {0,2} and {0,3}, hence thirteen
atomic labels, 5,178 free coordinates and 112,592 distinct Shannon rows.
All local numerical runs were one-thread and bounded:

| Run | Solver limit | Result |
|---|---:|---|
| Minimize sum of free coordinates, dual simplex | 35 s | Timeout, no primal |
| Same objective, interior point | 30 s | Numerical candidate; exact reconstruction rejected |
| Zero objective, dual simplex | 20 s | Timeout, no primal |

The rounded interior-point candidate fails the exact row
I(label0;label1 | mask8144), with normalized slack

    -16237 / 9426084009964533824.

The supplied standard-library checker recomputes this rejection. Its small
magnitude explains why numerical feasibility tolerances and independent
coordinate rationalization are insufficient. No exact feasibility,
infeasibility, or bound follows for the two-base system. The artifacts
retain `exact:false`. No further solver runs or larger models are launched
in this piece. The initial sandbox could not read the existing local
SciPy installation; only these bounded calculations ran with approved
local access. No paid or remote compute was used.

## 5. Global operator structure and a false factorization shortcut

At a finite alphabet endpoint, the previous uniformity theorem gives a
support of size b^267. Conditional expectation that resamples the adjacent
pair {i,i+1} while fixing the other five shares is an orthogonal projection
P_i. The entropy face implies that neighboring projections commute:

    P_i P_(i+1) = P_(i+1) P_i
                = E[ . | S, the outside four shares ].

Their ranks are b^250 individually and b^233 for neighboring products.
The proof identifies independent endpoint coordinates in each conditioned
three-participant path, with the middle coordinate a bijective encoding
of the two endpoints. This is an exact finite endpoint theorem, not a
robust inequality.

A 192-row S3 x C2^5 conditional-code control satisfies private-pair
reversibility, all local neighboring product fibers and global
connectedness, yet distant resampling operators fail to commute at all
192 states. Thus those reduced premises do not force seven independent
edge-noise factors. The control is NOT an endpoint witness: it lacks other
required independence properties. The full endpoint constraints could
still matter. The explicit counterexample prevents an invalid global
factorization argument, without excluding nonlinear schemes generally.

## 6. Assessment and next research choice

We gained a rigorous, closed stability tool; we did not solve the
common-information extraction problem, improve a main bound, or construct
a nonlinear scheme. The operator formulation exposes additional exact
structure but currently lacks an infimum argument. A fresh-secret coupling
supplies a legitimate alternative closed model, with an exact one-base
limitation and an honestly unresolved two-base test.

The best next target is an analytical global compatibility statement for
shared-secret completions: either extract substantial approximately common
information, which (B) can now exploit, or build compatible nonlinear
completion maps that evade such extraction. The two-base equations are a
concrete small starting system; rank reduction or an explicit rational
extension is preferable to simply enlarging it. No evidence warrants
assuming which direction will succeed. Repeating local matching counts,
uniform-law repair, or the same literal-aggregate screen is not the next
step.

The focused piece ends here. The manuscript and stable branch are
preserved, the heartbeat stays paused between user-directed pieces, and
nothing is pushed or published.

## Reproduction

Standard-library verification:

```
python research_sprint7/bridge/face_stability.py
python research_sprint7/bridge/approximate_common_information.py
python research_sprint7/bridge/screen_conditioned_bridge.py research_sprint5/adaptive_s3_4_2_cuts_exact.json
python research_sprint7/bridge/check_noise_padding.py
python research_sprint7/global/check_heat_bath.py
python research_sprint7/refresh/check_refresh_profile.py research_sprint7/refresh/one_base.json
python research_sprint7/bridge/screen_conditioned_bridge.py research_sprint7/refresh/one_base.json --output research_sprint7/refresh/one_base_bridge_screen.json
python research_sprint7/refresh/check_rounding_rejection.py
```

Optional bounded discovery, using the pre-existing ignored `.deps`:

```
python research_sprint7/refresh/shared_secret.py --pairs "0,2" --seconds 25 --output research_sprint7/refresh/one_base.json
python research_sprint7/refresh/shared_secret.py --pairs "0,2;0,3" --method highs-ipm --seconds 30 --output research_sprint7/refresh/two_bases_ipm.json
```

AI-assisted separate implementations and adversarial checks are not human
peer review. Historical novelty of these deductions has not been established.
