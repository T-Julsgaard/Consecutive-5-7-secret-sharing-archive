# Consolidated findings and open research questions

Updated 20 October 2026. This is the current research index, consolidating both
handoffs against research baseline `ddeada1` (manuscript baseline `68b0fd1`).
It supersedes chronological status statements, not their proofs or artifacts.
The original problem is still perfect cyclic (5,7) secret sharing. The current paper retains the constructions and mathematical results while organizing them around the circle-versus-line question. The finite endpoint and local structural proofs now appear in a separate technical supplement. See [the review response](notes/revision_review_response.md) for attribution corrections, evidence scope and editorial decisions.

**Current frontier:** `50/33 <= c(5,7) <= 8/5`. Linear and finite normal-subgroup
homomorphic optima are exactly `8/5`. Five other unrestricted optima are attained.
No Sprint 1–15 result improves the unrestricted (5,7) interval.

- [Updated paper](output/pdf/cyclic_secret_sharing_paper_revised.pdf)
- [Technical supplement](output/pdf/cyclic_secret_sharing_supplement.pdf)
- [Editable manuscript](paper/manuscript.md) and [canonical LaTeX source](paper/latex/main.tex)
- [Verified source package](output/pdf/cyclic_secret_sharing_source.zip)
- [Integration decisions and audit](notes/consolidation_audit.md)
- [Production verification](paper/production_checks.json)

The ordering below prioritizes the original problem, complete optimization
results, broad family consequences, then reusable structural tools. This is
an editorial assessment of significance, not a probability of future success.

## Established findings, in order of importance

### F1. The original (5,7) frontier and the exact restricted optimum

The explicit F17 original-rule scheme has secret dimension 5, randomness 38,
and share dimension 8. Its dual graph scheme has randomness 13. Exact rank
checks cover all 128 coalitions. The deterministic atom/component formula,
fourteen nonzero reconstruction determinants, orthogonal-code duality and
separate F101 construction make the upper bound reproducible.

The matching linear lower bound uses the prior complement(P6)/Gamma93 result
and **linear** duality. A direct common-information certificate extends the
lower bound to the precise finite homomorphic class: a uniform finite-group
element with secret and shares its cosets of normal subgroups. It includes
nonabelian groups, but not arbitrary nonlinear functions with group labels.

The uniform `50/33` lower bound covers arbitrary finite perfect schemes and
their infimum. It uses a conditional quantitative refinement of Csirmaz's
prior almost-entropic extension machinery and a 24-term rational certificate.
It also bounds average share entropy. The older finite nonattainment of `3/2`
is explanatory background; the uniform bound is stronger.

Evidence: [construction](notes/eight_fifths.md),
[construction review](notes/eight_fifths_construction_review.md),
[restricted optimum](notes/homomorphic_optimum.md),
[universal proof](notes/universal_gap.md),
[source audit](notes/robust_literature_round4.md),
[matrix](constructions/cyclic_5_7_8_5.json),
[certificate](robust_round4/entropy/sharpened_k_4.json).
Paper: Sections 3–5; supplement Sections S5–S6.

### F2. Five exact unrestricted optima, with matching constructions

Attribution correction after the supplied review: the (6,10) value follows from Csirmaz's prior prism theorem and Shannon/linear duality. The five values are valid; they are not five historically new numerical discoveries.

| Cyclic instance | Exact c(k,n) | Field | Secret | Share | Randomness |
|---|---:|---|---:|---:|---:|
| (5,8) | 7/4 | F17 | 4 | 7 | 36 |
| (6,9) | 7/4 | F17 | 4 | 7 | 44 |
| (6,10) | 7/4 | F23 | 4 | 7 | 46 |
| (7,11) | 2 | F17 | 2 | 4 | 31 |
| (8,13) | 2 | F17 | 2 | 4 | 37 |

Dimensions describe the **original cyclic schemes**, not just auxiliary
graphs. Each lower bound is direct on the original entropy profile and applies
to arbitrary schemes and infima. Explicit linear matrices attain it, also for
average share entropy. Standard ideal graph blocks and linear code duality
provide the upper bounds; no unrestricted duality theorem is assumed.

