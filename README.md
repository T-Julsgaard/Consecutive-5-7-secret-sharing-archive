# Cyclic secret sharing: entropy bounds and exact optima

**Current article:** [14-page revised paper](output/pdf/cyclic_secret_sharing_paper_revised.pdf),
[10-page technical supplement](output/pdf/cyclic_secret_sharing_supplement.pdf),
and [complete source archive](output/pdf/cyclic_secret_sharing_source.zip).
The article now starts from Herranz–Sáez's circle-versus-line question and
separates the completed results from the remaining nonlinear problem.
The [review response](notes/revision_review_response.md) records the mathematical,
attribution and exposition changes. In particular, the (6,10) value is a
consequence of prior prism results plus Shannon/linear duality, not a claim
of a historically new number.

The canonical editable sources are [main.tex](paper/latex/main.tex) and
[supplement.tex](paper/latex/supplement.tex). The former JSON manuscript is
preserved under `paper/history/`. The older unsuffixed PDF remains the baseline
copy because Windows held it open during revision; use the revised file above.

## Earlier result summary

**Current research index:** [Consolidated findings and ranked open questions](CONSOLIDATED_RESEARCH.md).
Both research streams are reconciled in the updated paper; the
[integration audit](notes/consolidation_audit.md) records inclusion decisions,
scope, verification and remaining proof gaps. The original (5,7) interval is unchanged.

**Five exact unrestricted cases:** c(5,8)=c(6,9)=c(6,10)=7/4 and
c(7,11)=c(8,13)=2. The latest path-and-square construction resolves
(5,8) and (6,10), with a common nine-inequality lower proof. The graph
method is prior ladder/prism methodology; the original cyclic rules and
parameter boundaries are checked explicitly.
[Proof, attribution and scope](notes/ladder_exact_cases.md).

```
python family_bounds/ladder_cover.py
python family_bounds/check_ladder_identity.py
```

**Stronger second family:** c(k,k+3)>=7/4 for all k>=5, and >=37/20 for
all k>=7. Also c(9,12)>=89/48. This determines when the circle-versus-line
comparison changes direction in that entire family. See
[the proof and exact scope](notes/three_gap_family.md).

```
python family_bounds/check_shannon_family.py
python family_bounds/check_three_gap_transfer.py
```

**New family theorem, 20 October 2026:** c(k,k+2)>=50/33 for every k>=5.
Thus the circle is strictly more expensive than the line throughout this
family, whose prior line value is 3/2. More generally, c(k,k+j)>=50/33 for
j>=2, k>=2j+1. The c(5,7) interval itself remains [50/33,8/5].
See [the proof](notes/family_lower_bound.md). Exact checks:

```
python family_bounds/check_six_minor.py
python family_bounds/check_embedding.py
```

**[Read the illustrated paper](output/pdf/cyclic_secret_sharing_paper_revised.pdf)**
or **[download the reproducibility package](output/pdf/cyclic_secret_sharing_source.zip)**.
The article and supplement include vector figures, complete arguments and
an AI assistance disclosure. [Editable text](paper/manuscript.md),
[production instructions](paper/README.md), matrices and exact certificates
are included in this repository.

There are seven participants 0,...,6 modulo 7. A coalition is authorized iff it
contains five cyclically consecutive participants. Equivalently its minimal
authorized coalitions are the complements of adjacent pairs. The objective
c(5,7) is the infimum of max_i log|share_i|/log|secret| over finite perfect schemes.

The verified unrestricted bounds are **50/33<=c(5,7)<=8/5**, while linear complexity is exactly 8/5.
The new uniform lower bound applies to nonlinear schemes and improves 3/2 by 1/66.
The unrestricted optimum remains open. See [the proof](notes/universal_gap.md).
The main scheme over F_17 has secret dimension 5, randomness 38, and eight field
elements per participant. REPORT.md leads with the result and its limitations;
SOURCES.md and the track notes contain proofs, prior art and unsuccessful work.
This repository is shared privately on GitHub at the author's request.
The manuscript is for author review and has not undergone independent human
peer review or journal submission. Earlier research notes record their status
at the time they were written.

## Reproduce the main result

Python 3.12 is sufficient; these commands use only the standard library:

```
python -m unittest discover -s tests -v
python graph_round2/component_lift.py --field 17
python make_dual.py graph_round2/component_lift_F17.json --output constructions/cyclic_5_7_8_5.json
python verify_scheme.py graph_round2/component_lift_F17.json constructions/cyclic_5_7_8_5.json --output certificates/eight_fifths_F17_verification.json
python entropy/check_extensions.py --ci entropy/graph_ci_certificate.json
```

