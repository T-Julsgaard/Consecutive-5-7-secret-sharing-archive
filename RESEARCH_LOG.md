# Research log

## Family expansion: stronger j=3 bounds, 20 October 2026

The six-person extension coefficient scan and 90 reflection-distinct source
contexts remained at 50/33. Changed the access family to j=3 and checked its
literal recovery rule. Plain Shannon models already give much stronger
bounds. Six exact primal/dual certificates and a separately implemented
standard-library verifier now establish c(k,k+3)>=7/4 for k>=5,
>=37/20 for k>=7, and c(9,12)>=89/48.

The all-size argument conditions outside ten consecutive participants.
An exact weighted inequality with coefficients (7,1,6,2,4,4,2,6,1,7)
has right side 74H(S), and the coefficient sum is 40. The external gap
n-9>=3 ensures the same contracted access rule at every n>=12. Four small
cyclic certificates cover n=8,...,11; an additional n=12 certificate gives
the slightly stronger individual value. All 299,842 elemental witness
rows and six corruption controls pass. Literal transfer checks cover
19,456 coalitions and reject the two invalid boundary sizes.

Standard F17 star-cover/code-dual controls independently reproduce the prior
values c(4,7)=3/2 and c(5,8)<=2, checking every coalition. Together with the
prior ell(k,k+3)=5/3, the new theorem determines the comparison's direction
for all k>=3: circle cheaper at k=3,4, more expensive from k=5 onward.

Larger path LPs at eleven and twelve positions returned the same numerical
37/20 constant and are not used as exact evidence. The exploratory run
was interrupted without a completed thirteen-position result. Publication
regeneration is capped at twelve participants and sixty solver seconds;
it exports only after the separate exact checker passes. No paid or external
compute. The raw approximate-error expansion is left exploratory and is
not promoted to a theorem. Details: notes/three_gap_family.md. Main c(5,7)
bounds unchanged; no exact new cyclic optimum or nonlinear construction.

## Second-chat result: a family theorem, 20 October 2026

Oriented from the recent conversation in "#1 Cyclic secret sharing", current
REPORT, manuscript, and pieces 10--15. The prior substantial results are the
8/5 construction, linear/homomorphic optima, and 50/33 universal lower bound.
Recent nonlinear sprints did not improve either endpoint. Selected a change
in scope with a concrete success criterion: extend a main theorem to a family.

A cyclic atom/MDS quotient LP reproduced, rather than improved, the 13/8
upper bound for n=9. Plain Shannon models stayed at 3/2 for n=5,...,11.
The conditional extension on moving source tuples gave 50/33 for n=8,...,12.
This was treated as a lead, not an all-size proof.

The decisive reduction is to the six-participant structure with minimal
sets R minus {i,i+1}, 0<=i<5. A new exact 31-term certificate proves
25(H0+H5)+8(H2+H3)>=100H(S). Reflection averaging is on the AE entropy
profile; auxiliary labels retain the entire original tuple. The certificate
uses the same source-valid quantitative extension as the existing paper.
Separate standard-library checking verifies its full rational identity,
all 1,800 elemental witness rows, and three rejected mutations.

For every j>=2,k>=2j+1, conditioning outside positions
0,1,j,j+1,2j,2j+1 gives exactly this six-participant structure. The gap proof
is uniform in both parameters. Applying the weighted lemma conditionally
and averaging avoids falsely interchanging a maximum and an expectation.
This proves c(k,k+j)>=50/33. Its useful new ranges include every (k,k+2)
with k>=5 and every (k,k+3) with k>=7. The former strictly exceeds the
prior line value 3/2 throughout the family, resolving that qualitative
question from the 2025 paper. Higher j already have stronger prior bounds.

Independent access checks cover 152 parameter pairs and 9,728 coalitions,
detect all 19 excluded-boundary controls, and check 64 conditioned coalitions
in the actual F17 scheme (weighted entropy sides 528>=500). Eight core
regressions also pass. No numerical improvement for c(5,7), no nonlinear
construction, and no exact unrestricted optimum are claimed. Proof, source
comparison, failed construction attempt, and commands: notes/family_lower_bound.md.

## 2026-10-19: problem audit and explicit baseline

Hypothesis: the dual of the original access structure is complement(C7).
Result: independently enumerating all subsets from cyclic runs, complements
of adjacent pairs, and dual graph edges agrees for all 128 sets. The maximal
unauthorized coalitions of the original structure are the complements of the
14 nonconsecutive pairs.

Hypothesis: the asserted 13/8 upper bound comes from a fractional ideal graph
cover. Result: rotations of K_(2,3) with weight 1/8 and K_(1,1,2) with weight 1/4
cover every graph edge once and have vertex load 13/8. An explicit 21-block
MDS realization over F_23 and its code dual both pass the separate verifier.

Hypothesis: another complete multipartite cover improves the upper bound.
Result: exhaustive exact enumeration and a matching edge-orbit dual prove
optimum 13/8 in that restricted family. Next step: allow nonideal asymmetric or
partially reconstructing graph pieces.

Runtime note: the installed WindowsApps Python launcher was inaccessible in
the sandbox. The bundled Python 3.12 interpreter works. SciPy 1.18.1 and
SymPy 1.14.0 were downloaded into ignored .deps for bounded optimization;
baseline verification has no dependence on them. No paid compute is used.

Usage policy: user clarified that sleep begins at 10% remaining (90% consumed)
in the five-hour window. Check usage periodically and checkpoint before the
cutoff; schedule resumption at the reported reset time. Do not publish.

## Exact method barriers

The Shannon optimum 3/2 and one-dimensional symmetric optimal face now have
independently checked rational primal/dual certificates. At an attained 3/2
endpoint all triples of shares must be independent, by saturation of averaged
subadditivity. This does not exclude an approaching family.

Hypothesis: a larger four-variable non-Shannon library cuts the point.
Result: the 276,376,329-entry conditioned/overlapping Ingleton scan, independently
reproduced, plus the primary four-variable cone theorem, proves ALL homogeneous
four-variable entropy inequalities pass. The detailed proof and the careful
closure audit for a specific 2026 five-variable MEM family are in the notes.

Hypothesis: one aggregate conditional-copy extension improves the lower bound.
Result: all 523 nonempty disjoint (C,K) orbits admit exact extensions of the SAME
point h43=23/4. Independent integer checks verify all 9-variable Shannon and
copy constraints plus complete coverage. Joint auxiliary entropies remain a
different route. The first rational export had a failed exact check; tighter
tolerances and re-solving repaired it. Floating feasibility was never the
final certificate. Both flexible-face and fixed-point witnesses are preserved.

The prior linear 8/5 bound from Gamma_93 is reproduced by a common-information
LP with a separately reconstructed 57-term exact dual. It is not a lower bound
for arbitrary schemes on the original structure.

The 13/8 cover dual extends to the standard additive (lambda,omega) objective
for all perfect ideal blocks. Independent enumeration checks 4012 multipartite
and 127 singleton-ORpieces, and the classical pair-profile lemma handles larger
minimal sets and nonlinear ideal blocks. Partial block-secret leakage and
arbitrary correlated compositions remain outside this method barrier.

Six specified published nonideal pieces over F_101 and bounded coordinate-ascent
searches over F_2/F_3 found no improvement; see track notes for exact scopes.
The conjectural cyclic weighted linear-rank inequality remains unproved.
An attempted baseline compression used a false all-pair-rank 26 guess:
distance 2 rank is 25. The corrected narrow rigidity proof uses distance 3 rank 26.

Restart heartbeat created: resume-cyclic-secret-sharing-research-after-usage-reset,
at 05:24 Europe/Copenhagen following the reported 05:23:31 reset on 2026-10-19.
Subsequent runs must check usage and update the heartbeat to the next actual
reset. Stay quiet if unchanged. Continue research at the new frontier.

