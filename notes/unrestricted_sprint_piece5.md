# Focused piece 5: adaptive extensions and nonlinear weighted trades

20 October 2026, Europe/Copenhagen. **No main bound improvement or
nonlinear construction below 8/5 was established.** The interval remains

    50/33 <= c(5,7) <= 8/5.

This piece pursued both directions requested by the user. It tested a
genuinely different, sequential entropy construction and developed a
nonlinear probability mechanism outside the exhausted affine target.
The stable manuscript at 8871149 and all existing verified results remain
preserved. No manuscript files were changed, and nothing was pushed.

## 1. New entropy premise: genuinely adaptive later sources

The earlier simultaneous construction supplied sources separately over
M0=55 and M1=59. Inserting other-family sources into those copy equations
was explicitly disproved. We do not reuse that shortcut.

Instead first build four individually tightened sources V over the
original target a0=64 and support M0=55. Then construct two fresh
conditionally IID copies of a1=4 over the enlarged base

    B1=(M1=59, ALL four V sources).

Individually tighten the later copies, giving W. Their noise is now
c1=H(a1|M1,V_all), not H(a1|M1). They obey

    H(Wj|M1,V_all)=0,
    H(T,V_J,W_[l])=H(T,a1,V_J,W_[l-1])-c1

for T contained in M1 and every selected subset J of V, at every represented
later stage l. The earlier V-copy equations still have W count zero. W
are NOT assumed to be functions of M1 alone.

The construction is valid for almost-entropic originals by first extending
entropic approximations, tightening, taking a bounded subsequence, and
then averaging the entire extension over V and W permutations. Post-
extension averaging matters: symmetry of entropy coordinates does not
by itself assert distributional symmetry of a conditional sampler.
The source proof and exact scope are independently audited in
`sprint5_adaptive_audit.md`.

A positive control using all fourteen dihedral copies of the actual F17
scheme verifies the formulas. Its later adaptive source has three more
field dimensions than the old original-only-base source in EACH component.
Thus this is a different construction with different valid equations,
not the old model with an invalid extra recurrence. The two finite
relaxations are not claimed to dominate one another in every respect.

## 2. Exact outcome and non-Shannon challenge

The full original marginal remains dihedrally symmetric; auxiliary
permutation symmetry is imposed only within the two legitimate families.
All original labels remain spectators. The endpoint version imposes the
unique original 50/33 face and every represented first-family equality
proved in prior pieces. The old M1-only endpoint formulas are NOT imposed
on the new adaptive W sources, since they have a different base.

The 4+2 model has 3,321 discovery variables, 51,289 distinct inequality
rows and 514 equation rows before the new mixed cuts. A bounded one-thread
interior-point run returns a numerical point at 50/33. Independent
coordinate rationalization fails, as in earlier pieces; coherent exact
active-equation elimination succeeds. The resulting profile has 3,840
coordinates and passes a separate standard-library implementation.

That first exact witness is NOT almost entropic. A mixed-family
Zhang–Yeung screen identifies three violated substitutions, with exact
negative slacks independently recomputed. The strongest saved substitution
has slack

    -315810308760013 / 121112880150254520.

Its exclusion is an exact statement about that witness, not about the
entire endpoint face. We add all three valid inequalities to the model,
reoptimize, and again reconstruct a rational endpoint point.

The final file `research_sprint5/adaptive_s3_4_2_cuts_exact.json` independently
passes all the following:

| Check | Exact rows |
|---|---:|
| Elemental Shannon | 55,050 |
| Functional source equations | 144 |
| Earlier and adaptive copy equations | 448 |
| Applicable saved conditioned information cuts | 81 |
| Original and first-family endpoint equations | 101 |
| Added mixed-family Zhang–Yeung cuts | 3 |

The checker independently regenerates the applicable information-cut
manifest. It imports neither the numerical generator nor an optimizer.

The float screen alone would not certify absence of violations. A second,
independent checker converts every coordinate to an integer using their
common denominator

    58989212521094492736

and verifies EVERY mixed-family distinct-atomic Zhang–Yeung substitution:
both source families must appear among the four distinct atoms; every
disjoint original conditioner and every remaining source-count conditioner
are included. All 475,648 ordered-type rows, including duplicates, pass
exactly, with minimum slack zero. This takes about two seconds. The
discovery screen reports 316,416 quotient substitutions; these are different
enumerations, and their differing counts are not contradictory.

The result rules out excluding this endpoint with only these finite
constraints and this complete mixed-atomic ZY scope. It does not assert
all aggregate-variable ZY inequalities, all five-variable inequalities,
almost-entropic realizability, all orientations, all horizons, or scheme
existence. It is not an infinite-horizon barrier for adaptive methods.

## 3. Larger adaptive test: unresolved, not a certificate

One increment to four earlier plus four later sources was also attempted.
The model has 5,681 variables, 92,094 distinct inequality rows and 832
equations. Its bounded numerical solve returns an approximate endpoint
point. The exact reconstruction hits its 60-second cap; its last reported
rank was 5,678, with 5,681 variables. That was progress output, not a
completed rank calculation. No exact 4+4 profile is claimed.

The numerical file and an explicit timeout checkpoint are preserved as
`adaptive_s3_4_4.json` and `adaptive_s3_4_4_reconstruction_status.json`.
This outcome establishes neither feasibility nor infeasibility. We do
not repeat or extend the computation during this bounded piece.