The last command verifies the matching LINEAR lower bound; it is not an
unrestricted entropy lower bound. The main JSON matrices specify every share
row, with secret columns first and randomness columns afterward. Independent
uniform field coordinates are used. The verifier checks every coalition via
rank(M_A)-rank(M_A,randomness), accepting only full recovery or zero leakage.
It imports no construction-side elimination code. The code-dual exporter takes
an explicit input/output; running it with no arguments preserves the old 13/8
baseline reproduction command.

On this Windows host, use the bundled interpreter at
C:\Users\thoma\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe
if `python` is unavailable. The deterministic F_17 formula and determinant
certificate are in graph_round2/component_lift.py and its adjacent JSON files.
The original F_101 lift is independently regenerated with
`python entropy_round2/quotient_lift.py --make-scheme`.

## Additional exact checks and history

```
python entropy/check_certificate.py
python entropy/check_extensions.py
python endpoint_round3/check_face.py
python endpoint_round3/check_dm.py higher_entropy_round3/dm_single_farkas.json
python entropy/check_ak.py entropy/ak_disjoint_uniform.json
python entropy_round2/check_graph_face.py
python graph/verify_ideal_barrier.py
python graph/optimal_cover_rigidity.py
python baseline_round2/check_joint_compression.py
python copy_extensions/check.py copy_extensions/fixed_point_results.json
python graph/verify_piece_search.py
```

The previous 13/8 matrices and cover generators remain in graph/ and
constructions/cyclic_5_7_13_8.json. NumPy/SciPy are needed only for exploratory
searches and large scans, not the main construction or its exact verification.
Search scopes and commands are documented in notes/entropy.md,
notes/entropy_round2.md, notes/graph.md and notes/higher_entropy.md. The complete
original objective is preserved in OBJECTIVE.md. The author authorized the
initial GitHub upload of the paper and its supporting research package.

The nonattainment check uses the prior Double Markov lemma, not a generic
common-information assumption. Its six exact source terms imply an impossible
sum over seven rotations. This rules out finite attainment and does not
exclude a family approaching 3/2. See notes/endpoint_nonattainment.md.

## Uniform arbitrary-scheme lower bound

`python robust_round4/entropy/check_finite_k.py robust_round4/entropy/sharpened_k_4.json`

This standalone exact-fraction check proves the arithmetic identity for 50/33.
The required closure-valid, spectator-preserving extension is proved in
notes/universal_gap.md using the explicitly credited 2026 source construction.
The source hypothesis is mathematical; it is not inferred from LP feasibility.

## Broader optimality and exact method limits

The optimum8/5 also holds for all finite homomorphic schemes (including
nonabelian normal-subgroup schemes): see notes/homomorphic_optimum.md.
The fixed-target full-joint entropy chain has exact optimum50/33 for every
length>=3; notes/robust_entropy_round5.md proves this limit of that method.
These are distinct from the still-open unrestricted optimum.

```
python entropy/check_extensions.py --ci robust_round4/nonlinear/original_ci_8_5.json
python robust_round5/entropy/check_joint_exact.py robust_round5/entropy/joint_exact_6_stationary.json
python robust_round5/root/check_convex_barrier.py
```

## Asymmetric constraints and the full-S4-power obstruction

The unrestricted interval remains 50/33 to 8/5. A separate theorem now
excludes four-valued-secret uniform-coset schemes on the full group S4^m
with every share smaller than twelve, for any m and any secret subgroup.
See notes/normal_S4_obstruction_round6.md. This is a restricted nonlinear
family, not all perfect schemes or arbitrary ambient subgroups of S4^m.

The proof uses a universal asymmetric Shannon certificate. It also gives
min(share alphabet size)*max(share alphabet size)>=secret alphabet size^3.
See notes/weighted_entropy_tradeoff.md and run the separate exact checks:

```
python robust_round6/root/check_weighted_shannon.py
python robust_round6/unreduced/review_weighted_shannon.py
python robust_round6/nonlinear/normal_local_ports.py
python robust_round6/nonlinear/check_S4_point.py
python robust_round6/stability/audit_s4_obstruction.py
```

Round-6 joint-source and higher-variable experiments are documented in the
corresponding notes. Passing a relaxation does not establish an entropic
scheme. The older stationary joint witness now has an explicit ZY violation;
its exact Shannon-only barrier remains valid. Its replacement after valid
cuts still attains 50/33, so the universal bound has not improved this round.

## Focused unrestricted sprint, piece 1