Final extension checkpoint: all 435 disjoint ordered AK pair orbits with
left-group cardinality at least two admit
independently checked exact extensions of the same 3/2 point. The stronger
pair formulation includes every subset equality; overlapping or joint AK
extensions remain outside this result. The seeded two-copy experiment
(seed 20261019) completed 154 cases in 180.3 seconds, all numerically feasible.
It has no exact extension certificates and is exploratory evidence only.

## Final equality-rigidity checkpoint

All 152 joint singleton-pair-copy cases were numerically feasible at 3/2
(125.5 seconds); no exact witness extraction was performed. Ideal-decomposition
equality is now classified by a separately reviewed exact certificate: exactly
14 labeled tight pieces, two rotation types, no forbidden-pair coverage.
The edge equations have a rational left inverse and force normalized aggregate
weights 1/4 and 1/8. See notes/optimal_cover_review.md. These are restricted-model
results and do not close the unrestricted interval.

## Second session after the 05:23 usage reset

Hypothesis: the baseline might improve through simultaneously quotienting its
source and compressing participant shares, even though neither operation alone
works. Result: impossible for one fixed baseline copy with its secret subspace
preserved. The seven relevant fivefold adjacent-share-sum intersections all
have dimension zero. A rank-budget argument using the prior 8/5 linear bound
reduces any putative improvement to exactly one lost share coordinate, which
privacy and the earlier local projection-span certificate then exclude.
Generator, exact independent checker, and proof are in baseline_round2/ and
notes/baseline_round2.md. Multiple-copy mixing and new arrangements remain open.

## Improved upper bound and exact linear optimum

The rigid 8/5 graph endpoint suggested quotienting fourteen atom generators by
one full-support relation. The lifted annihilator spaces have dimensions 8,
adjacent intersection 3 and nonadjacent intersection 5. Compatible local maps
agree on adjacent intersections; a cycle-flow argument proves surjectivity
of every nonadjacent difference map. Five generic lifts give a perfect 8/5
scheme over F_101, and an independent deterministic component/Vandermonde
formula gives one over F_17. Both graph schemes and their explicit original
cyclic duals pass all 128 exact checks, including a third independently coded
full-pivot verifier and independently defined access structures.

Therefore the unrestricted upper bound improves 13/8 to 8/5 and the linear
complexity is exactly 8/5. The original F_17 matrix has secret dimension 5,
randomness 38 and share dimension 8. No unrestricted lower bound above 3/2 is
claimed. Read REPORT.md and notes/eight_fifths.md before restarting searches.

This construction refutes the former weighted rank conjecture with integer
score +7: a1=0,a2=a3=35,cost 56. Its matrices are the preserved counterexample.
The previous small-field searches were limited, not evidence of a theorem.
The tensor compression sufficient-family experiment found twelve source
patterns but no candidates: every pattern was pruned by a vanishing required
evaluation. This is not a general multiple-copy impossibility result.

## Third session: the unrestricted endpoint without symmetry

Hypothesis: the symmetric 3/2 entropy face may hide asymmetric endpoint
freedom. Result: 34 full 127-coordinate LP certificates prove that all
participant entropies are fixed except seven exceptional four-sets. Their
deficits z_i from 6 satisfy precisely z_i>=0 and z_i+z_(i+1)<=1/2, in the
order [43,45,53,85,86,90,106]. This is a seven-dimensional polytope with
30 vertices: scaled independent sets of C7 and the all-1/4 point.
An independent standard-library checker reconstructs authorization and all
source inequalities, verifies primal/dual certificates, enumerates every
vertex and checks the full projected system. A separate agent reviewed
the proof and checker. This is a relaxation/attainment structure theorem,
not a stronger uniform lower bound or a finite scheme.

## Nonlinear finite nonattainment at 3/2

The full endpoint face yields two exact Double Markov premises for
E={1,2,4}, X=X0, Y=X5, Z=X6. The prior conditional common-part lemma supplies
U containing E and determined by (E,X) and (E,Y). Five Shannon CMIs and
the resulting Markov equality force h(90)-h(86)>=1/2. Seven rotations sum
to a contradiction. An exact six-term Farkas certificate was extracted,
then independently checked with a separately implemented closure system.
A stronger symbolic audit treats all seven exceptional entropies as separate
symbols and cancels the auxiliaries one at a time, so no entropy symmetry or
simultaneous auxiliary assumption is needed. See notes/endpoint_nonattainment.md.

Result: no finite perfect scheme attains ratio 3/2. This is not a uniform
lower bound above 3/2; an approaching sequence remains possible. The limiting
validity of this common-part argument is unresolved. Exact endpoint code,
group and quasigroup construction searches are now retired as impossible.
Earlier support/color reductions and narrower quasi-uniform obstructions
remain preserved, including a local counterexample to forced marginal
uniformity. A direct exhaustive scan of conditional Ingleton consequences
with endpoint-identically-zero Double Markov premises did not refine the
symmetric endpoint interval; its precise scope is recorded in
endpoint_round3/conditional_ingleton.json.

The overlapping AK track completed all 1,937 new directed flat-pair orbits.
Together with existing disjoint cases and independently checked modular and
singleton constructions, this certifies the full one-step AK property over
all 48,400 ordered flat pairs. The same point has a full fifteen-variable
cyclic seven-AK extension, 112 exact iterated designs, and the explicitly
limited fourteen-auxiliary local model. No uniform lower-bound improvement
was found. This supplies a concrete nonentropic one-step-AK-compliant point;
its almost-entropic status remains open.

Usage checkpoint: the five-hour reset is 2026-10-19 19:20:55 Europe/Copenhagen.
The resumption heartbeat is scheduled for 19:22 and records the new
nonattainment theorem, the unchanged infimum bounds, and retired searches.

## Illustrated manuscript and authorized GitHub delivery

At the author's request, the verified results were written as a 12-page paper
matching the supplied earlier paper's Times New Roman typography and single-column
formatting. Three vector figures explain the access structure and bounds,
fourteen-atom construction, and cyclic entropy contradiction. The manuscript
contains complete arguments, exact-certificate details, references and an explicit
AI assistance disclosure. Two separate AI-assisted mathematical reviews and
visual page checks were completed; no human peer review is claimed.

Editable sources, figure sources, proof programs and certificates accompany
the PDF and ZIP snapshot in output/pdf/. The author explicitly authorized
creating a GitHub repository and uploading the finished paper. This supersedes
the earlier no-push restriction for this delivery; it does not authorize
automatic pushing of subsequent research. The repository is private by default.


## 19 October 2026: uniform unrestricted gap, 50/33

The new mission exposed a missing recent primary bridge: Matveev--Romashchenko
2026 Corollary G makes Double Markov closure-valid with spectators, and
Csirmaz 2026 Construction 2 supplies explicit quantitative auxiliaries.
Initializing the underlying copy construction with E rather than a constant
preserves the common conditioning tuple, reducing the initial mutual
information from 5 to 1/2 at the endpoint. An exact chain-rule refinement
gives r_i<=D+q_i, improving the source proof's looser estimate. Averaging
then gives r+lambda*e <= [1+lambda*(k-1)/2]D + I(x;y|E)/k.

For k=4, lambda=1, an exact 24-term certificate proves the uniform lower bound
50/33, including arbitrary nonlinear perfect schemes. A standalone checker,
a distinct local-time-chain certificate and a third raw-symbol expansion
verify exact arithmetic. The conditional construction, overlapping aggregate
labels, spectator retention and original-only symmetry were independently
reviewed against the primary source. No human peer review is claimed.

This achieves the requested intermediate strict-gap objective. It does not
prove 8/5 unrestricted optimality. See notes/universal_gap.md and the round-4
track notes for exact proofs, source priority, finite scope and next steps.
The manuscript is being updated solely because a stronger theorem has been
established. No subsequent research changes are authorized for pushing.