The (5,8)/(6,10) path-and-square cover has load 7 and edge coverage 4.
The (6,9) construction uses nine K(2,3) blocks and doubled triangles with
the same load/coverage. The two cost-2 cases use cyclic C4 blocks with load
4 and coverage 2. Csirmaz's ladder/prism construction and prism optimum are
prior work. The project supplies cyclic consequences and exact artifacts,
with historical priority still subject to specialist review.

Evidence: [ladder cases](notes/ladder_exact_cases.md),
[(6,9)](notes/exact_six_of_nine.md),
[cost-2 cases](notes/two_exact_optima.md),
[matrices](constructions), [direct certificates](family_bounds).
Paper: Sections 6–7. The (6,10) value follows also from prior prism results and Shannon/linear duality; five exact values does not mean five historically new numbers.

### F3. Infinite family bounds and circle-versus-line comparisons

| Scope | Established lower bound | Main ingredient |
|---|---:|---|
| j>=2, k>=2j+1 | c(k,k+j)>=50/33 | Weighted six-participant obstruction and conditional extension |
| k>=5 | c(k,k+3)>=7/4 | Direct Shannon certificates and transfer |
| k>=7 | c(k,k+3)>=37/20 | Weighted ten-participant path obstruction |
| (k,n)=(9,12) | c(9,12)>=89/48 | Stronger direct cyclic certificate |
| j>=3 | c(j+2,2j+2)>=7/4 | Nine aggregate inequalities with symbolic cancellation |

All also bound average share entropy. The six-participant inequality is
`25(H(X0)+H(X5))+8(H(X2)+H(X3)) >= 100 H(S)`; retaining positions
`0,1,j,j+1,2j,2j+1` requires `k>=2j+1`. The ten-participant weights are
`(7,1,6,2,4,4,2,6,1,7)`, giving `74 H(S)` with total weight 40.
The all-size results use proofs of the gap/transfer and cancellation, not
extrapolation from a parameter scan.

Consequences: the circle costs strictly more than the line for `n=k+2,k>=5`.
For `n=k+3,k>=3`, prior exact values are `3/2` at k=3,4; the new exact values
are `7/4` at k=5,6; and the lower bound exceeds `7/4` for k>=7. The circle
costs less than the line at k=3,4 and more for all k>=5 (line value `5/3`).
This classifies the value `7/4` and the comparison direction, not all exact
values for k>=7. For j>=4, the 2025 source can already give stronger numbers
than `50/33`; the broad theorem is not a numerical improvement everywhere.
For j>=5 the short `7/4` bound likewise need not improve prior bounds.

Evidence: [six-position proof](notes/family_lower_bound.md),
[three-extra family](notes/three_gap_family.md),
[nine-inequality proof](notes/ladder_exact_cases.md),
[comparison](notes/progress_comparison.md).
Paper: Sections 5–7 and Appendix A.

### F4. The finite local nonlinear problem has an exact weighted description

Condition on `E=(X1,X2,X4)` and name `U=X0,V=X5,T=X3,W=X6`.
At the forced symmetric endpoint, the conditional entropies in units
`H(S)/33` are `S=33; U=V=T=50; W=42; UT=VT=100; UV=UW=VW=TW=84;`
every residual triple/full tuple has entropy 117. These are conditional
entropy **averages**; in particular W need not have 42 units at every E=e.
The unique dihedral original face comes from exact rank-17 equality constraints.

The local premises are uniform S; recovery from UT,VT,UVW; privacy of
UV,UW,VW,TW; completion of the entire local source by S plus each private
pair; `I(U;T)=I(V;T)=I(U;V|ST)=0`. For this exact finite class, balanced
decoder cells force
`P(s,u,v,t)=m p_U(u)p_V(v)p_T(t)` on matching decoder rectangles.
Disjoint rectangle decompositions and unique, weight-balanced W labels are
necessary and sufficient. Arbitrary positive marginal weights are permitted.
This characterizes actual local laws, not every cyclic scheme or every
almost-entropic endpoint profile. A global extension is still required.

Evidence: [normal form](notes/sprint13_rectangle_normal_form.md),
[review](notes/sprint13_rectangle_review.md),
[endpoint face](notes/sprint2_face_theory.md).
Supplement: Section S1.