The stable manuscript/results branch is `stable/verified-frontier-2026-10-19`
at8871149. The separate research branch is `research/unrestricted-optimum-sprint`.
The first bounded piece developed a stronger nested/exchangeable source
extension and its exact model; all tested valid information cuts still leave
50/33. It also rules out broad fixed-code nonlinear compression/reweighting
routes at arbitrary block length. No unrestricted solution is claimed.

See notes/unrestricted_sprint_piece1.md. Independent reproduction:

```
python research_sprint1/audit/check_exchangeable.py research_sprint1/exchangeable_8_joint_matus5.json
python research_sprint1/theory/check_face_identity.py
python research_sprint1/nonlinear/check_fixed_encoder.py
```

## Focused unrestricted sprint, piece 2

The second bounded piece forces the entire original entropy profile of
a hypothetical 50/33 endpoint and derives additional cross-orientation
constraints. It also gives exact counterexamples to unjustified
cross-family copy equations. The coupled endpoint computation remains
unresolved: numerical candidates fail exact rational verification, and
timeouts prove neither feasibility nor infeasibility. A proposed nonlinear
support target is unconstructed. The bounds and manuscript are unchanged.

See `notes/unrestricted_sprint_piece2.md` for scope and discovery commands.
Independent standard-library checks:

```
python research_sprint2/theory/original_face.py
python research_sprint2/theory/check_cross_face.py
python research_sprint2/audit/check_cross_context.py
python research_sprint2/audit/check_coupled_profile.py research_sprint2/audit/F17_coupled_profile.json
python research_sprint2/nonlinear/test_affine_switch.py
```

## Focused endpoint sprint, piece 3

Exact rational certificates now establish feasibility of the tested
two-orientation endpoint relaxation at 50/33, with both three and four
copies per family. All represented Sprint 2 face/CI conditions and saved
information cuts pass independently. This is a finite relaxation result,
not an almost-entropic vector or a secret-sharing construction. The bounds
and manuscript remain unchanged. The failed earlier rationalization and
the precise finite-method limitation are documented in
`notes/unrestricted_sprint_piece3.md`.

Independent verification needs only the Python standard library:

```
python research_sprint3/audit/audit_endpoint.py research_sprint3/reconstructed_m3.json --require-feasible
python research_sprint3/audit/audit_endpoint.py research_sprint3/reconstructed_m4.json --require-feasible
python research_sprint3/audit/test_endpoint_audit.py
```

## Nonlinear affine-support sprint, piece 4

The proposed four-secret uniform-affine target in (F3^2)^7 is now proved
impossible by exact conditional-entropy grid lifting and an existing
Shannon certificate. A finite-field corollary excludes four-secret
uniform-affine schemes below 8/5 over any common finite field. The
unrestricted interval and stable manuscript are unchanged. This does not
exclude general nonlinear laws or larger secret blocks.

Proof and next-step scope: `notes/unrestricted_sprint_piece4.md`.
Independent checks require only the standard library:

```
python research_sprint4/audit/check_rank_grid_lift.py
python research_sprint4/theory/check_structure.py
python robust_round6/unreduced/review_weighted_shannon.py
```

## Adaptive entropy and weighted nonlinear trades, piece 5

Sequential adaptive sources use an enlarged later conditioning base,
giving genuinely different valid copy equations. An exact adaptive4+2
endpoint point survives added mixed-family cuts and a complete exact
mixed distinct-atomicZYscreen. It is a finite relaxation certificate,
not an almost-entropic vector or a scheme. The4+4exact attempt timed out.
The nonlinear track identifies weighted trades outside the rejected
affine grid and a seven-trade nonnegative-gluing bottleneck; no actual
competitive construction is found. Bounds and manuscript are unchanged.

Scope and discovery commands: `notes/unrestricted_sprint_piece5.md`.
Independent standard-library checks:

```
python research_sprint5/audit/check_adaptive_profile.py research_sprint5/adaptive_s3_4_2_cuts_exact.json
python research_sprint5/audit/check_all_mixed_zy.py research_sprint5/adaptive_s3_4_2_cuts_exact.json
python research_sprint5/audit/check_mixed_screen.py research_sprint5/adaptive_s3_4_2_exact_mixed_zy.json
python research_sprint5/nonlinear/check_weighted_trade.py
```

## Global compatibility and finite endpoint structure, piece 6

For a uniform secret, hypothetical finite entropy attainment at 50/33
forces a uniform full share support and uniform maximal-private five-set
projections. The proof uses reversible private fibers, component
conditioning and endpoint extremality; no affine assumption is used.
The resulting cardinality and matching constraints are not contradictory.
The result neither excludes the endpoint nor improves the infimum.