Checkpoint: larger joint time chains and rotated auxiliary pairs retained
50/33. A separate direct-original CI certificate gives 8/5 for the CI
relaxation; the homomorphic/nonabelian normal-subgroup consequence is recorded
in notes/robust_nonlinear_round4.md for next-round parent scrutiny, without
promoting the unrestricted bound. Usage resumption scheduled 21:02 Copenhagen
after the actual expected 21:00:21 reset. The revised 16-page PDF and source
archive pass production/proof checks. All research remains local.


## Round 5 resumption: broader class optimum and exact method barriers

Read REPORT/OBJECTIVE/logs and verified clean Git state at17272ca. The actual
five-hour allowance had reset. Independently reran both50/33 arithmetic
checks and the direct-original CI8/5 certificate. The unrestricted interval
remains50/33 to8/5; no nonlinear construction or stronger numerical bound
was found in this round.

The homomorphic/normal-subgroup optimum8/5 now has a complete parent-audited
proof in notes/homomorphic_optimum.md, including the broader1-CI scope and
explicit prior attribution. No nonlinear duality is used.

New exact source entropy recurrences retain all32 individual contexts in
M55. An independently checked full joint six-stage stationary witness proves
that this fixed-target Shannon-chain relaxation cannot improve50/33 for
ANY chain length. A separate exact decomposition writes the selected witness
as28/33 of the old endpoint plus5/33 of the actual symmetrized F17 entropy
profile. Its auxiliary is equivalent toE22. Thus all homogeneous grouped
four-variable inequalities still pass, and seven simultaneously rotated
literalE auxiliaries satisfy every15-variable Shannon inequality and all
seven sharp k4/lambda1 bounds. Parent check reconstructs exact ranks and
checks860,160 elemental CMIs; this is a method barrier, not a scheme.

Bounded searches included5,551 low-defect aggregate triples,4,997 exact-DM
zero-defect classes (numerical feasible outcomes only), exact parameter
families and copy extensions at both the selected and nontrivial time-chain
auxiliary profiles. Complete scope and proof/evidence distinctions are in
the round5 notes. Varying-target source recurrences were independently
derived and verified; the documented target sequences did not improve.

A promising finite-alphabet spectral argument was correctly identified as
a prior Bogdanov--Guo--Komargodski2020 consequence, not promoted as new.
The narrower A4^m secret4/share>=12 obstruction was independently audited,
with an exact sharp two-participant example. A tempting S4 extension was
rejected by the transitiveC4 counterexample; the false premise is preserved.

The manuscript now has17 pages, adding the homomorphic theorem and exact
method barrier with proofs and source attribution; the unrestricted claim
is unchanged. All17 current Poppler page renders were visually reviewed.
All changes remain local, with no publication or external messages.

## Round 6: full-S4-power obstruction and joint entropy separation

Resumed from 88d3fc3 after reading the objective, reports and current usage.
The unrestricted interval remains50/33 to8/5. The linear and homomorphic
optima remain exactly8/5; no claimed solution of arbitrary schemes.

The main new restricted theorem excludes EVERY uniform-coset scheme on
the full ambient groupS4^m with secret sizefour and all shares smaller
than twelve, for allm and allindex-four secret subgroups. Arbitrarily
entangled participant subgroups are covered; proper ambient subgroups,
larger secrets and nongroup schemes are outside the theorem.

The decisive step was an unsymmetrized53-term Shannon certificate:
2H(X_i)+H(X_(i+2))+H(X_(i+4))>=6H(S). Two separate symbolic implementations
verify the exactsum and allrotations, without numerical tolerances or
entropy-variable residue. It also gives the universal alphabet tradeoff
min(q_i)*max(q_i)>=s^3. Hence secretfour/maxsharenine forces allshares
eight/nine. In fullS4 powers these are the only remaining low subgroup
indices. Their Goursat classification and explicitGF4 parity-information
replacement contradict the proved linear optimum in the normal-secret
case. The point-secret argument handles every nonnormalindex-four secret.
Full proof and third review are in normal_S4_obstruction_round6.md and
robust_normal_S4_review_round6.md. Priority remains unestablished.

The earlier normal-secret investigation had isolated a difficult twisted
D8-character share. Its tempting local representation does fail, and the
counterexample remains recorded. The final Shannon step excludes its small
index directly; no failed representation is used as a nonexistence proof.
Furtherpoint/refinement simulations are preserved as intermediate history.

Entropy progress: all six joint-stage auxiliaries expose166 exact-DM
aggregate demands needing a nonliteral common part. One substitution gives
an ordinary conditionedZY violation of−1/33, independently expanded into
eleven entropy coordinates. Thus the prior stationary Shannon witness is
notAE, while its exact Shannon-relaxation barrier theorem remains valid.
Adding24 distinctvalidZY rows and reoptimizing still gives50/33. An
independent checker verifies allShannon/source rows, all24ZY rows and all
1,520,640 conditioned atomicZY substitutions. A complete groupedMatús
family test within its four stated conditioner contexts also findsno cut.
The sole remaining exact-DM demand led to a recursive robust extension
withk16. Its new13-variable rational primal independently passes159,757
Shannon rows and every source/extension identity, still at50/33. Numerical
fixed-profile commonpart minima are discovery records without a separately
verified optimality dual, not universal results.

Separately retained unreduced copies plusAK reductions are exactly feasible
for fullsource-symmetric fourstages and an eightcopy/final-only model.
Fivefullstages timedout:unknown. Copying the entire outside-M block adds
a valid independent copiedsecret and exchangestructure; its12-variable
AK-coupled model is also exactly feasible. Originala cannot be exchanged
with a fresh copy while keeping either outside spectatorb orS: their
conditional mutual informations differ by at leastone secretunit.

Independent core50/33 and original-CI8/5 checks were rerun successfully.
All CPU was local and bounded; no paidcompute, remote publication orpush.
The PDF was not edited this round. Next production pass should integrate
the restricted theorem only after preserving its exact scope and qualified
priority. Future research should target proper ambient subgroups/larger
secret alphabets or genuinely stronger joint entropy extensions, avoiding
the completed finite scans recorded in the round6 notes.

Checkpoint: all eight core tests pass, and a fresh three-stage run after
extending the model builder reproduces50/33 with an independently checked
53-term exact dual. The separate50/33 universal certificate, original
CI8/5 certificate, subgroup/port checks and recursive-model exact checker
also pass. Local S4 theorem commit:1103bb6. Automatic resumption is now
scheduled20October2026 at02:03Europe/Copenhagen, after the account's actual
expected02:01:09 reset. Check actual usage again before resumed research.

Final checkpoint addendum: the weighted tradeoff also excludes fullA5^m
with secretfive/allshares<15. All indices would have to be12; Goursat
forces single-coordinateC5 observations, incompatible with simultaneous
two-share privacy and full recovery. A third mathematical audit and the
root's rerun of the exact59-subgroup checker both pass. Proof and precise
scope: notes/A5_obstruction_candidate_round6.md, now marked verified despite
its historical filename. The latest usage check jumped from86% to91%;
substantive work stopped immediately, and only verification/checkpointing
of already completed work continued. Both new group results leave the
unrestricted interval unchanged. The next run should preserve these family
exclusions rather than repeating their searches.

## Focused unrestricted sprint, piece 1: 19 October 2026

The user explicitly lifted the old90% cutoff for this focused sprint,
authorized remaining allowance plus credits, and asked for bounded pieces
with a report after the first. Created stable/verified-frontier-2026-10-19
at8871149 and switched to research/unrestricted-optimum-sprint. The reset
heartbeat is paused so it cannot silently start another piece between
reports. No push or PDF/manuscript edits.

Reviewed the exact frontier, source lemmas, unsuccessful batches and method
barriers. The planned multi-orientation chain review exposed a stronger
valid premise: individual coordinate tightening of conditionally IID
sources yields exchangeable reduced copies and genuinely nested cumulative
auxiliaries, preserving all original spectators. The proof was independently
audited against the primary Lemma5 and AE limits.