### F5. Uniform connected components are a valid reduction only with costs

Let `Delta=I(U;V)-I(U;V|W)`, `L=I(U;W|V)+I(V;W|U)`, and
`D=I(U;T)+I(V;T)+I(U;V|ST)`. In the finite uniform-secret perfect-access
exact-completion class, **without imposing D=0**, the open inequality
`Delta <= aL+(2a+1)D` holds for every weighted law iff it holds for every
uniform connected law, for each a>=0. The equivalence is proved; the
inequality is unproved for general nonlinear laws.

Joining rows sharing a maximal private pair gives uniform conditional
components. The gap functional has exact nonnegative transfer correction
`a I(Z;U)+a I(Z;V)+(2a+1)I(Z;T)+H(Z|W)`.
Three actual binary controls show conditioning can separately destroy each
of the three independence premises. Uniform row weights do not imply uniform
share marginals. The exact completion-error formula is proved; it does not
automatically extend the proposed inequality to approaching schemes with only
vanishing normalized defects.

Evidence: [component proof](notes/sprint15_joint_compatibility.md),
[counterexamples](notes/sprint15_component_analysis.md),
[completion and closure](notes/sprint15_completion_scope.md),
[independent audit](notes/sprint15_independent_review.md).
Supplement: Section S2.

### F6. Robust tension reduction, with a disproved intermediate shortcut

For arbitrary finite local laws,
`Delta <= C^1(U;V)+G`, where
`G=I(U;T)+I(U;V|ST)+I(S;W|T)`.
Here C^1 is Banerjee–Griffith's prior minimum of
`I(A;V|U)+I(A;U|V)+I(U;V|A)` over stochastic UV channels. The seven-term
identity and interaction decomposition prove the reduction, including
conditioning on E with an E-dependent channel.

Balanced sequences approaching the forced face need
`liminf C^1(U;V|E)/H(S)>=7/33`; an unsymmetrized family requires averaging
the fourteen contexts. No contradictory upper bound is proved. The proposed
standalone cap `C^1<=3L` is **false**, even under all full local premises:
an actual connected quaternary core has L=Delta=0 but C^1>0. This does not
refute `Delta<=3L`. The generic leakage coefficient one is sharp inside
actual F17/F101 stationary tightened-source constructions.

Evidence: [proof, controls and attribution](notes/sprint13_leakage.md),
[review](notes/sprint13_rectangle_review.md).
Supplement: Section S3.

### F7. A quantitative stability bridge is valid but lacks an extraction theorem

For the full cyclic scheme let
`delta=average_i H(Xi)-(50/33)H(S)` and
`eta=max_private_A H(Z|X_A)`. For any auxiliary Z,
`I(X;Z)+(18/7)sum_i I(Xi;Z)+21 I(S;Z) <= 57 delta+(620/11)eta`.
It is valid for finite laws and the specified almost-entropic extensions.
If Z is determined by X this bounds H(Z). A nontrivial macroscopic label
with uniformly controlled eta would improve the lower bound, but existence
of that label is not proved. One-bit expansion statements use absolute delta
and do not control a normalized infimum with growing secrets.

Evidence: [bridge](notes/sprint7_entropy_bridge.md),
[review](notes/sprint7_bridge_review.md),
[global interpretation](notes/sprint8_global_completion.md).
Supplement: Section S4.

### F8. Finite endpoint rigidity and global transport constrain constructions

A hypothetical finite uniform-secret entropy endpoint has uniform full
support, connected private-fiber graph, reversible private fibers, authorized
five-share independence and six-share completion. With secret size m,
`m=t^11`, private projection size `t^78`, full support `t^89`.
At **alphabet** attainment the stronger sizes are secret `b^33`, shares
`b^50`, private-five image `b^234`, authorized-five product `b^250`, full
support `b^267`. These are consistent necessary conditions, not an exclusion.

Secret-transport maps have a permutation normal form; private-fiber components
are loop orbits. Exact neighboring authorized-update operators commute under
the endpoint conditions; distant commutation is not forced by the tested
weaker premises. Entropy-signature equality does not imply equality of named
conditional laws. None of these finite support statements alone controls
approaching schemes.