## 4. Nonlinear mechanism beyond the rejected entropy grid

Any finite perfect scheme with real conditional probabilities can be
rationalized while preserving its positive supports and actual share
alphabet sizes. With a common denominator D, each secret law can therefore
be represented by D equally likely dealer microstates with repeated
share rows. Repeated rows may NOT be discarded: uniform sampling on
distinct rows is a genuine extra restriction.

Weighted overlapping probability trades give a concrete way to leave the
quarter-integer conditional entropy grid. An exactly verified toy 2-of-2
scheme demonstrates this: one secret has tuple multiplicities 2,1,1 and
the other 1,1,1,1; both singleton distributions are identical, and the pair
supports are disjoint. Uniformizing the distinct rows destroys privacy.
This toy mechanism is not a competitive scheme for the seven participants.

For our actual access structure, decompose a secret-dependent difference
of probability tensors into product-reference interactions. Privacy kills
every interaction contained in a private coalition. Exactly 15 interaction
sets can remain: the seven authorized five-sets, the seven six-sets and
the seven-set. Each authorized marginal sees ONLY its own five-way
interaction.

These are 15 interaction SETS, not 15 parameters: nine-symbol shares leave
4,161,536 coefficients per secret-dependent difference in this space. The
characterization alone does not make a blind global search practical.

A concrete nonlinear design still needs two stages:

1. Construct seven secret-colored five-way trades with identical lower
   private marginals and disjoint authorized supports.
2. Glue them, using sixth- and seventh-order interactions, into nonnegative
   global conditional laws. Higher interactions cannot repair collisions
   already present in an authorized marginal.

For fixed proposed colored supports, existence of balancing weights is a
rational LP. A rational infeasibility certificate can be given as balanced
scores on private projections; the proof and normalization are in
`sprint5_nonlinear_mechanism.md`. This is elementary LP duality, not a new
universal information inequality or a historical-priority claim.

No family of seven compatible decoding trades, competitive global support,
or balanced probability table was found. The interaction decomposition and
rationalization tools identify the missing construction step; they are
not evidence of existence and are not presented as a main theorem for the
paper. No large nonlinear support enumeration was launched.

## 5. Infimum and significance

Neither direction closes the gap in this piece. Exact consistency of a
finite relaxation does not show a scheme exists, or even an almost-
entropic extension. Excluding one witness with a non-Shannon inequality
does not exclude every endpoint point. No endpoint nonattainment theorem
or improved unrestricted infimum bound is claimed.

Conversely, a future exact contradiction in a genuinely necessary CLOSED
finite adaptive system WOULD exclude approaching schemes by compactness:
the original shares and every fixed number of auxiliary coordinates are
uniformly bounded after H(S)=1 normalization. Any approaching sequence
has a convergent extension subsequence, with source equations and fixed
inequalities surviving in the limit. That argument is audited, but its
infeasibility premise is not met here.

The useful progress is a valid different entropy mechanism subjected to
an exact non-Shannon challenge, plus a nonuniform nonlinear mechanism
that escapes the last construction barrier. Neither is a major new
result on the value of c(5,7). Repeating this same adaptive 4+2 system,
more single-base Shannon layers, or four uniform affine ternary supports
would not address the missing mathematics.

A next piece should have one explicit new ingredient: compatible local
weighted decoding trades on the nonlinear side, or a relation involving
more orientations/aggregate variables not present in the certified
adaptive system. Larger search size alone is not that ingredient. The
ultimate alternatives remain universal 8/5 optimality or a truly nonlinear
construction below it, with neither assumed correct.

## 6. Reproducibility and checkpoint

Independent exact checks require only the standard library:

```
python research_sprint5/audit/check_adaptive_profile.py research_sprint5/adaptive_s3_4_2_cuts_exact.json
python research_sprint5/audit/check_all_mixed_zy.py research_sprint5/adaptive_s3_4_2_cuts_exact.json
python research_sprint5/audit/check_mixed_screen.py research_sprint5/adaptive_s3_4_2_exact_mixed_zy.json
python research_sprint5/audit/test_adaptive_profile.py
python research_sprint5/nonlinear/check_weighted_trade.py
```

Discovery uses the pre-existing SciPy installation, one numerical thread
and a 45-second solve cap; exact elimination has its own 60-second cap:

```
python research_sprint5/adaptive.py --time-limit 45
python research_sprint5/reconstruct.py research_sprint5/adaptive_s3_4_2.json --seconds 60
python research_sprint5/mixed_zy.py research_sprint5/adaptive_s3_4_2_exact.json
python research_sprint5/adaptive.py --cuts research_sprint5/adaptive_s3_4_2_exact_mixed_zy.json --time-limit 45
python research_sprint5/reconstruct.py research_sprint5/adaptive_s3_4_2_cuts.json --seconds 60
```

The exact point, not a solver's status or a particular active-set choice,
is the lasting feasibility evidence. Prior coordinate-tightening machinery
is credited in the existing source notes; the present adaptive specialization
does not claim a new general extension theorem. Rational trades and
interaction decomposition are standard mathematical tools. No historical
novelty or human peer-review claim is made. Stop after this focused piece;
the reset heartbeat remains paused between user-directed pieces.