Built the full orbit-compressed Shannon system on original subsets and
source counts. The eight-copy exact primal/dual remains50/33, with identical
terminal layers for all256originalcontexts. Independent verification proves
the new stronger Shannon relaxation's optimum50/33 for every horizon>=3.
The four-copy numerical primal rounded badly and is explicitly exact:false;
it is not used in any theorem.

Non-Shannon separation of new individual-copy profiles gave27ZY cuts,
then one Matús(i) cut effectively four-variable under symmetry, then one
Matús(iii) cut with distinct-copy joint terms. Each intermediate violation
was checked exactly. Three reoptimizations still give50/33. Final certificate
exchangeable_8_joint_matus5.json independently passes26,661 orbit rows and
the rational primal/dual identity. No new uniform lower bound follows.

A separate symbolic identity quantitatively characterizes equality losses
at50/33. Critically checking observedzeroCMIs against earlier exactwitnesses
shows several are not universally forced; no unsupported zero-premise
contradiction was promoted.

The nonlinear track checks the actualF17 encoder and proves all-blocklength
limits for local zero-error compression, source reweighting retaining raw
privacy, and isolated secret repacking. Simultaneous support/encoder
redesign escapes these premises; no below8/5 construction was found.

The piece ends with the unrestricted interval unchanged. Useful next work
must address the whole entropy face with genuinely stronger constraints
or coupled different copy bases, or a new nonlinear joint support. It must
not merely lengthen the certified single-base Shannon model. Full scope
and reproduction: notes/unrestricted_sprint_piece1.md.

## Focused unrestricted sprint, piece 2: 19–20 October 2026

Continued on the user's instruction, using credits beyond the earlier
cutoff. Reviewed piece-1 certified barriers and preserved the stable
manuscript branch. No push or manuscript edit.

Exact elimination of the initial-source positive dual equations has rank
17 and forces the full original 50/33 endpoint profile. Derived fourth-
stage directional leakage equality, conditional additivity of four copies,
and cross-orientation conditional independence with quantitative stability.
Independent rational and symbolic checks pass. No contradiction follows.

Simultaneous independently sampled/tightened source families are valid,
but cross-family conditioned copy recurrences are false: exact F17 and
dihedral counterexamples, plus a rational-noise counterexample reversing
the sign, reject both one-sided shortcuts. A separate model audit found
no flaw in the weaker justified coupled-source system.

Tested orientations 0 and 3, whose forced base-overlap CMI is 1/33, using
three copies per family: 3,530 variables, 55,870 distinct inequalities.
The global 90-second and fixed-face 60-second simplex runs timed out.
Two fixed-face interior-point variants returned approximate candidates,
but neither rational reconstruction passed exact feasibility. The saved
final candidate's first independent negative row is -1/162652748955730.
This is not a certificate of infeasibility or a proven method barrier.
An actual F17 extension passes the independent full-profile checker at
8/5 (30,984 Shannon rows plus functionality and copy equations).

Formulated four secret-dependent affine supports in (F3^2)^7 as a precise
nonlinear target: equal private projections and disjoint authorized
projections would yield log(9)/log(4)<8/5. No candidate or exhaustive
search is claimed. The exact all-128-coalition checker passes a known
valid F17 restriction and rejects deliberate support collisions. A
common-inner-linear/nonlinear-outer-code shortcut cannot improve 8/5;
this triage argument does not exclude differing affine directions.

The bounds remain unchanged. Preserve the whole-face relations and
counterexamples. The next substantive step is exact resolution of the
coupled endpoint or a stronger valid information consequence, rather
than more single-base Shannon layers. Full checkpoint:
notes/unrestricted_sprint_piece2.md. Stop between pieces as requested;
the reset heartbeat stays paused.

## Focused endpoint sprint, piece 3

User requested one bounded piece resolving the coupled endpoint, exact
verification, diagnosis of prior numerical failures, and precise infimum
scope. Continued on the research branch; stable manuscript preserved.

Independent diagnosis finds the old candidate satisfies all 248 exported
endpoint equations exactly. Its 2,711 failed labelled rows are residuals
in Shannon/copy/information constraints, largest about1.85e-12. Merely
adding endpoint equations does not explain or fix the saved point.

Reformulated the same necessary system with variables33H, integer
constants, explicit source equations and face equations. Bounded
interior-point solving still did not produce independently roundable
coordinates. A common-grid integer rounding heuristic returned no point;
no exact exclusion is claimed from that solver result.

New coherent exact reconstruction selects nearly active rows and solves
them by sparse Fraction elimination, then checks every selected and
unselected constraint exactly. Three-copy selected rank3530 and four-copy
rank5633 give unique rational candidates. Both pass independently
implemented full-profile audits. Three-copy:4096coordinates,59656elemental
Shannon rows,72information rows. Four-copy:6400coordinates,97544Shannon,
170information rows,256copy equations,184individual dual zeros and20cross
CIs; includesJ4=0 and four-copy conditional additivity. All checks pass.
Additional genuinely cross-familyZY screen600substitutions per witness
also passes; it is not exhaustive over information inequalities.

This demonstrates finite-relaxation consistency and a precise limitation
of the tested constraints, not almost-entropic or scheme existence. No
endpoint nonattainment or improved bound is claimed. The compactness
audit explains why a future exact contradiction in a necessary closed
finite system, with all coordinates<=7h, would also exclude approaching
sequences. The present feasible systems cannot do that.

Recommend a next bounded pivot to the affine-support target rather than
continued numerical tuning of these same models. Additional entropy work
needs an absent mathematical ingredient. No manuscript edits or pushes.
Full checkpoint:notes/unrestricted_sprint_piece3.md. Stop here as requested.

## Nonlinear affine-support sprint, piece 4: 19 October 2026

User authorized the recommended nonlinear pivot as another bounded piece.
Read target, exact verifier, fixed-encoder barriers and endpoint checkpoint.
Planned a structured conditional-rank model rather than random subspaces.
Before launching it, independent derivations found an exact obstruction:
four uniform affine secret supports force averaged conditional coalition
entropies into(1/4)Z in base3. Perfectness decomposes h=r+t*w. The Boolean
access indicator contributes only−1,0,+1 to every elemental CMI. Negative
coefficients force their grid slack to be>=3/2 since log_3(4)>5/4; raising
the formal secret weight to3/2 preserves all Shannon rows. With singleton
cap2, the existing weighted53-term pure-Shannon certificate yields8>=9.

Thus the entire proposed four-secret/F3^2 target is impossible, not just
a searched subfamily. Rank MILP was not launched. This does not require
common affine directions, Ingleton, symmetry or equal full source ranks.
The argument extends to conditional entropy grids without representability.
An actual-alphabet corollary excludes four-secret uniform affine supports
over any common finite field below8/5: weighted Shannon forces alphabet
sizes8/9; all8 is excluded by50/33, all9 reduces toF3. This is not a
block-length-uniform rate theorem.

Independent proof audit and root reruns pass all1800elemental coefficient
cases, exact power brackets,53-term weighted expansion and all7rotations.
An auxiliary enumeration checks402local disjoint fiber configurations,
preserving a counterexample to an overstrong common-parity-check assertion.
A secondary two-secret linearization argument rejects scalar-field-share
affine proposals; it gives no comparable vector-share rate obstruction.

Bounded literature checks reviewed the 2013 polymatroid compatibility
framework, Abbe–Spirkl's integral-entropy/almost-affine-code context and
Csirmaz's distinction of entropic/AE/polymatroid complexities. No historical
priority established. Stable paper unchanged, no pushes or new upper/lower
bound. Main gap remains50/33to8/5. Four-secret searches must escape the
conditional entropy grid;16-secret/F3^4 scaling is not excluded by this
particular test but has no feasibility evidence. Full checkpoint:
notes/unrestricted_sprint_piece4.md. Stop after this bounded piece.