Evidence: [rigidity](notes/sprint6_trade_structure.md),
[transport](notes/sprint8_global_completion.md),
[alignment control](notes/sprint8_secret_alignment.md),
[operator control](notes/sprint7_global_mechanism.md).
Supplement: Sections S1 and S5–S6, with detailed supporting research notes.

### F9. Exact method limits and actual counterexamples prevent false proofs

These are useful negative results, ordered by the breadth of the route they
restrict. Each conclusion stops at the stated premises.

| Finding | Exact scope and consequence | Evidence |
|---|---|---|
| Qualitative bottleneck route fails | Actual F17 scheme satisfies qualitative access, independence and completion but has information contraction; arbitrary tensor-block labels obey a ten-base bound. Its private-update spectral gap is 1/7. Polynomial padding also gives nonmixing. Numerical endpoint relations are essential. | [Sprint 9](notes/unrestricted_sprint_piece9.md) |
| Source/copy relaxations admit endpoint points | Single-base Shannon optimum is 50/33 for all horizons >=3. Tested two-family 3/4-copy and adaptive 4+2 models have exact rational points. Not all cuts, orientations, horizons or almost-entropic realizations. | [1](notes/unrestricted_sprint_piece1.md), [3](notes/unrestricted_sprint_piece3.md), [5](notes/unrestricted_sprint_piece5.md) |
| Shared-secret two-base Shannon model is feasible | Exact witness passes the declared system but violates conditioned Zhang–Yeung by -2/33. That rejects the witness, not the entire face. | [8](notes/unrestricted_sprint_piece8.md) |
| Cross-context copy shortcut is false | Actual F17 equations give 41 versus 38; a binary augmentation reverses the proposed inequality sign. Valid adaptive sources change their bases and equations. | [2](notes/unrestricted_sprint_piece2.md), [5](notes/unrestricted_sprint_piece5.md) |
| Fixed F17 encoders cannot be cheaply modified | Deterministic local compression is injective for full-support blocks; raw-map privacy forces uniform randomness; secret relabeling cannot enlarge the secret. Simultaneous encoder/support redesign escapes these premises. | [1](notes/unrestricted_sprint_piece1.md) |
| Four uniform affine supports excluded | Four-secret target in (F3^2)^7 fails by entropy-grid lifting; the stated common-field corollary excludes that four-secret affine route below 8/5. Larger blocks/nonuniform or nonaffine laws remain open. | [4](notes/unrestricted_sprint_piece4.md) |
| Two nonlinear cores fail fourth-share completion | Actual cores match the endpoint S,U,V,T marginal; sufficient-statistic and tensorized ribbon arguments bound W by 35t or 40t versus required 42t. A valid completion matches 30/32 entropy coordinates. These are source-specific. | [10](notes/unrestricted_sprint_piece10.md), [11](notes/unrestricted_sprint_piece11.md) |
| Local scalar agreement constraints are insufficient | Exact ANOVA/collision witness passes 768 scalar rows at every integer b>=2; not an actual law or complete PSD model. Residual-only Shannon extension also has a general direct-sum/truncation barrier. | [12](notes/unrestricted_sprint_piece12.md) |
| Strong statistic/ribbon shortcuts fail | Actual decoder-rich core needs longer decoding statistics; actual cyclic controls refute the proposed strong ordinary ribbon. Product-block sources do satisfy Q, but arbitrary nonlinear sources need not have product blocks. | [11](notes/unrestricted_sprint_piece11.md), [12](notes/unrestricted_sprint_piece12.md), [13](notes/unrestricted_sprint_piece13.md) |
| Anchored permutation decoder mechanism excluded | Coprime monodromy proof covers the specified common-anchor product decoder, beyond its nine-letter scan. A second coloring has a parity obstruction. Contextual decoders remain outside it. | [13](notes/unrestricted_sprint_piece13.md) |
| New 72-row core has no W fiber | All 297 compatible matching triples fail; positive reweighting of that fixed support does not help. Small 3-secret/4-symbol fibers have two types. One C6/C3 development fails all 3,888 joins; not all joint designs. | [14](notes/unrestricted_sprint_piece14.md) |
| Graph covers cannot be extrapolated past their cyclic ranges | Ladder cover fails as a cyclic dual at j>=5, first triple {0,4,8} for (7,12). C4 cover fails at j=6, first triple {0,5,10} for (9,15). Triples are authorized in the **dual**. | [ladder](notes/ladder_exact_cases.md), [C4](notes/two_exact_optima.md) |
| Fixed ten-position Shannon obstruction is exhausted at 37/20 | Exact primal witness proves optimality only for that minor and those inequalities. Larger numerical path tests and n=15 exploration yield no retained stronger theorem. | [family](notes/three_gap_family.md), [handoff](notes/consolidator_handoff_from_second_chat.md) |

