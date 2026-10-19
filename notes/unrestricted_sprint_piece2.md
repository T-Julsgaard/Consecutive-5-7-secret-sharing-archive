# Focused unrestricted research, second piece

19–20 October 2026. **No change to the unrestricted interval:**

    50/33 <= c(5,7) <= 8/5.

The linear and finite homomorphic optimum remains 8/5. No nonlinear
construction below 8/5, universal improvement, or unrestricted optimum
is established in this piece. The manuscript is unchanged on the research
branch and preserved on `stable/verified-frontier-2026-10-19` at 8871149.

## What was proved

The previous piece's nonnegative equality identity forces every positive
Shannon summand of its certificate to vanish at equality. Already at U0=E,
those equations have exact rational rank 17 in the 17 original dihedral
coordinates. Thus the entire hypothetical 50/33 endpoint face has one
original entropy profile; this is not a property borrowed from one LP
witness. In representative order

    1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127,

its numerators over 33 are

    50,100,100,150,100,150,200,150,150,200,200,250,192,234,234,267,267.

For individually tightened source families, the fourth cumulative layer
also has forced directional leakage. The first four reduced copies have
additive conditional entropy given either B or C. The earlier equality
D_i=D is established only through i=3, not i=4.

Between rotated families, M_(s+4)=C_s union {a_s}. Data processing then
gives I(U_(s,k);U_(s+4,l)|C_s)=0 for k<=3 and every finite l. At
h1=50/33+epsilon its left side is at most 33 epsilon. These are valid
whole-face and quantitative constraints. They do not themselves contradict
an almost-entropic extension, and the coupled Shannon model may already
imply them. Full derivations and exact symbolic checks are in
`sprint2_face_theory.md` and `research_sprint2/theory/`.

This sharpens the description of a hypothetical endpoint rather than
proving that the endpoint is impossible. Historical novelty has not been
established; no new priority claim is made.

## A proof shortcut that fails

Independently sampled copy families can be tightened simultaneously while
preserving the complete original tuple. Each resulting family is a function
of its own support and is permutation symmetric internally. Its copy
recurrences hold on its own-base marginal, with other-family counts zero.

Those recurrences must NOT be extended to arbitrary other-family
conditioners. On the actual F17 scheme, one purported cross-context
equation has sides 41 and 38, in field dimensions. Concatenating all 14
dihedral images still gives 574 versus 532. A separate rational binary
noise augmentation of a perfect scheme reverses the sign; dihedral
concatenation preserves that opposite sign too. Therefore neither
one-sided replacement is universally valid for this simultaneous
construction. This does not exclude a different, adaptively coupled
auxiliary construction. Details, rational tables, and finite-field checks:
`sprint2_coupling_audit.md` and `research_sprint2/audit/check_cross_context.py`.

## The coupled endpoint computation remains unresolved

Selected orientations 0 and 3 because their base overlap has conditional
mutual information 1/33 on the forced face; offsets 1,2,5,6 instead have
17/11. `research_sprint2/coupled_sources.py` retains all eight original
labels, three reduced sources per family, all elemental Shannon classes,
and legitimate separate within-family permutations. Source functionality
holds in every joint context. Copy recurrences have other counts zero.
Applicable previously tested Zhang–Yeung/Matús inequalities are additionally
conditioned on other-family copies; that conditioning is valid for
unconditional information inequalities, unlike the failed copy shortcut.

The resulting model has 3,530 variables and 55,870 distinct inequality rows.
All CPU computations used one numerical thread and explicit limits:

* Global objective h1, 90-second dual-simplex/default HiGHS limit:
  timed out without a returned primal. Stored in `coupled_0_3_m3.json`.
* Fixed original endpoint face, zero objective, interior point:
  returned a numerical candidate, but rational reconstruction failed exact
  feasibility. An independent checker found a negative elemental CMI.
  This exploratory point was superseded by the subsequent fixed-face run.
* Same fixed face, 60-second dual simplex:
  timed out without a returned primal. Stored in
  `coupled_0_3_m3_face.json` (its metadata identifies `highs-ds`).
* Same fixed face, minimize the sum of free auxiliary coordinates,
  45-second interior-point limit: returned a numerical candidate; its
  saved rational reconstruction is explicitly `exact:false` and
  `primal_exact:false`. Independent checking rejects the elemental row
  I(X0;X1|one family-0 source,two family-3 sources), whose reconstructed
  slack is -1/162652748955730. Stored in
  `coupled_0_3_m3_face_simple_highs-ipm.json`.

These outcomes establish neither feasibility nor infeasibility of this
coupled endpoint system. They are NOT a method barrier, an improved lower
bound, or evidence of a realizable scheme. Fixed-face runs intentionally
mark `dual_exact:false`: a dual for their auxiliary objective cannot be
reported as a universal lower-bound certificate. The independent checker
also never claims dual verification.

As a positive regression, the checker accepts an actual F17 tightened
extension with two families and two sources each: 2,304 profile entries,
30,984 elemental Shannon rows, 144 support equations, and 128 own-base
copy equations, all exactly rational, at ratio 8/5. A separate code audit
found no concrete mathematical flaw in the model generation. This checks
the interface against a valid scheme, not feasibility at 50/33.

## A precise nonlinear construction target, not a construction

Changing the source support and the local encoding together escapes the
fixed-encoder limits from piece 1. One finite target is four affine spaces
C_s=a_s+L_s in (F3^2)^7, with potentially different directions L_s. Their
projections must agree on each maximal private coalition and be pairwise
disjoint on every minimal authorized coalition. Uniform sampling from
each support would then give a four-valued secret and shares of size at
most nine: ratio log(9)/log(4) approximately 1.58496 < 8/5.

No such spaces were found or shown to exist. No exhaustive search is
claimed. The all-128-coalition exact rank verifier passes a known-valid
F17 regression and rejects deliberately colliding secret supports.
`sprint2_nonlinear_support.md` gives the conditions and an argument showing
why the simpler common-linear-inner-encoder/nonlinear-outer-code variant
cannot improve the known linear optimum. That argument is construction
triage, not a new universal theorem or a principal contribution.

## Reproduction and next decisive step

Standard-library independent checks (no solver required):

```
python research_sprint2/theory/original_face.py
python research_sprint2/theory/check_cross_face.py
python research_sprint2/audit/check_cross_context.py
python research_sprint2/audit/check_coupled_profile.py research_sprint2/audit/F17_coupled_profile.json
python research_sprint2/nonlinear/test_affine_switch.py
```

To reproduce rejection of the exploratory candidate (expected assertion
failure, not a failed verified theorem):

```
python research_sprint2/audit/check_coupled_profile.py research_sprint2/coupled_0_3_m3_face_simple_highs-ipm.json
```

Discovery requires the existing local SciPy dependencies:

```
python research_sprint2/coupled_sources.py --fixed-face --simple-profile --method highs-ipm --time-limit 45
```

The next lower-bound step should resolve the coupled equality system
exactly, preferably by first eliminating forced zero equations using the
whole-face proof, or derive a stronger information inequality for its
combined Markov pattern. Simply lengthening a single-base Shannon model
is already ruled out by piece 1. A different valid adaptive source
construction can condition its copy base on earlier auxiliaries, but its
noise rate and functionality change; it requires a fresh proof, not the
invalid cross-context equation.

The nonlinear route needs an actual support design satisfying all private
projections simultaneously. The proposed finite target and its verifier
are not evidence that one exists. This bounded piece ends here; research
does not automatically resume between reports and the heartbeat stays
paused. No paper theorem or remote repository was changed.