## Focused main-gap piece5:20October2026

User explicitly prioritized determining the exact unrestricted optimum,
with both universal and nonlinear directions, rigorous verification,
preserved stable paper, and reports after focused pieces. Reviewed all
previous certified barriers before choosing a sequential adaptive base
construction and nonuniform probability trades.

Adaptive proof independently audited: firstVfamily overM0=55,a0=64;
laterWfamily over(M1=59,ALLV),target4. LaternoiseH(a1|M1,Vall), laterW
functional enlargedbase, latercopies valid anyretainedVsubset. Earlier
Vcopies stillonlyW0. AEapproximants, boundedsubsequences and postextension
permutationaveraging preserve legitimacy. F17dihedralpositivecontrol
passes and eachadaptive source gains3dimensions overoldM1onlysource.

New4+2model n3321,51289inequalities,514equations. One-thread45secsolve,
then coherentFractionelimination giveexactendpointpoint. MixedatomicZY
screen316416quotientsubstitutions identifies3exactviolations, independently
recomputed. Thatfirstwitness isNOTAE. Adding3cuts andreoptimizing yields
anotherexact50/33point, independentlypassed55050Shannon,144functional,
448copy,81oldinformation,101face and3newZYrows. An independentcomplete
integeraudit accepts475648ordered-type mixedatomicZYrows, including all
disjointoriginal/countconditioners; min0. NotallaggregateZY/allentropy.

One4+4increment n5681,92094inequalities,832equations returnsnumericalpoint,
butexactelimination timesout60sec, lastreportedrank5678. Noexact4+4claim;
rawnumericalpoint and timeoutmetadata preserved. Do not repeat as proof.

Nonlineartrack proves rationalmultisetrepresentation withoutalphabet
enlargement; repeatedrowsmatter. Weighted2of2toy shows a real escape from
uniformdistinctsupport restriction. Directsuminteractiondecomposition
ofsecretlawdifferences has7authorized5,7six and1sevencomponents. Missing
construction:sevencompatibledecodingtrades withnonnegativeglobalgluing.
NoGamma candidate/competitive table orboundimprovement. Theseare tools,
not a mainresult/historicalpriorityclaim. Bothdirections stopatcheckpoint
notes/unrestricted_sprint_piece5.md; paperstable,nopush,heartbeatpaused.

## Focused compatibility piece 6: 20 October 2026

Reviewed the weighted-trade gluing bottleneck and prior barriers. A direct
look at the unique 50/33 face revealed reversible private fibers:
H(all shares|S,U)=0 for all fourteen maximal private U. For a uniform
secret each fiber has exactly one equally weighted row of each secret.
Support components are uniform, common functions of all maximal private
tuples, and conditioning preserves perfect sharing and the uniform secret.

The existing universal bound implies a sum-share bound by independent
dihedral concatenation. At equality, applying it to components forces
conditional average singleton equality. Symmetrizing each component then
forces the same joint entropy 89/11 as the original profile. Therefore
the component label has zero entropy: the full endpoint law is uniform.
Two separate proof audits find this sound, with uniform secret explicit.
The component's sum ratio, rather than its unsymmetrized maximum, is the
quantity to which equality applies. Nonuniform-secret one-time pads show
why the uniform-secret hypothesis must not be dropped.

Finite entropy attainment requires m=t^11, private support t^78 and full
support t^89. Alphabet attainment additionally forces singleton uniformity
and powers b^33, b^50, b^234, b^267. No contradiction follows. Exact
support matchings and the exceptional-four-set conditional relations are
documented. A finite-field local matching control realizes the elementary
local conditions, so that alone is not a productive exclusion route.

An exact parity-marginal control on all 128 binary rows proves seven
locally perfect and overlap-consistent marginals can fail global gluing.
No competitive nonlinear seven-coalition design is found. The endpoint
uniformity theorem is a finite exact statement, not a robust stability
theorem; a normalized-entropy/guessing control demonstrates the missing
dimension-independent implication. No approaching sequence is excluded.

The new universal screen uses Csirmaz arXiv 2607.16773v1 Theorem 11, checked
against the accessible primary text. The publisher returned 429 in the
root check. All integer k are optimized exactly on the adaptive final
witness and an explicit structured six-group pool. All 3,776,382 grouped
cases pass, yielding no separating cut. A separate exact common-part
counterexample and 10,100 arithmetic optimization controls pass. No
conjectural inequality or unconditional Ingleton premise is used.

Root reruns all finite checks and the bounded seven-second exact screen.
No bound improvement, endpoint exclusion, construction, manuscript change
or push. Checkpoint: notes/unrestricted_sprint_piece6.md. Stop after this
focused piece; further work needs global compatibility or a robust
alphabet-independent argument rather than repeated local counts/screens.

## Focused stability and completion piece 7: 20 October 2026

Reviewed all six focused checkpoints and current exact barriers. Chose a
direct conditional-entropy approach to the finite component proof's robust
gap, with an independent global-compatibility track. Found a closed
quantitative implication already latent in the existing certificate:
Hfull is between (89/11)HS-18delta and (89/11)HS+39delta. Exact row
elimination, with the G0<=4delta budget, verifies both slopes. Conditioning
on any exact common private function then bounds its full entropy by
57delta, strengthening the prior singleton-information-only observation.

Lifted the same source/Shannon identity before substituting private
independence. Signed privacy corrections have negative lower-bound total
620/11. After conditioning on arbitrary Z, each private leakage is at
most eta-I(S;Z), eta=max_private_U H(Z|U). This gives the closed inequality
I(X;Z)+18 average_i I(X_i;Z)+21 I(S;Z)<=57delta+(620/11)eta. Independent
proof review checks signs, Z-fixed participant averaging, omitted zero
rows, and almost-entropic contraction. No exact-recovery approximants or
uniform-secret premise are assumed. For extracting a gap from H(Z), the
function-of-all-shares premise is explicit. No extraction theorem yet.

All three conditional inequalities pass every one of the 3,840 literal
aggregates of the final adaptive 4+2 exact profile. Root additionally
tests all 2,048 literal aggregates of the new one-base refresh witness;
all pass. These are fixed-profile tests, not almost-entropic realizations.

New coupling: draw T independent of (S,X), then conditionally sample each
selected missing pair from its original kernel given (T,private base).
Use the SAME T at all bases. Privacy proves each refreshed marginal has
the original full law; at endpoint every completion is deterministic.
Fixed auxiliary counts have bounded normalized entropies, hence a valid
compactness bridge. The one-base 11-variable model has a simple exact
point accepted by a separate full-profile verifier, including 28,160 CMIs,
all marginal/independence/functionality equations and a mutation control.

Two bases {0,2},{0,3}: 5,178 free coordinates, 112,592 distinct Shannon rows.
One-thread dual-simplex 35-second and zero-objective 20-second runs time
out without primals. A 30-second IPM run returns a numerical point; its
rational reconstruction fails I(0;1|mask8144), normalized slack
-16237/9426084009964533824. Root supplies a separate exact rejection
checker. Two-base feasibility is unresolved, and no more runs launched.
Only these calculations use approved local access to the existing SciPy
files, unavailable inside the sandbox. No paid/remote compute.

Endpoint global heat-bath operators on neighboring adjacent pairs commute,
with ranks b^250 and product rank b^233 in ambient b^267. An exact 192-row
S3 x C2^5 control has local product fibers, all private-type erasure recovery
and connectivity, but distant operators do not commute. It refutes only
the reduced-premise global independent-edge inference, not the endpoint.
Independent-noise padding also refutes a necessary total-variation-to-
uniform inference at negligible normalized entropy/alphabet cost. Actual
F17 padded families approach 8/5; near 50/33 remains conditional only.

No stronger bound, endpoint exclusion or construction. Main checkpoint:
notes/unrestricted_sprint_piece7.md. Preserve stable manuscript, commit
locally, stop after this bounded piece; heartbeat remains paused, no push.