## Unanswered questions, in order of importance

These are questions, not established findings. Ranks reflect mathematical
impact and prerequisite dependencies; proposed routes have no success guarantee.

| Rank | Question | What a decisive answer must establish |
|---:|---|---|
| Q1 | Is unrestricted c(5,7)=8/5, or can nonlinear schemes improve it? | A universal bound reaching 8/5, or an actual full seven-participant perfect scheme below it. Finite endpoint exclusion at 50/33 alone settles neither alternative. |
| Q2 | Can local correlation targets be proved with independence **and completion** error control? | Prove/refute Delta<=0 or the weaker Delta<=3L under full local premises. For an infimum improvement, seek a closed almost-entropic argument or a source-independent bound such as Delta<=3L+7D+K sum_private_AB H(SUVTW|SAB), K finite. Excluding 50/33 would still not prove 8/5 optimality. |
| Q3 | Does the exact-completion class have the required normalized entropy density or repair property? | Show that the relevant zero-defect limits of approaching cyclic schemes lie in the closure of exact finite completion laws, or supply another valid bridge. Proving R_a only on uniform connected finite laws leaves this separate step. |
| Q4 | Can one jointly design nonlinear rectangles and fourth-share fibers, then glue all seven positions? | Produce actual nonnegative weighted laws with identical private distributions and disjoint authorized supports. A local counterexample to a conjectured inequality need not be a better global scheme. Nonuniform, nonhomomorphic designs remain possible. |
| Q5 | What are c(7,10), c(8,11), c(9,12), and the matching bounds/asymptotics for c(k,k+3)? | Close individual gaps beyond the exact 7/4 level; respect lower bounds 37/20 and 89/48. Extend constructions or derive genuinely stronger obstructions. |
| Q6 | What structure makes linear and unrestricted optima coincide in some cyclic families? | A theorem with precise parameter/class restrictions explaining the five exact cases and determining further families. Restricted (5,7) optimality is insufficient evidence by itself. |
| Q7 | Can privacy-sensitive tension or global stability yield a new obstruction? | Derive a valid C^1 estimate retaining W's privacy role, or extract a macroscopic approximately private-common label for the bridge. The standalone C^1<=3L cap and qualitative bottleneck shortcut are disproved. |
| Q8 | Can new entropy extensions or different obstructions improve the family/(5,7) bounds? | Add a proved relation outside the exactly feasible tested systems, with a rational certificate or a closed necessary-system contradiction. Larger numerical solves alone do not suffice. |
| Q9 | Can hypergraph constructions handle extra dual triples at (7,12) and (9,15), and what are circle-versus-line comparisons for j>=4? | Authorize the missing triples without violating private sets; use exact graph-duality boundaries. The existing graph covers provide no cyclic theorem past those boundaries. |
| Q10 | Can long certificates become short structural or formally verified proofs, and can schemes use fewer resources? | Simplify the remaining rational proofs; formalize source/closure steps; lower fields, secret dimensions or randomness while preserving every coalition. The nine-inequality proof already handles two cases. |
| Q11 | How much of the project's claimed cyclic improvement is historically new? | Specialist examination and a wider primary-source search, including equivalent graph/hypergraph formulations. Existing bounded searches do not establish exhaustive priority. Human mathematical review remains outstanding. |

## Coverage of both research streams

The following supporting inventory retains useful deductions and unresolved
computations that are not all promoted into the paper. The links lead to the
full proofs and reproduction commands, including their exact domains.