A local parity control demonstrates why overlapping decoder marginals
do not automatically glue globally. A new exact six-variable information-
inequality screen also leaves the adaptive witness feasible in its
declared scope. No nonlinear construction below 8/5 is found. Full scope:
`notes/unrestricted_sprint_piece6.md`. Independent standard-library checks:

```
python research_sprint6/endpoint/check_face_consequences.py
python research_sprint6/trades/check_private_fibers.py
python research_sprint6/audit/check_entropy_mechanisms.py
python research_sprint6/audit/six_variable_sum.py research_sprint5/adaptive_s3_4_2_cuts_exact.json --seconds 30
```

## Closed stability and shared-secret completion, piece 7

The existing certificate yields a dimension-independent bound on information
nearly available to every maximal private coalition. It is valid for
almost-entropic extensions as well as finite schemes. The missing step is
to prove that near-optimal schemes force a substantial such variable.
No main bound changes: 50/33 <= c(5,7) <= 8/5.

A new shared-fresh-secret coupling has an exact one-base Shannon witness;
its two-base feasibility remains unresolved. The numerical reconstruction
failure is preserved with an exact rejecting row. Full mathematical scope:
`notes/unrestricted_sprint_piece7.md`. Standard-library checks:

```
python research_sprint7/bridge/face_stability.py
python research_sprint7/bridge/approximate_common_information.py
python research_sprint7/bridge/screen_conditioned_bridge.py research_sprint5/adaptive_s3_4_2_cuts_exact.json
python research_sprint7/bridge/check_noise_padding.py
python research_sprint7/global/check_heat_bath.py
python research_sprint7/refresh/check_refresh_profile.py research_sprint7/refresh/one_base.json
python research_sprint7/refresh/check_rounding_rejection.py
```

## Exact shared-secret test and global transport, piece 8

The two-base finite Shannon relaxation is now exactly feasible at 50/33,
with a separately checked rational certificate. The point also passes the
three stability tests for all 8,192 literal aggregates, but violates valid
Zhang--Yeung inequalities and therefore is not almost entropic. This is
a model-feasibility certificate, not a construction or improved bound.

The global completion analysis gives a permutation-coordinate formulation
and an entropy-expansion interpretation of the stability bridge. Neither
forces the missing nontrivial common information. Main bounds and the
manuscript remain unchanged. Scope and reproduction:
`notes/unrestricted_sprint_piece8.md`.

```
python research_sprint7/refresh/check_refresh_profile.py research_sprint8/exact/two_bases_exact.json
python research_sprint8/exact/diagnose_rounding.py
python research_sprint8/audit/check_zy_rejections.py
python research_sprint8/global/check_transport.py
python research_sprint8/audit/check_secret_alignment.py
```

## Qualitative bottleneck limitation, piece 9

Genuine cyclic schemes satisfying authorized-five independence, private
reversibility and six-share completeness can still have strong information
mixing. The actual F17 scheme satisfies an exact ten-base information
tensorization inequality, uniformly in tensor block length; its private
update chain has exact spectral gap 1/7. Thus those qualitative properties
alone cannot force the approximately common label sought by the bridge.
The numerical 50/33 face remains unresolved. No bounds or manuscript change.

Scope, proof and decision: `notes/unrestricted_sprint_piece9.md`.

```
python research_sprint9/expansion/check_tensorization.py
python research_sprint9/geometry/check_entropy_expansion.py
python research_sprint9/spectral/check_private_spectrum.py
python research_sprint9/spectral/check_mds_padding.py
python research_sprint9/spectral/check_numerical_face.py
```
# Three exact unrestricted cyclic optima (20 October 2026)

We now have c(6,9)=7/4 and c(7,11)=c(8,13)=2 for arbitrary perfect schemes. Direct
Shannon certificates give the lower bounds; a standard complete-bipartite
cover and linear code duality give explicit matching F17 constructions.
A refined K23-and-triangle cover matches the earlier 7/4 lower bound
for (6,9); see `notes/exact_six_of_nine.md`.
It does not extend to c(j+3,2j+3) for j>=6; explicit boundary controls
exhibit the extra authorized dual triples. The c(5,7) interval is unchanged.
Proof and scope: `notes/two_exact_optima.md`. Comparison with the state
before this chat: `notes/progress_comparison.md`.

```
python family_bounds/check_diagonal.py
python family_bounds/circulant_c4.py
python family_bounds/nine_vertex_cover.py
```