## Focused shared-secret compatibility piece 8: 20 October 2026

Continued the recommended two-base/extraction direction. Reused the saved
IPM point; no new numerical optimization or larger model. Coherent integer
active-equation elimination reconstructs an exact rational vertex in about
5.5 seconds: 18,743 selected equations, exact rank 5,178, maximum pivot
width 276, no free parameters, all 112,592 compressed rows pass. Maximum
displacement from the numerical point is approximately 5.88e-11; this is
diagnostic only. Certificate denominator 9006169418590066828061708.

Separate full-profile checker verifies 159,744 CMIs, 13 terminal entropies,
original and refreshed marginals, T independence, contextual completion
and block CI, plus deliberate corruption rejection. Three bridge tests
pass all 8,192 literal aggregates. Thus the specified finite relaxation
cannot exclude the endpoint. Coordinatewise rounding had broken 4,301
compressed rows and missed coupled equalities; the rational point is the
evidence, not numerical feasibility or a denominator guess.

Root performs one bounded 20-second exact non-Shannon challenge, testing
4,211,200 distinct-atomic/conditioner rows modulo first-pair symmetry before
the cap. Saved twenty violations and the minimum tested instance. One
simple row is -2/33. A separate direct Fraction MI checker verifies all
saved rows and rejects corrupted metadata. Hence this exact Shannon point
is NOT almost entropic. No whole-face exclusion or reoptimization follows.
Four-variable original-only method barriers are not contradicted: these
rows involve new refresh auxiliaries.

Analytical track derives a full permutation-coordinate normal form for
finite uniform-secret reversible-private-fiber schemes, including a
converse with explicit reconstruction/coordinate compatibility. Correct
composition is same-target absorption, not commutation. Closed secret
loops have exactly the old private-component orbits; finite endpoint
requires transitive holonomy. Cross-base distinct-secret loops are
derangements. Small genuine threshold controls verify the laws and reject
unsupported path independence. A large-cycle binary OTP has connected
loops but a balanced approximate invariant with eta=2/n, so transitivity
alone gives no uniform quantitative extraction.