| Checkpoint | Additional retained findings and computation status |
|---|---|
| [1](notes/unrestricted_sprint_piece1.md) | Individually tightened IID copies give a valid nested, spectator-preserving extension; a nonnegative equality-face identity quantifies losses. Final eight-copy profile passes its declared 26,661 orbit rows and saved cuts. Earlier four-copy rationalization is explicitly inexact and unused. |
| [2](notes/unrestricted_sprint_piece2.md) | Original face has rational rank 17; four-layer directional leakage and cross-orientation CI bounds hold, including a 33-epsilon quantitative bound. Coupled numerical attempts alone were unresolved here; piece 3 supplies later exact feasibility. The proposed four-secret affine target was only a target, later excluded in piece 4. |
| [3](notes/unrestricted_sprint_piece3.md) | Exact 3-copy and 4-copy points pass 59,656 and 97,544 elemental rows, plus the recorded equations/cuts; 600 cross-family Zhang–Yeung substitutions also pass each. They need not form restrictions of one infinite extension. A genuinely necessary closed finite endpoint system, if proved infeasible, would exclude approaching sequences by compactness; that premise was not obtained. |
| [4](notes/unrestricted_sprint_piece4.md) | Quarter-grid entropy lifting proves the affine exclusion without a global finite search. A scalar affine switching target would induce an impossible ideal linear scheme. Larger-secret block grids become finer and escape this argument; mixed-characteristic and general nonlinear laws are outside the stated common-field corollary. |
| [5](notes/unrestricted_sprint_piece5.md) | Adaptive later sources legitimately use the enlarged base and changed noise rate. The exact final 4+2 point passes all 475,648 declared mixed-atomic ZY rows. The 4+4 reconstruction timed out and proves neither feasibility nor infeasibility. Finite perfect laws can be rationalized with repeated dealer microstates; deleting repeats can destroy privacy. Product-reference interactions leave 15 authorized interaction sets, not merely 15 scalar unknowns. Balancing fixed colored supports has a rational LP/Farkas formulation; no seven compatible trades were found. |
| [6](notes/unrestricted_sprint_piece6.md) | Finite endpoint uniformity uses an extremal average-share inequality and rigid joint entropy to remove mixtures. A small local matching control shows that local projection counts are consistent. Seven parity decoder marginals agree on overlaps but cannot glue globally. A declared six-variable all-integer-parameter screen passes; it is not every substitution. Small normalized conditional entropy does not imply nearly certain prediction with growing alphabets. |
| [7](notes/unrestricted_sprint_piece7.md) | The stability bridge bounds full common-component information, but does not force such information to exist. Noise padding defeats total-variation uniformity expectations. A common fresh secret across conditional completion bases is a valid closed coupling. Its one-base Shannon profile is exact; the then-unresolved two-base model is resolved in piece 8. A 192-row operator control defeats a global commuting-factor shortcut under weaker premises. |
| [8](notes/unrestricted_sprint_piece8.md) | The saved two-base exact point passes 159,744 elemental CMIs and all stated marginals, independence and completion constraints, before its non-Shannon rejection. Secret-transport loop orbits equal private components; transitivity alone does not control approximate invariants. Cut-flow consequences of the bridge are finite absolute-bit statements, not a normalized gap. An F3 twist has the same entropy signature but different named completion law. |
| [9](notes/unrestricted_sprint_piece9.md) | Ten certified independent source blocks prove auxiliary-information contraction for every tensor power; spectral gap 1/7 is a different statement about the fourteen-base mixture. F17, F101 and the old 13/8 controls have checked correlation ratios unlike the forced endpoint. Those comparisons are diagnostics, not a proof of universal r<=D or J<=D. |
| [10](notes/unrestricted_sprint_piece10.md) | The 33-bit nonlinear S,U,V,T core has total entropy 117 and connected UV support with 16-bit mutual information, invalidating a deterministic-common-part shortcut. Independent-noise padding is classified by truncated rank and cannot repair the tested correlation ratios. A seven-label joint-copy relaxation passes all 3,360 declared atomic conditioned ZY rows; a quotient/lift excludes the endpoint only for linear sources. |
| [11](notes/unrestricted_sprint_piece11.md) | The auxiliary J<=D target is false locally even though Q survives. A valid sufficient-statistic Shannon lemma is universal, but availability of its low-budget statistic is not. The alternate core needs 49 rather than 33 statistic bits, and admits a separately certified tensorized UV ribbon. All 17^5 local four-group substitutions survive the known four-variable inequalities; the specified MEM barrier likewise supplies no exclusion. The small S3/S4 coset scan has no full-premise instances, so is vacuous evidence for Q. |
| [12](notes/unrestricted_sprint_piece12.md) | Source coding gives almost-entropic independent residual availability, while direct-sum/truncation proves its residual-only Shannon barrier (860,175 checked rows). Actual cyclic schemes distinguish short-statistic and strong-ribbon proposals. The old source estimate Delta<=(k-1)L/2+I(U;V)/k saturates at the endpoint for k=4. A weighted de Bruijn decoder scaffold is sufficient if every private projection is balanced, but no successful coloring or weights were constructed. |
| [13](notes/unrestricted_sprint_piece13.md) | Product-block UV laws with an exact common label satisfy Q; such labels need not exist generally. Endpoint common-label entropy is bounded by 9/33 rather than the full 16/33 UV correlation. Stationary actual source controls make a generic leakage improvement impossible. Monodromy/parity exclusions depend on their stated decoder interpretation and coprimality assumptions. |
| [14](notes/unrestricted_sprint_piece14.md) | Among 48 normalized three-secret/four-symbol fibers there are two relabeling types: 12 extend to a four-secret orthogonal array and 36 do not. Both types were allowed in the failed core search. The 3,888 cyclic-development joins fail ST rectangles; their uniform-law defects are 1 or 1/3 bit, and duplicate SUV rows with different W prevent support-level completion even after positive reweighting. Removing rows changes the problem. |
| [15](notes/unrestricted_sprint_piece15.md) | All six actual-law/symbolic checks validate the corrected component and completion-error identities. The stronger defect bound holds for linear sources; coefficient one is sharp in all-law linear controls with shared noise, not a claim of connected-component sharpness. Tensorization does not remove independence costs. No uniform completion-error penalty or repair theorem was proved. |

The family stream also retains the exact optimality of its fixed ten-position
Shannon relaxation, corruption/boundary controls, earlier valid but superseded
constructions, unsuccessful coefficient/context scans, and numerical larger-path
experiments with no retained stronger exact result. They support the scoped
barriers in F9, not global barriers to other inequalities or constructions.

Every Sprint 1–15 checkpoint is indexed in F4–F9 above; its detailed proofs,
checkers, saved certificates, counterexamples and numerical failures remain
under `notes/` and `research_sprint1/` through `research_sprint15/`.
The family stream is indexed in F2–F3 and the final rows of F9. The complete
[second handoff](notes/consolidator_handoff_from_second_chat.md) supplies the
original 38-location inventory. [SOURCES.md](SOURCES.md) preserves attribution;
[RESEARCH_LOG.md](RESEARCH_LOG.md) preserves chronology.

Superseded statements to avoid: older notes' 'paper unchanged' refers to their
own checkpoint; (6,9)'s cost-2 construction is valid but superseded by 7/4;
the old interval [7/4,2] for (5,8) is now exact 7/4; early numerical coupled
and refresh failures were later replaced by exact feasible points. None of
these changes licenses treating the exact points as probability distributions.

The distinctions used throughout are arbitrary finite schemes, linear schemes,
the precisely defined homomorphic class, almost-entropic profiles, and specified
Shannon/other relaxations. Actual local probability laws form a separate object
from complete seven-participant schemes. All verification is AI-assisted,
including separate implementations and adversarial reviews; it is not human
peer review. No push, publication, submission or external contact is part of
this consolidation.

## Keeping this file current

When adding a finding, update its status, exact scope, proof/artifact links,
verification evidence and paper location, then reconsider its rank. Move a
resolved question into findings and record what remains unresolved. Preserve
failed lemmas and bounded-search scope to prevent accidental reuse. Record
chronology in the log, not in the manuscript; use the integration audit for
editorial decisions. The saved audit distinguishes checks rerun for this
revision from historical verification reported in checkpoint notes.