The bridge becomes an entropy-expansion requirement on private heat baths:
H(f(X')|X)=H(f(X)|X_U). Binary cuts obey eta_U<=h2(2Q_U), yielding a
necessary exact-endpoint quarter-balanced cut flow >1/4096 for some U,
and >1/57344 for the uniform mixture. The proof retains ABSOLUTE delta;
it does not turn normalized approaching excess into small one-bit-cut
errors. A decisive argument needs macroscopic labels or closed normalized
inequalities, neither supplied here.

Root adds a separate named-kernel audit: F3 two-out-of-two genuine and
twisted completions have identical all 32 subset entropy signatures on
27 rows, but identity on T=S holds with probabilities 1 and 1/3 respectively.
This forbids equating finite entropy-marginal matching with equality of
actual decoder functions, without excluding arbitrary auxiliary methods.

No improved bound or construction. Full checkpoint:
notes/unrestricted_sprint_piece8.md. Stable manuscript unchanged. All new
work uses standard-library bounded local CPU. Stop after local commits;
no push/publication, heartbeat paused between user-directed pieces.

## Focused mixing-mechanism piece 9: 20 October 2026

Tested the recommended hypothesis that full qualitative cyclic decoding
compatibility, authorized-five independence and reversible private fibers
force a bottleneck. First audited the actual F17 construction: it already
has all these properties. Source 43, secret 5, singleton 8, authorized-five 40,
private-five 38, six/full 43. All 128 coalition equations pass. Therefore
an argument using those properties alone must also apply to this genuine
8/5 scheme, which has different numerical entropy ratios from the endpoint.

Two independent modular implementations construct the 14 private kernels,
each dimension 5, and certify joint span 43. A gain-greedy direct-sum grouping
uses 10 bases with dimensions 5,5,5,5,5,5,5,4,3,1. Independent-source chain
rules yield I(Z;X)<=sum_selected I(Z;X|X_U) for ANY auxiliary Z, hence
H(Z)<=10 max_private H(Z|X_U) for deterministic labels. Regrouping all
tensor copies by kernel block keeps the same 10 independent variables,
so the constant is uniform for all block lengths and all coupled labels.
The ten-base private heat bath has auxiliary-information contraction 9/10,
including the revealed chosen index. The mixture over all fourteen bases
has contraction bound 13/14.
Separate adversarial audit checks conditioning signs and SAME-base-across-
blocks proof, rather than assuming arbitrary SDPI tensorization.

Root separately computes the exact uniform 14 private spectrum: all 13-
kernel collections span 43; some 12 span 42 with a nonzero annihilator.
Fourier eigenvalue is preserved-kernel count/14, so lambda2=6/7 and gap 1/7,
also for every shared-update tensor power. Another implementation verifies
all exported kernel bases and extremal character. No numerical eigensolver
or enormous support enumeration. L2 gap and information contraction are
distinct assertions; neither gives dimension-independent worst-case TV
mixing time or a new secret-sharing lower bound.

Polynomial-noise control: append uniform degree-four F17 evaluations at seven
distinct points. Ratio 9/5, source 48, private-five 43, authorized-five 45,
all six/full 48. All qualitative properties persist, but each private coalition
knows all five noise coefficients, giving 17^5 components. Thus the qualitative
premises permit both contraction and exact nonmixing; the numerical face
must be used in any new bottleneck theorem.

Root exact numerical diagnostic for E22,A86,B23,C54,M55: endpoint
D=2/33,J=16/33,r=9/33, while F17/F101 8/5 schemes have D=J=r=2/5 and
the 13/8 baseline has D=J=r=3/8 after dihedral averaging. These are comparisons,
not universal r/D or J/D bounds. The current controls are not approaching
50/33: their base normalized excess is 14/165. No delta-dependent extraction theorem
is refuted. The qualitative bottleneck route stops; next needs a rigorously closed
quantitative correlation/defect relation or a genuinely new construction idea.

No main bound change or manuscript edit. All new checks use the Python standard library and
bounded local CPU, no new LP or paid/remote compute. Main checkpoint:
notes/unrestricted_sprint_piece9.md. Local commits, stop focused piece,
heartbeat paused between reports, no push.

## Focused quantitative local piece 10: 20 October 2026

Investigated the numerical r/D and J/D discrepancy from piece 9. Contracting
E22 leaves U0,V5,T3,W6 and S, with minimal authorized sets UT,VT,UVW. This is
Stinson's 1992 structure #12; its classical maximum complexity
3/2 does not settle the particular full entropy profile. Exact 32-coordinate
extraction gives I(U;V|S,T,E)=0 and private-pair completion. A graph-of-lifts
proof excludes the profile for linear sources only; it adds no global result.

A targeted necessary copy design, joint (U',V') copying (U,V) over (S,T), admits an
exact rational seven-label point with 44 equalities, 679 Shannon rows and 3,360 distinct
atomic ZY rows conditioned on arbitrary remaining labels. Separately rebuilt
Fraction constraints and mutation control pass. Closure justification uses
copies on each conditional E law and bounded extensions/subsequence limits,
not an assumption that arbitrary closed-cone projections are closed. This
relaxation is feasible; actual entropy/scheme existence remains unresolved.

Proved arbitrary finite independent padding preserving all authorized-five
independence and private-five reversibility necessarily has threshold-five
entropy H(Y_A)=min(|A|,5)q. Its (D,J,r) increment (2q,0,q) cannot break either
proposed inequality for a base satisfying it. Nonlinear/nonuniform/asymmetric
noise is covered; coupled decoder/support changes are not classified.

Constructed an ACTUAL nonlinear four-label control with exact endpoint
marginal S,U,V,T. For m=4 or 2, sample S,c uniformly in Z_m and k,i,j as independent bits;
T=(c,k), U=(S-c,i), V=(S-c-k*g(j),j), with g=1+j for m=4 and g=1 for m=2.
Sixteen m=4 blocks plus one m=2 block give S=33, U/V/T=50, UV=84,
UT/VT=100, full=117 bits. UV is private, UT/VT decode S, SUV determines T,
and U independent T, V independent T, U independent V given ST all hold.
UV support is connected in each block and product, so all common functions
are constant despite I(U;V)=16 bits.
Independent enumerators check all 16 marginal laws on 128+32 outcomes and tensor
match. This defeats the common-part shortcut even at the exact numbers.
No W or other cyclic shares supplied; no better cyclic construction claimed.

Finite alphabet-endpoint assumptions also yield compatible biclique partitions
and secret-dependent W coloring conditions on a b^50-by-b^50 graph of degree b^34,
with b^17-by-b^17 rectangles. W palette counts yield an AVERAGED entropy requirement;
individual E-fiber W entropy need not be 42 log(b). These are finite necessary conditions,
not robust exclusion. The precise next candidate Q is HW+HU+HV+HS<=2HUV under full
local premises, equivalent to r<=D/nonpositive triple interaction information. It is UNPROVED;
the endpoint violates it by 7/33, and F17 saturates it. Pursue actual W compatibility or a closed
inequality; avoid growing searches absent a mechanism.

Bounds unchanged at 50/33 to 8/5; no endpoint nonattainment or infimum improvement.
Full checkpoint: notes/unrestricted_sprint_piece10.md. Standard-library exact
checks; one small SciPy LP capped at 20 seconds. Stable manuscript preserved. Local
commits only; stop after this focused piece, no push/publication.

## Focused fourth-share compatibility piece 11: 20 October 2026

Investigated Q: HW+HU+HV+HS<=2HUV under all local perfectness, completion,
UT/VT independence and Markov requirements. No universal proof or counterexample.
For linear sources the lift/intersection proof gives Q in full generality;
this is a restricted theorem, not an unrestricted lower bound.

Found actual W completions of the old elementary nonlinear cores: for m=4,
W=S+(i xor k)+2*(j xor k) modulo four; for m=2,
W=(i xor k xor S,j xor k). Every local access and private completion check
passes on 128 and 32 source outcomes. Their product realizes 30 of 32 endpoint
coordinates; W=34 and SW=67 instead of 42 and 75. Palette arguments prove
every single-block completion has exactly two W bits; independent binary
fiber enumeration finds exactly 112 possible size-eight classes and none
of smaller size. The local J<=D target is false (m=4: D=0,J=1,r=0), but Q
is not refuted. This does not give a seven-participant counterexample.

Root derived a universal auxiliary-statistic error budget for interaction
information. An exact eight-Shannon-term identity, checked by two independent
coefficient representations including common conditioning, proves it. The old
product has A=f(U) of secret entropy, S decoded by AT, and U independent of V
given A. Privacy of TW forces A private to W, giving Q for ANY jointly coupled
W. Hence H(W)<=35t for all t-fold old products, excluding the target 42t.
No factorization of W is assumed; the exact maximum between 34 and 35 remains unresolved.

Constructed an alternative Z4 core with U=(S-c-i*k,i), V=(S-c-(2+j)*k,j).
All three-share entropy coordinates and core requirements remain identical.
Its decoder rows are all distinct; the product's minimum deterministic
U- or V-statistic decoding S with T has entropy 49 rather than 33. The same
two-bit elementary W formula works. Thus automatic short-statistic extraction
fails even under the local qualitative premises.

The alternative source is nevertheless excluded by a different coupled-W
argument. Exact PSD for its eight-by-eight adjacency plus a self-contained
Lp convexity proof gives an L^(3/2)-to-L^2 contraction. Mixed-norm Minkowski
tensorization and Gibbs variational entropy give the fixed-source inequality
I(W;UV)>=I(W;U)/2+2I(W;V)/3 for ANY auxiliary W. Endpoint values9,8,8 violate
it by 1/3 bit. Completion implies H(W)<=40t, excluding 42t in every tensor
power. A separate palette proof bounds the number of W values by 2^(40t).
Independent rational LDL and all 255 principal minors in BOTH orientations
pass; source enumeration and norm/tensor/Gibbs arguments independently reviewed.
This is not inferred from the spectral bound alone.

All 17^5 overlapping/conditioned four-group substitutions on the LOCAL endpoint
pass the Ingleton inner-cone test, with exact minimum 0. Thus all homogeneous
universal four-variable inequalities and the specified known MEM families
survive here. A bounded S3/S4 coset control has zero full instances and is
vacuous for Q; a known F2^5 example checks the predicates. No larger search.

Primary-source review credits standard hypercontractivity-ribbon and
tensorization methods to existing literature, including Beigi--Gohari and
Wang--Gohari. No new general inequality, historical-priority or human-review
claim. The practical next target is a universal structural reason for a
low-budget statistic or suitable ribbon under FULL cyclic conditions, or
a nonlinear source evading both. Such a dichotomy has not been established.

No global bound change or manuscript integration. Full checkpoint:
notes/unrestricted_sprint_piece11.md. Standard-library exact checks, bounded
local CPU, local commits only; stop after this focused piece, no push.

## Focused global compatibility piece 12: 20 October 2026

Reviewed the full cyclic conditions and performed the requested independent
creative assessment after the bounded sprint. No improved bound, endpoint
exclusion, almost-entropic realization or competitive construction.

Global scalar collision/ANOVA candidate passes 768 polynomial nonnegativity
rows for every integer b>=2. Independent inverse-transform audit verifies
512 polynomial identities, 256 differences, all normalization and signs.
Uniform exceptional-four projections are an explicit extra ansatz.
This demonstrates only the stated scalar relaxation's feasibility.

Completion residual availability follows from conditional source coding;
an arbitrary-polymatroid truncated-direct-sum formula satisfies every
residual equality without changing the original h. Its fifteen-label
endpoint specialization passes 860,175 elemental Shannon rows exactly.
No point is asserted almost entropic. F17/F101 checks in all fourteen
contexts confirm short statistics and reject the proposed strong ribbon.
All 256 literal auxiliary groups miss the endpoint statistic budget.
For the alternative fixed local core, H(A)>=49t-2H(S|A,T) excludes a
deterministic approximate-decoding compression to the secret rate.

Creative assessment suggests conjectural Delta<=3L with all full local
premises, and a separate four-color/nine-symbol cyclic decoder design.
Root stress test plus independent audit obtains an eight-term Shannon
identity and Delta<=(k-1)L/2+J/k from EXISTING extension machinery.
At Delta7,L2,J16, integer k4 gives the exact minimum7: saturation, not
exclusion. The proposed coefficient3 requires a new ingredient.
The decoder scaffold needs monochromatic seven-step de Bruijn walks and
exact equalization of fourteen private marginals; no seed found.

All five bounded standard-library checks pass. Bounds remain 50/33 to 8/5.
Full scopes, reproduction, failed derivation and next-piece stop criteria:
notes/unrestricted_sprint_piece12.md. Paper/output match stable 8871149;
local research commits only, no push. Stop after this focused piece.

## Focused proof/construction piece 13: 20 October 2026

Initiated both piece-12 recommendations. Derived the exact seven-CMI
stochastic leakage identity and ten-CMI certificate for
Delta<=C1(U;V)+G. C1 is prior Banerjee--Griffith equation (11), not our new
quantity. Conditional auxiliaries may depend on E. For normalized profiles
approaching the symmetric face, liminf C1(U;V|E)/H(S)>=7/33 follows directly
without continuity or bounded alphabets. Unsymmetrized original schemes
need context averaging or balanced products. This is a necessary condition,
not an improved bound. Independent exact symbolic audit passes.

Actual F17/F101 witnesses in all 28 contexts show generic leakage coefficient
one remains sharp even in legitimate stationary conditional-copy/tightened
sources. Canonical contexts independently verified by another elimination
implementation. Derived a valid product-block UV criterion for Q with
nonlinear remaining variables. Every endpoint exact common UV label must
have conditional entropy at most 9/33 of the secret entropy.

Critically rejected C1<=3L as a possible universal local intermediate:
the actual old quaternary completion has L=Delta=0, connected UV with one
bit of mutual information, and C1 strictly positive by compact attainment
and the zero-tension Markov contradiction. This does not refute L3.

Constructed an actual nine-symbol S4 involution decoder seed. Exact scan
of 9^7 words (~7 seconds) gives supports 2187,408,408,408; private support
pruning removes all rows. General monodromy proof then excludes ALL four-state anchored
fivefold permutation-product decoders on seven participants with arbitrary
weights/alphabet sizes. Independent automaton and assumption controls pass.
The four-color conjugacy-class alternative also fails by singleton parity.
No further group variants searched after the mechanism-level obstruction.

Proved a full finite uniform-secret weighted rectangle/label description
for the local premises; independent rational implementations reconstruct
actual uniform/nonuniform laws and reject mutations. This supplies an
actual-law design interface, not a scheme or AE realization. All checks
pass. Bounds unchanged, paper/output match stable 8871149. Full checkpoint:
notes/unrestricted_sprint_piece13.md. All work local; stop after this piece.

## Focused actual-labeling piece 14: 20 October 2026

Used the weighted rectangle model to construct an actual new m=3,q=6 source,
UV graph K6,6 minus C12. Six decoder tables produce 72 equiprobable rows;
all three-share privacy, recovery, completion and independence conditions
pass exact probability verification. A proposed six-value W would give
Delta=log2(9/8)>0, but no W was assumed to exist.

Exhaustive matching tests find no admissible W fiber at any palette size 1--6.
Only 297 matching triples survive palette equality; maximum distinct UV counts
for n=3,4,5,6 are 3,8,13,15 versus 9,12,15,18 required. A separate implementation
using decoder-compatible partial permutations independently confirms every
count. Thus no positive reweighting of the SAME support repairs the missing
fourth share. No assertion about dropped rows, other cores or tensor powers.

Conditional three-secret/four-symbol fibers were independently classified:
48 normalized patterns in two coordinate-relabeling orbits 12+36. Only 12
extend to four-secret orthogonal arrays. The cyclic nonextendable type is
valid and was not omitted. These finite results support the labeling audit,
not a universal information inequality.

One W-first joint design was additionally tested: develop a 12-row conditional
fiber by C6 coordinate shifts and C3 secret shifts. All 48 patterns, 15 T
palettes and 360 injections per side are included; separate filters leave
3,888 joins, none giving Cartesian ST rectangles. An independent audit gives
uniform-law Markov defects 1 bit (2,592 cases) or 1/3 bit (1,296 cases).
Duplicate SUV observations with different W also forbid completion on each
support; positive reweighting cannot repair it. Completed below the 30-second
cap. No broader family or additional cores searched after this failure.

Considered uniform-component reweighting: row probabilities are constant
on components generated by common private-pair observations, and each
component retains privacy/decoding/completion. Preservation of the additional
UT/VT/ST conditional independences is unproved, so this is NOT used to
reduce arbitrary weighted sources to uniform ones.

Bounds remain 50/33 to 8/5; Q/L3 remain open. All exact checks pass. Stable
paper/output unchanged, local commits only, no push. Checkpoint and scope:
notes/unrestricted_sprint_piece14.md. Stop after this bounded piece.

## Focused joint-compatibility piece 15: 20 October 2026

Replaced the unproved uniform-component shortcut with a rigorously scoped
robust reduction. Three actual binary linear sources independently show
that conditioning on FULL private-pair components can separately break
UT independence, VT independence, and UV conditional independence given ST.
Their laws retain all perfect access and completion properties. Exact row,
probability, component-graph and secret-change-span checks pass. No global
scheme or Q/L3 counterexample is claimed.

For D=I(U;T)+I(V;T)+I(U;V|ST), proved that the OPEN inequality
Delta<=aL+(2a+1)D is equivalent on arbitrary weighted finite exact-completion
sources and uniform connected sources, for every a>=0. The exact difference
of its gap functional before and after conditioning is
a*I(Z;U)+a*I(Z;V)+(2a+1)*I(Z;T)+H(Z|W), all nonnegative. This accounts for
the lost CIs rather than retaining them falsely. Exact biased rational laws
and an independent entropy-coefficient audit verify the identities.
Neither robust Q (a=0) nor robust L3 (a=3) is established for nonlinear laws.

The robust Q target does hold for linear sources, even with nonzero D;
the sharper bound uses I(U;V|ST)+min(I(U;T),I(V;T)). Existing F17/F101
controls with shared independent noise prove coefficient-one sharpness
for all-law Delta<=D, but not connected-component sharpness. This remains
a restricted linear statement, not an unrestricted theorem.

Independently audited the additional completion/closure gap: exact finite
completion laws do not automatically approximate every AE zero-defect point.
Derived the full completion-error formula relating the Delta/L/D target
to its weighted entropy form. A four-bit actual perfect local law with
only TW completion defective by one bit makes the uncorrected weighted
form false, while Delta=L=D=0. Two different symbolic implementations
verify the error identity. This control does not refute Q/L3.

Recommend a source-uniform completion-error bound, direct AE proof, or
valid repair theorem; another finite endpoint support exclusion alone
would not resolve the infimum. All six exact checks pass. Bounds unchanged,
paper/output match stable 8871149, local commits only. Full checkpoint:
notes/unrestricted_sprint_piece15.md. Stop after this focused piece.

## Consolidation of both research streams: 20 October 2026

Reconciled the two handoffs with clean baseline ddeada1 and manuscript 68b0fd1;
did not revert to stable 8871149. Created CONSOLIDATED_RESEARCH.md with ranked
findings, ranked unanswered questions, full sprint coverage, evidence links,
superseded statements and maintenance guidance. The integration table and
source/verification audit are in notes/consolidation_audit.md.

Preserved the existing title, abstract, Sections 1–13, Appendices A–F, figures
and AI declaration. Added Section 14 and Appendix G for finite weighted local
laws, the stochastic tension reduction, corrected component equivalence and
completion-error identities; Section 15 sets future priorities. The PDF is
32 pages. None of the numerical theorem statements changed: unrestricted
c(5,7) remains [50/33,8/5], and the five exact other cases remain attained.

The packaging workflow now includes 43 selected exact sprint checks in
addition to the 18 principal commands. All 61 passed in the first run;
concurrent documentation edits were caught by the archive hash check, so the
final archive is assembled again after source edits settle. General proof
premises and exact-completion closure gaps remain explicit. All verification
is AI-assisted. No publication, submission, push or external contact.

## Narrative, mathematical exposition and external-review revision

20 October 2026. Read the supplied four-page AI review and inspected all five
scripts before execution. All reported script outputs matched; numerical LP
solves are recorded as cross-checks, not exact certificates, and absent negative
controls are not adopted. Added the unmodified supplied scripts, hashes and
an output-validating standard-library wrapper under verification/.

Rechecked primary source scope. Accepted Shannon-polymatroid duality and
reclassified c(6,10)=7/4 as a prior prism-plus-duality consequence. The new
introduction answers the specific Herranz–Saez circle-versus-line question
for n=k+2,k>=5. The main paper is now 14 pages in native LaTeX; a 10-page
supplement preserves endpoint and local structural arguments. All numerical
results remain. The copy/tightening inputs and conditional proof are explicit.
Corrected the old finite-nonattainment reference to the uniform theorem.

The original PDF was locked by another process. The revised article is saved
as output/pdf/cyclic_secret_sharing_paper_revised.pdf, with a separate supplement.
The source archive and current links identify those files; historical JSON/text
are preserved under paper/history. Exact review response and remaining closure,
novelty and human-review limits are in notes/revision_review_response.md.
No publication, public deposit, external contact or push.
