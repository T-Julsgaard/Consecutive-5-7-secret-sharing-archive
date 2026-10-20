# Verified bounds for cyclic-consecutive c(5,7)

## Current article revision after supplied review

The main manuscript is now a 14-page LaTeX article with a 10-page technical
supplement. [The review response](notes/revision_review_response.md) records
each major/minor comment and the evidence behind its disposition. The ranked
[research index](CONSOLIDATED_RESEARCH.md) remains the full inventory.

The introduction identifies the Herranz–Sáez question resolved by the j=2
family theorem. Related work now cites Shannon-polymatroid duality and
credits c(6,10)=7/4 as a consequence of prior prism results and duality.
All five exact values remain valid; they should not all be described as new
numerical discoveries. The original unrestricted (5,7) interval remains
[50/33,8/5]. The following report entries are historical.

## Current consolidated status: 20 October 2026

The authoritative ranked inventory and research queue are now in
[CONSOLIDATED_RESEARCH.md](CONSOLIDATED_RESEARCH.md), with the full
[integration audit](notes/consolidation_audit.md). Both research handoffs and
all fifteen sprint checkpoints are reconciled. The 32-page paper preserves
the existing theorems and adds selected local structural results in Section 14
and Appendix G, with future priorities in Section 15.

The original unrestricted interval is still **[50/33,8/5]**; linear and the
precisely defined finite homomorphic optimum is **8/5**. The five attained
unrestricted optima are **c(5,8)=c(6,9)=c(6,10)=7/4** and
**c(7,11)=c(8,13)=2**. The family bounds and comparison thresholds remain
valid. Neither Q nor L3 nor the approximate-completion bridge is proved.

The remainder records historical results and checkpoints; older statements
about an unchanged paper or then-open exact cases describe their own dates.

## Earlier report and supporting history

**Further family improvement, 20 October 2026:**
c(k,k+3)>=7/4 for every k>=5, and c(k,k+3)>=37/20 for every k>=7.
Additionally c(9,12)>=89/48. These use only Shannon inequalities and a
ten-participant conditioning argument; they do not depend on the 50/33
extension theorem. They substantially improve the prior 3/2 lower bound
reported for this family and the earlier package's 50/33 result for k>=7.

Since the prior line value is 5/3, the direction of comparison is now
determined for the entire k>=3 three-extra-participant family: the circle
is cheaper at k=3,4 and more expensive at every k>=5. The c(5,7) interval
remains [50/33,8/5]. Six exact certificates, 299,842 exact witness rows,
19,456 transfer-coalition checks and actual linear controls are verified.
See notes/three_gap_family.md and family_bounds/check_shannon_family.py.

**20 October 2026: the lower bound now extends to an infinite family.**
For every j>=2 and k>=2j+1, c(k,k+j)>=50/33. In particular
c(k,k+2)>=50/33 for every k>=5, proving that the circle is strictly more
expensive than the line throughout that family, since the prior line value
is 3/2. The numerical interval for c(5,7) remains [50/33,8/5].

The proof conditions down to one fixed six-participant access structure,
where a new 31-term exact certificate proves
25[H(X0)+H(X5)]+8[H(X2)+H(X3)]>=100H(S). It uses the previously derived
conditional extension lemma, with no unrestricted duality premise. A
separate standard-library implementation verifies the identity, all 1,800
elemental rows of its relaxation witness, and rejects three corruptions.
An independent literal-access checker covers 9,728 contracted coalitions,
19 excluded-boundary controls, and an actual F17 conditional-law control.
The all-size claim follows from a gap proof, not bounded enumeration.
See notes/family_lower_bound.md and family_bounds/.

This is new scope and a reusable obstruction, not an improved c(5,7)
number. External human review and a broader priority audit remain pending.

Earlier research checkpoint: focused piece 15, 20 October 2026,
notes/unrestricted_sprint_piece15.md. A valid robust reduction replaces a
false uniform-component shortcut. Exact counterexamples and completion-error
identities are independently checked; the main bounds are unchanged. The
robust inequality itself and its extension to approaching schemes remain open.

**The unrestricted bounds are now 50/33 <= c(5,7) <= 8/5.**
The new universal lower bound is approximately 1.5151515 and improves 3/2
by 1/66. It applies to arbitrary perfect schemes, including nonlinear ones,
and rules out sequences approaching 3/2. The optimal linear ratio remains
exactly 8/5. The unrestricted optimum is still open.

The stronger theorem follows from a conditional refinement of Csirmaz's
2026 almost-entropic extension construction, a sharpened chain-rule averaging
estimate, and an exact 24-term rational identity. The original secret and all
shares remain as spectators throughout. No unrestricted duality or linear
rank restriction is used. See notes/universal_gap.md and
notes/robust_literature_round4.md. The certificate and standalone checker are
robust_round4/entropy/sharpened_k_4.json and check_finite_k.py.

Three separate mathematical audits and separately implemented exact checks
found no flaw; these are AI-assisted checks, not independent human peer review.
Recent general extension machinery is prior work and is explicitly credited.
The dated priority audit is bounded, so historical novelty is qualified.
The earlier finite-nonattainment proof and full endpoint face remain valid;
their former limitation has been overcome by this new quantitative argument.

The main construction is deterministic over F_17. For the original cyclic
access structure its secret is in F_17^5, it uses 38 independent uniform random
coordinates, and every share is in F_17^8. Both the graph scheme and its
explicit original-structure dual pass all 128 exact coalition checks. A third
checker independently implemented full-pivot elimination and defined the access
structures directly, also passing every coalition. The initial manuscript package was shared in the author’s private GitHub
repository with explicit permission; subsequent research changes remain local. Historical novelty remains subject to a bounded
literature audit; the mathematical upper-bound certificate is explicit.

## 1. Established prior results reproduced

Herranz--Saez (2025), Definitions 2--7, use finite secret/share alphabets and the
infimum of the maximum alphabet-log ratio. Their Proposition 2/Theorem 7 gives
the unrestricted lower bound 3/2; the end of Section 4.3 reports upper 13/8.
Both endpoints were independently reproduced here before this improvement.
See SOURCES.md and notes/literature.md for precise locations and a direct
entropy proof of the lower bound, using a uniform secret to pass from entropy
to alphabet cardinalities.

The graph dual is complement(C7), with fourteen nonconsecutive pairs as its
minimal authorized coalitions. Deleting one vertex gives complement(P6),
isomorphic to the prior six-person graph Gamma_93 with linear complexity 8/5.
Restriction plus **linear** duality gives a prior linear lower bound 8/5 for
our problem. A separate 57-term exact common-information certificate reproduces
it. These statements do not imply unrestricted nonlinear duality or an 8/5
lower bound for arbitrary schemes.

## 2. Verified construction and proved results

### Main finite scheme

| Scheme | Field | Secret dimension | Independent randomness | Share dimensions | Exact coalitions checked |
|---|---|---:|---:|---|---:|
| complement(C7) graph | F_17 |5|13|8,8,8,8,8,8,8|128|
| Original cyclic(5,7) | F_17 |5|38|8,8,8,8,8,8,8|128|

The full matrices are constructions/graph_8_5_F17.json and
constructions/cyclic_5_7_8_5.json. The certificate is
certificates/eight_fifths_F17_verification.json. Independent F_101 constructions
and checks are also preserved; the result does not depend on a lucky floating
solver output or an unproved existence argument.

### Deterministic construction in a small field

Use fourteen atoms: T_i={i,i+2,i+4} and E_i={i,i+3}, indices modulo 7. Let
H={w in F_17^14: sum_a w_a=0}. Participant i uses W_i, the subspace vanishing
on its five incident atoms. Then dim(W_i)=8. Adjacent intersections have
dimension 3, nonadjacent intersections dimension 5, and the intersection of any
three consecutive W spaces is zero.

Order atoms T_0,...,T_6,E_0,...,E_6. Set x_a=a+1. For each atom a, order the
connected components of C7 minus its incident vertices by their least vertex,
and give them labels c=0,1,(2). Set

    gamma_(a,c)=c*(x_a,x_a^2,x_a^3,x_a^4,x_a^5) in F_17^5.

For participant i, the allowed atoms are those not incident to i. Let b be the
largest allowed index. For each other allowed a, send the linear form with
secret coefficient gamma_(a,c_i(a))-gamma_(b,c_i(b)) and randomness coefficient
the first 13 coordinates of e_a-e_b. This specifies all eight share rows using
only small integer formulas. The thirteen randomness coordinates and the
five secret coordinates are mutually independent and uniform.

Adjacent participants' secret maps agree on their common coefficient space,
because they lie in the same allowed component of every common atom. Hence
an adjacent pair has full rank and randomness rank both 13 and learns nothing.
For each nonadjacent pair, the map difference on the five-dimensional common
space is invertible. In lexicographic edge order, its determinants modulo 17 are

    02:14, 03:12, 04:9, 05:5, 13:8, 14:7, 15:15,
    16:3, 24:11, 25:6, 26:4, 35:11, 36:5, 46:1.

Their product is 11 modulo 17. Thus every authorized pair recovers all five
secret coordinates. These exact determinants are computed independently by
fraction-free integer elimination and checked by a separate implementation.
Every three participants contain a graph edge, so privacy of singles and
adjacent pairs plus reconstruction by all graph edges proves the whole access
structure. The separate matrix checker additionally checks all 128 coalitions.

The original structure is obtained by an explicit orthogonal-code dual. Its
matrix is checked directly against five-consecutive authorization, so its
validity does not rest solely on a citation to duality. Each share has rank 8,
so its alphabet size really is 17^8 and its ratio is exactly 8/5.

### Readable general explanation

The coordinate quotient/flow proof in notes/eight_fifths.md explains why this
lift exists. Compatible scalar forms agree on adjacent intersections. For
any nonadjacent pair, their difference maps surject onto the dual of its
five-dimensional intersection: a dual obstruction would be a flow constant
on both cycle arcs, and both constants vanish in three consecutive W spaces.
Five generic compatible forms therefore recover all graph edges simultaneously;
a product of 14 determinant polynomials has degree 70, giving existence over
fields larger than 70. An independent seeded F_101 construction and the
smaller deterministic F_17 recipe both realize the result exactly.

### Other verified structural progress

The Shannon relaxation still has exact optimum 3/2 and a one-dimensional
symmetric optimal face. An explicit point survives every grouped,
common-conditioned homogeneous four-variable entropy inequality, and all
523 recorded single-copy and 435 disjoint AK pair extensions. The latter
family has left-group cardinality at least two. All have independent exact
checks. More joint-copy cases are recorded in higher_entropy/ with precise
scope; feasible polymatroids are not claimed to be distributions.

The full **unsymmetrized** 3/2 Shannon face is now independently certified.
All entropy coordinates are fixed except seven four-participant coalitions.
Writing their deficits from 6 as z_i in a specified cyclic order, the entire
face is z_i>=0 and z_i+z_(i+1)<=1/2. It has dimension seven and exactly 30
vertices. Thus actual attainment forces every authorized five-tuple to be
independent, every unauthorized five-tuple to have entropy 7H(S), and every
six-tuple and the full tuple to have entropy 8H(S). These statements require
no symmetry of the scheme. See notes/endpoint_face_round3.md and the exact
standard-library checker endpoint_round3/check_face.py.

The Double Markov lemma then supplies a genuine conditional common part.
Five ordinary nonnegative conditional mutual informations force
h(90)-h(86)>=1/2. Rotating the argument seven times cancels these differences
and gives 0>=7/2, a contradiction. The independent checker reconstructs this
identity with all seven exceptional entropies treated as separate symbols;
it assumes neither a symmetric distribution nor a joint auxiliary model.
See notes/endpoint_nonattainment.md and endpoint_round3/check_dm.py.

Additional endpoint deductions are preserved in notes/higher_entropy_round3.md,
notes/nonlinear_round3.md and notes/endpoint_code_design.md: forced uniform
support and projection counts, an exact code/color formulation, local
permutation descriptions, and a prime-base quasi-uniform obstruction. These
are now subsidiary necessary conditions for an endpoint already ruled out.
An explicit four-variable nonuniform distribution prevents an incorrect
inference from local conditions to uniformity of all marginals.

At the linear 8/5 graph endpoint, a separately certified unique symmetric
entropy vector forces strong actual-scheme consequences: all shares have
rank 8d/5, global rank 18d/5, adjacent-pair rank 13d/5, and nonadjacent-pair rank 16d/5.
The endpoint requires 5 to divide the secret dimension d; our d=5 attains the
smallest possible vector dimension in this sense. See notes/entropy_round2.md.

The additive ideal-block decomposition objective remains exactly 13/8, with
unique normalized aggregate weights. This does not contradict the new 8/5
construction, which is outside that restricted method. The old 13/8 baseline
is also rigid under combined secret-injective source quotients and local
compression of one copy. Those method barriers remain useful but do not
bound arbitrary constructions.

## 3. Candidates and remaining gaps

The unrestricted interval is 50/33 <= c(5,7) <= 8/5. No nonlinear scheme
below 8/5 has been found. The closure-valid quantitative argument now excludes
the entire former 3/2 face from the almost-entropic cone; the earlier
nonattainment proof's limiting gap has been resolved. Passing finitely many
copy or AK extensions still does not establish almost-entropicity.

The 8/5 optimum also holds for all finite homomorphic schemes, including
nonabelian normal-subgroup schemes, by a direct original-access CI certificate.
See notes/homomorphic_optimum.md. Common information and the homomorphic
characterization are prior machinery; the restricted theorem does not supply
an unrestricted lower bound or nonlinear access-structure duality.

The fixed 3/2 point now has a full one-step Ahlswede--Koerner extension
certificate: all 48,400 ordered flat pairs pass exact checks, including
1,937 newly covered overlapping pair orbits. It also survives the recorded
full fifteen-variable seven-auxiliary extension and 112 iterated designs.
Thus one-step AK compliance does not suffice to establish entropicness here.
See unrestricted_round3/NOTES.md for exact scopes and reproduction commands.

The former conjectural cyclic weighted rank inequality is **false**. For the
new scheme, pair-information totals are (a1,a2,a3)=(0,35,35), total share cost 56,
and secret dimension 5. Thus

    6*a2+7*a3-13*a1-8*cost =455-448=7 >0.

The new matrices are an exact counterexample. Earlier small-field searches
were too restricted to find it and never justified a global nonexistence claim.

## 4. Computational evidence with exact scope

All main 8/5 checks use exact finite-field arithmetic. Construction-side RREF,
the incremental-basis verifier, and a third full-pivot implementation agree.
Independent checks also reconstruct the deterministic atom/component formula
and all fourteen nonzero determinants. This is stronger than floating-point
optimization or agreement between agents.

Previous scalar/vector searches, SAT timeouts, entropy extensions, and tensor
compression attempts are preserved with their seeds, dimensions, time limits
and exclusions in the track notes and result files. The tensor sufficient
family produced twelve source patterns, all pruned before any actual scheme
candidate; it does not rule out general multiple-copy compression. SAT
unknown/timeouts are not unsatisfiability proofs. No paid compute was used.

## 5. Failed approaches and their implications

Four-variable entropy catalogues cannot improve the displayed 3/2 relaxation.
Ideal-block additive decompositions cannot beat 13/8. Both barriers now explain
why those routes missed the 8/5 construction. The original weighted rank
conjecture is retired with its explicit counterexample, rather than retained
as a plausible lower-bound target. The new linear optimum rules out any
further linear upper bound below 8/5.

## 6. Productive next steps

Focus on the genuinely unrestricted problem: either strengthen the lower bound
using higher-variable entropy methods, or find a nonlinear scheme below 8/5.
Exact endpoint constructions at 3/2 are now impossible. The first quantitative
replacement for Double Markov has already produced 50/33. Productive next
steps must go beyond its certified fixed-target Shannon-chain barrier.
The linear part is solved. Any further claimed improvement needs a uniform
exact certificate or an explicit construction with complete privacy and
reconstruction checks. Do not repeat searches below 8/5 within linear schemes.

## 7. New exact method barriers and bounded nonlinear progress

The original 50/33 witness is exactly (28/33) times the old endpoint profile
at t=23/4 plus (5/33) times the symmetrized entropy profile of the explicit
F17 scheme. Its selected auxiliary is entropy-equivalent to E={1,2,4}.
Consequently every homogeneous four-variable inequality, with arbitrary
overlapping aggregates and a common conditioner, also passes this nine-variable
witness. Seven simultaneous rotated auxiliaries can all be the literal
rotated E tuples; all fifteen-variable Shannon inequalities and all seven
sharp k=4, lambda=1 bounds hold. The separate standard-library checker
robust_round5/root/check_convex_barrier.py verifies actual matrix ranks,
the decomposition, all 512 auxiliary substitutions and 860,160 elemental CMIs.

The full fixed-target conditional source construction gives 32 exact entropy
recurrences per stage. Even retaining every joint Shannon inequality cannot
improve 50/33 by lengthening that particular chain: an exact six-stage witness
has U6 and U5 deterministically equivalent and therefore extends indefinitely.
A three-stage dual matches the lower bound. This is an exact theorem about
the specified relaxation, not a construction or an almost-entropic witness.
See notes/robust_entropy_round5.md and notes/robust_root_round5.md.

The nonlinear audit ruled out binary-secret, three-value-share candidates,
then correctly identified this as an immediate corollary of Bogdanov--Guo--
Komargodski (2020), rather than a new bound. A separate proved restricted
obstruction excludes ambient groups A4^m with secret size four and all shares
smaller than twelve. The constant twelve is attained in a different,
two-participant example. Neither assertion improves the unrestricted interval.
An initial naive S4^m extension was rejected with an explicit counterexample;
the more careful round-6 proof below now establishes that class obstruction.
Full proofs and qualifications are in notes/robust_nonlinear_round5.md.

## 8. Round 6: asymmetric entropy and a nonlinear class obstruction

**New restricted theorem:** a perfect uniform-coset scheme on the full group
S4^m, with four secret values, requires some share alphabet of size at least
twelve. This holds for every m and every secret subgroup of index four,
normal or nonnormal; participant subgroups may be arbitrarily entangled.
Proper subgroups as ambient groups, other secret sizes and nongroup schemes
are outside its scope. This excludes the nine-valued-share candidate with
ratio log_4(9)<8/5, but does not change the unrestricted interval.

The decisive new certificate is the unsymmetrized Shannon inequality

    2 H(X_i)+H(X_(i+2))+H(X_(i+4)) >= 6 H(S).

Its 53 positive rational terms are independently reconstructed by two
standard-library checkers, including all rotations and a symbolic secret
entropy. For arbitrary perfect schemes this gives the alphabet tradeoff
min(q_i)*max(q_i)>=s^3. Thus secret size four and maximum share size nine
force every share to have size eight or nine, even outside group schemes.
See notes/weighted_entropy_tradeoff.md.

For full S4 powers, subgroup indices below twelve can only be
1,2,3,4,6,8,9. The weighted certificate removes all but eight/nine. A
dimension-independent Goursat argument classifies the remaining subgroups.
With a normal secret subgroup, their information about the coordinate
parities admits an explicit GF4-linear replacement with two secret scalars
and at most three share scalars. This contradicts linear optimality 8/5.
The nonnormal secret reduces to a point action in one S4 factor and is
excluded by the independently checked subgroup argument. Full proofs:
notes/normal_S4_obstruction_round6.md and notes/robust_nonlinear_round6.md;
third review: notes/robust_normal_S4_review_round6.md. Exact permutation and
GF4 checks supplement, rather than replace, the proof for arbitrary m.
Historical priority of this restricted application is unestablished.

The same weighted certificate yields a further verified obstruction:
every uniform-coset scheme on the full A5^m with five secret values needs
a share alphabet of at least fifteen. Assuming smaller shares forces all
subgroup indices to be twelve. Goursat then makes every share a single
coordinate C5 coset; two distinct active C5s would let an unauthorized pair
recover, while identical active C5s prevent full recovery. The argument for
arbitrary m, third mathematical review and exact checks of all 59 A5
subgroups are in notes/A5_obstruction_candidate_round6.md (the historical
filename is retained; verification is now complete). This is another
restricted-family exclusion, with priority unestablished and no change to
the unrestricted interval.

The entropy investigation also found an explicit Zhang--Yeung violation
of -1/33 on the previous joint stationary witness. That witness is therefore
not almost entropic, despite proving the exact Shannon-method barrier.
Adding the 24 corresponding inequalities and reoptimizing still gives an
exact feasible witness at 50/33. Its independently checked full Shannon
system, source recurrences, all 24 added rows and 1,520,640 conditioned
atomic ZY instances pass. A complete grouped Matús-family screen also
finds no cut within its stated scope. A further recursive robust extension
still gives 50/33; no stronger unrestricted bound is claimed.

Retaining unreduced conditionally IID source copies alongside reductions
is exactly feasible through four full symmetric stages, and through eight
source copies when only the final reduction is retained. A five-stage full
model timed out: unknown. A different full copied-spectator-block extension
is also exactly feasible. These are polymatroid witnesses, not constructions
or almost-entropicity claims. The round-6 notes record exact verification,
finite coverage, and the remaining higher-variable frontier.

Completed round-6 research remains local. The PDF has not been revised in
this round; integrating the new restricted theorem into the manuscript is
deferred until the next production pass. No new unrestricted optimality or
historical-priority claim should be inserted into the paper.

## 9. Focused unrestricted sprint: first piece

The user redirected research toward closing the main gap and authorized
remaining allowance plus credits beyond the earlier cutoff. The existing
paper and verified results are preserved on
`stable/verified-frontier-2026-10-19` at8871149. New work is on
`research/unrestricted-optimum-sprint`; the PDF remains unchanged.

This piece derived a stronger, universally valid source construction:
individually tighten conditionally IID copies before aggregating them.
The resulting copies are exchangeable functions of the copy base; their
cumulative tuples are genuinely nested. The prior coordinate-tightening
theorem supplies the AE premise, independently audited twice. A complete
copy-count Shannon model nevertheless has exact optimum50/33 for every
horizon>=3, proved by an independently checked stationary witness.
Further lengthening this single-base Shannon construction is insufficient.

The explicit witness violates valid non-Shannon inequalities. Three rounds
of exact separation/reoptimization added27ZY rows and two Matús instances,
including one involving distinct copies jointly. The FINAL eight-copy model
still has exact optimum50/33. Its independent checker verifies26,661 rows
and the exact primal and dual. Neither the witness nor the relaxation is
claimed to represent a real scheme. A separate symbolic stability identity
records what the entire50/33 equality face actually forces, distinguishing
those facts from accidental zero CMIs in individual witnesses.

The construction track rigorously excludes nonlinear local compression,
raw-source reweighting, and isolated secret repacking of the existing F17
code at arbitrary block length. These are broad fixed-encoder method
barriers, not more group-family exclusions. Simultaneously changing source
support and local encoders remains outside those arguments.

No unrestricted bound improved and no nonlinear construction below8/5 was
found. The next substantive targets are stronger information inequalities
on the whole equality face or jointly tightened sources on different copy
bases, and genuinely redesigned nonlinear supports. Full scope, checks,
failed rational rounding, and reproduction commands are in
`notes/unrestricted_sprint_piece1.md`. The first piece is checkpointed;
continuation waits for the user's next-piece instruction, with the prior
reset heartbeat paused to avoid automatic work between reports.

## 10. Focused unrestricted sprint: second piece

**The interval remains 50/33 <= c(5,7) <= 8/5.** No unrestricted
optimality proof, improved bound, or below-8/5 nonlinear construction was
established. The stable branch and manuscript remain unchanged.

The whole endpoint face now has a forced original entropy profile: the
positive dual equations at the initial source have rational rank 17 in
the 17 original orbit coordinates. Further deductions fix fourth-stage
directional leakage and give conditional independences between rotated
source families, with a 33-epsilon quantitative bound near the endpoint.
These are necessary structural conditions, not a contradiction.

The simultaneous coupled-source model was audited. Exact counterexamples
on the actual F17 scheme and an independent noise augmentation disprove
both possible directions of a tempting cross-family copy replacement,
including under original dihedral symmetry. The justified model retains
only own-base recurrences. Its two-orientation, three-copy computation
remains unresolved: bounded simplex runs timed out, and numerical
interior-point candidates failed exact rational feasibility. No method
barrier or new certificate is inferred from these outcomes.

The nonlinear track formulated a specific support-switching target that,
if constructed, would give ratio log(9)/log(4)<8/5. An exact all-coalition
verifier is tested, but no satisfying supports or existence evidence were
found. Full proofs, scope, failed numerical outputs, reproduction, and
next steps are in `notes/unrestricted_sprint_piece2.md`. This bounded
piece is checkpointed; the reset heartbeat remains paused between reports.

## 11. Focused endpoint sprint: exact finite consistency

The coupled endpoint uncertainty from Sprint 2 is now resolved for its
specified two-orientation finite models. Explicit exact rational profiles
at 50/33 pass independent checking with three and four source copies in
each family. The four-copy certificate includes the proved fourth-stage
entropy/leakage conditions and J4=0. It passes 97,544 elemental Shannon
rows, 170 recorded conditioned information rows, all 256 own-base copy
equations, 184 positive dual zeros and 20 cross-family CI equations,
along with original perfectness, symmetry and functionality. A separate
600-substitution cross-family ZY screen finds no violation on either point.

The old rational candidate passed all tested endpoint equalities already;
its failures were tiny exact residuals in other rows. Joint rational
reconstruction of the reformulated LP's active equations repairs the
feasibility question. Neither numerical tolerance nor solver success is
used as proof: the exported profiles are checked independently with exact
fractions, without importing the generator or solver.

This proves a limitation of these finite constraints: they cannot exclude
50/33. It proves neither almost-entropic realizability nor existence or
nonattainment of a perfect scheme. Larger coupled extensions and stronger
inequalities remain open. No improved infimum bound follows. The interval
remains 50/33 to 8/5, and the manuscript is unchanged.

The audit also establishes the relevant future compactness argument:
every fixed finite tightened extension is bounded by H(all shares)<=7h.
An approaching sequence would therefore limit to a point in any necessary
closed endpoint system. Exact infeasibility of such a system could exclude
approaching schemes; finite-scheme nonattainment alone could not. Here
the tested systems are feasible. Recommend the next bounded piece pivot
to the nonlinear affine-support target, reserving further entropy work
for a genuinely stronger premise. Full proof scope and reproduction:
`notes/unrestricted_sprint_piece3.md`. Research stops at this checkpoint.

## 12. Nonlinear affine-support sprint: target ruled out exactly

The Sprint 2 target of four uniform affine supports in (F3^2)^7 is
impossible, even allowing all four direction spaces and source dimensions
to differ. Its averaged conditional coalition entropies lie on a 1/4 grid.
A general grid-lifting lemma permits replacing secret entropy log_3(4) by
3/2 while preserving every elemental Shannon inequality and perfect access
equality. Singleton entropies stay at most two. The existing exact weighted
Shannon certificate then requires 8>=9, a contradiction. No Ingleton or
assumed entropicity of the lifted polymatroid is used.

Independent finite audits check all 1,800 elemental coefficient cases,
both exact logarithm brackets, and all 53 positive rational terms of the
weighted certificate. An independently implemented review checks its
seven rotations. No rank MILP or global subspace enumeration was needed.
The proof also excludes four-secret uniform-affine schemes over any common
finite field below 8/5, using actual alphabet powers and the already
verified 50/33 theorem for the all-eight-symbol case.

This is a precise construction-family obstruction, not an improvement of
50/33<=c(5,7)<=8/5. It proves neither universal 8/5 optimality nor endpoint
nonattainment at 50/33. General nonlinear distributions and finer-grid
block constructions remain open; a 16-secret/F3^4 parameter scaling is not
excluded by this particular rounding test, with no existence claim.

Further construction work must identify a mechanism escaping the rejected
conditional entropy grid before searching. Nonaffine supports alone do
not suffice if they retain integral base-three conditional projection
entropies. Full proof, independent audits, limitations and bounded primary-
source context: `notes/unrestricted_sprint_piece4.md`. Manuscript unchanged;
this bounded piece stops here. No historical-priority claim is made.

## 13. Adaptive entropy and weighted nonlinear mechanisms

20 October2026. The user reaffirmed the objective of exact unrestricted
complexity and requested continued focused pieces on both possible
outcomes. The interval remains50/33to8/5; no manuscript change or new
main bound is made in this piece.

A different valid auxiliary construction conditions the later copy family
on its original support AND all earlier reduced sources. Its noise rate
and functional base change. Independent proof/AE/symmetry audits validate
its cross-context recurrences without reusing the disproved simultaneous-
source shortcut. An actual F17 control confirms the source changes.

The adaptive4+2 endpoint model has an exact rational witness at50/33.
Three mixed-family Zhang–Yeung substitutions exclude that first witness,
so it is not almost entropic. Adding all3cuts and reoptimizing again
produces an independently verified rational endpoint point:55,050Shannon
rows,448copy equations,81saved information rows and101endpoint checks.
An independent integer audit then accepts ALL475,648ordered-type mixed-
family distinct-atomicZYrows, including every disjoint original/count
conditioner, with minimum0. This is a limitation of the specified finite
adaptive model, not all adaptive methods or all entropy inequalities.
The attempted4+4exact reconstruction hit its60second cap and is unresolved.

On the nonlinear side, rationalization preserves any finite scheme's
positive supports and actual alphabet sizes but may require repeated
dealer microstates. Weighted overlapping trades therefore escape uniform
distinct-support assumptions; a toy example is exactly verified. An
access-specific interaction decomposition leaves seven authorized fifth-
order components plus seven sixth-order and one seventh-order component.
The missing construction ingredient is nonnegative gluing of seven local
decoding trades. No competitive support or nonlinear scheme was found.

Neither endpoint nonattainment nor any stronger infimum bound follows.
The closed finite-system compactness criterion remains valid for a future
exact infeasibility proof, but here the tested strengthened system is
feasible. Details, checkers, timeout and next mathematical requirements:
`notes/unrestricted_sprint_piece5.md`. Stable manuscript preserved; stop
after this bounded piece, with no push or automatic continuation.

## 14. Global compatibility and finite-endpoint rigidity

20 October 2026. The unrestricted bounds remain 50/33 to 8/5. This piece
proves a structural condition for a hypothetical finite endpoint scheme
with a uniform secret, not endpoint impossibility or an infimum improvement.

The forced entropy face makes every maximal private five-tuple plus the
secret determine the full share row. Each positive private fiber thus
contains exactly one equally weighted row per secret. The resulting
support graph has uniform connected components. Conditioning on a
component preserves perfect sharing and the same uniform secret. The
universal average-share bound and the unique endpoint joint entropy then
force the component label to be constant. Hence every finite entropy-
endpoint scheme has a UNIFORM full support and uniform maximal-private
projections, with no affine or group assumption.

The proof was separately reviewed for unsymmetrized laws, component
conditioning, and alphabet-versus-entropy scope. For alphabet attainment,
actual alphabet and support cardinalities must be powers b^33 (secret),
b^50 (each share), b^234 (private five-set), and b^267 (full share row).
These powers are consistent; they do not contradict existence. An
overlapping colored-matching characterization gives a concrete global
support target. Its elementary local three-coordinate counting condition
is realizable, so further local counting of that type is insufficient.

An exact binary parity control also proves that seven locally perfect,
overlap-consistent decoder marginals need not admit a global law. No
competitive globally compatible nonlinear design was found. The new
finite rigidity proof uses exact determinism; small normalized conditional
entropy does not supply a dimension-independent deterministic repair.
Thus neither finite nonattainment nor approaching-sequence exclusion follows.

A previously untested proven six-variable sum-of-Ingletons family was
checked on the adaptive profile for all integer parameters and a declared
structured group pool: 3,776,382 grouped cases pass exactly. No separating
cut emerges. A common-information shortcut is rejected by an exact local
counterexample. Full proofs, controls, source and screen scope:
`notes/unrestricted_sprint_piece6.md`. The stable manuscript is unchanged;
this focused piece stops at its local checkpoint with no push.

## 15. Closed stability and shared-secret completion, piece 7

20 October 2026. **The bounds remain 50/33 to 8/5.** No nonlinear
construction, endpoint exclusion, or improved infimum bound is established.

A quantitative consequence of the existing certificate fills part of the
previous robustness gap. For delta=average_i H(X_i)-(50/33)H(S), any auxiliary
Z and eta=max_private_U H(Z|X_U) satisfy

    I(X_P;Z)+(18/7)sum_i I(X_i;Z)+21 I(S;Z)
        <=57 delta+(620/11)eta.

If Z is a function of all shares, H(Z)<=57 delta+(620/11)eta follows.
This is dimension independent and valid on almost-entropic extensions
with exact original perfectness. No uniform-secret premise is needed.
The proof extracts joint-entropy estimates with slopes -18 and 39 from
the rank-17 face, then lifts the source certificate before privacy
substitution and conditions on Z. Exact coefficient identities and a
separate adversarial review pass. This strengthens the previous limited
component-information estimate, but does not produce a nontrivial
approximately common variable. All 3,840 literal aggregates in the final
adaptive profile pass the new inequalities exactly.

A different coupling draws one fresh secret T independent of the whole
original scheme, then completes missing pairs for several private bases
using that SAME T. Each refreshed tuple has the original scheme law.
The fixed one-base Shannon model admits an independently checked exact
endpoint point; it also passes all new conditional tests on its 2,048
literal aggregates. The two-base model is unresolved: two bounded runs
time out, while an interior-point candidate's coordinatewise rational
reconstruction violates an exact CMI. This rejects the saved point only.

Exact endpoint resampling operators for neighboring cycle edges commute.
A finite nonabelian control disproves inferring global independent edge
factors from only the reduced local product conditions and connectedness.
A separate padding argument shows normalized entropy/alphabet stability
need not imply total-variation closeness to a uniform actual support law.
Neither control is a near-50/33 construction or endpoint witness.

Full proof, exact scopes, numerical failure witness, reproduction commands
and next extraction/compatibility target:
`notes/unrestricted_sprint_piece7.md`. The manuscript and stable branch
remain unchanged. This focused piece stops at a local checkpoint; no push.

## 16. Exact shared-secret feasibility and global transport, piece 8

20 October 2026. **The unrestricted interval remains 50/33 to 8/5.**
No endpoint exclusion, stronger bound or nonlinear construction is proved.

The two-base shared-secret Shannon model, unresolved in Piece 7, now has
an exact rational feasible point. Coherent integer elimination of 18,743
active equations has rank 5,178 and restores cancellations broken by
coordinatewise rounding. A separate verifier accepts all 159,744 elemental
CMIs, every required marginal and completion equation, and a corruption
control. All three stability inequalities pass all 8,192 literal aggregates.
The previous rounded point broke 4,301 compressed rows; this was a
reconstruction failure rather than evidence of infeasibility.

The exact point is nevertheless provably NOT almost entropic: a bounded
Zhang--Yeung challenge finds negative exact slacks, independently verified.
One row has slack -2/33. This rejects the point, not the entire endpoint
face or approaching schemes. The specified Shannon model plus tested
bridge rows is feasible; the full almost-entropic realization is unresolved.

Actual reversible endpoint completions admit a global permutation-coordinate
normal form, with same-target absorption rather than commutation. Closed
transport orbits coincide exactly with the old private-fiber components,
so they do not automatically produce a new positive-entropy common label.
The stability bridge translates into an entropy-expansion condition for
private resampling. At an exact endpoint, every quarter-balanced cut has
some private directed cut flow greater than 1/4096. This is a consequence
of the bridge, not an independent stronger bound; one-bit cuts do not
settle normalized limits with growing secrets.

Exact perfect-scheme controls reject path-independence and transitivity-to-
expansion shortcuts. A separate 27-row control shows identical complete
entropy signatures can hide different named completion kernels. This
diagnoses the finite entropy relaxation's scope, not all entropy methods.
Full proofs, certificates, non-Shannon rejections and the remaining
macroscopic extraction/compatibility target:
`notes/unrestricted_sprint_piece8.md`. Stable manuscript unchanged; no push.

## 17. Qualitative bottleneck limitation, piece 9

20 October 2026. **The unrestricted bounds remain 50/33 to 8/5.**
The recommended mixing argument reaches a demonstrated limitation when
only qualitative cyclic properties are used. No endpoint exclusion,
infimum improvement or nonlinear construction is proved.

The actual F17 scheme already has full authorized-five independence,
reversible private fibers, six-share completeness, uniform support and
globally compatible decoders. Its private kernels span the entire
43-dimensional source. A direct-sum decomposition assigned to ten
private kernels proves, for any jointly distributed auxiliary Z,

    I(Z;X) <= sum_(ten selected U) I(Z;X|X_U).

Thus H(Z)<=10 max_U H(Z|X_U) for every deterministic label. The same
constant holds for every tensor power, including labels coupling all
blocks. The corresponding ten-base private heat bath contracts auxiliary
information by a factor at most 9/10 even revealing the chosen base.
This is a fixed stationary-law information statement, not a claim of
support-size-independent worst-case total-variation mixing time.

A separate exact Fourier/kernel certificate gives spectral gap exactly
1/7 for the uniform fourteen-base chain and its tensor powers. A converse
geometric control appends degree-four polynomial noise: the same
qualitative properties hold at ratio 9/5, but private updates have 17^5
components. Therefore those properties alone determine neither expansion
nor bottlenecks. Two independent finite-field implementations and a
separate spectral review check the premises and scope.

This does not establish consistency of the full numerical 50/33 face or
refute an extraction theorem depending quantitatively on endpoint excess.
The control's excess remains 14/165 of secret entropy. The exact comparison
isolates the omitted numerical issue: the endpoint has J/D=8 and r/D=9/2
for the established source tuples, while both verified 8/5 constructions
and the reproduced 13/8 scheme have ratios 1. These are comparison values,
not universal inequalities. A viable next argument must constrain these
quantities using all cyclic participants with a closed, rigorous proof.

Full theorem, exact controls, reviews and research decision:
`notes/unrestricted_sprint_piece9.md`. Stable manuscript preserved; no push.

## 18. Quantitative local problem and nonlinear marginal, piece 10

20 October 2026. **The unrestricted bounds remain 50/33 to 8/5.**
No full endpoint realization, improved lower bound or better cyclic scheme
was established. The paper and stable branch remain unchanged.

Conditioning on E=(X1,X2,X4) gives the known four-participant access structure
UT,VT,UVW on U=X0,V=X5,T=X3,W=X6. Its exact endpoint profile forces
I(U;V|S,T,E)=0 and simultaneous private-pair completions. A local linear-lift
obstruction isolates a common-subspace step that arbitrary variables need
not satisfy. The familiar four-participant 3/2 bound still has slack 1/33.

An actual nonlinear control now realizes ALL endpoint marginal coordinates
on S,U,V,T at scale 33: secret 33 bits, shares 50 bits, UV 84 bits, total
117 bits. It retains privacy, UT/VT decoding and the Markov relation, yet
I(U;V)=16 bits with no nonconstant deterministic common function. Two separate
enumerators verify its elementary blocks and tensor entropy calculation.
This closes a common-part shortcut at the exact numerical marginal. There
is no W, so it is not the full conditional endpoint or a seven-party scheme.

The targeted joint-copy relaxation is exactly feasible even with all 679
Shannon rows and 3,360 specified conditioned atomic Zhang--Yeung rows.
Independent rational checks accept the point; this is only a relaxation
certificate, not an almost-entropic or actual-scheme realization. Separately,
all independent noise padding preserving the qualitative face is classified
by H(Y_A)=min(|A|,5)q, including nonlinear/nonuniform noise.

The next concrete question is whether the full local constraints force
H(W|E)+H(U|E)+H(V|E)+H(S)<=2H(UV|E), equivalently r<=D. This remains
UNPROVED; the endpoint violates it by 7/33 and the F17 comparison saturates
it. A robust/almost-entropic proof or an actual nonlinear W completion would
be useful. Finite compatible biclique/coloring conditions provide a structural
target, without excluding approaching schemes.

Full results, limitations, verification and decision:
`notes/unrestricted_sprint_piece10.md`. No manuscript integration or push.

## 19. Fourth-share compatibility and tensor obstructions, piece 11

20 October 2026. **The unrestricted bounds remain 50/33 to 8/5.**
The proposed universal local inequality Q remains open. Two concrete nonlinear
endpoint cores are now excluded even with arbitrarily coupled fourth shares.

The old core has explicit valid W completions matching 30 of 32 endpoint
coordinates: only W=34 instead of 42 and SW=67 instead of 75 differ. An exact
eight-term Shannon identity proves a sufficient-statistic bound. The old
source supplies the needed statistic, so EVERY coupled W has H(W)<=35,
and every t-fold source has H(W)<=35t. The target needs 42t. This is not
an unjustified sum of single-block maxima.

A different nonlinear core has the same three-share entropy profile but
requires a 49-bit deterministic decoder statistic instead of 33 bits, so
the first proof's hypothesis is not automatic. It also has valid elementary
W completions. A separate exact matrix/norm argument and tensorization give,
for every auxiliary W attached to its fixed UV law,

    I(W;UV) >= (1/2)I(W;U)+(2/3)I(W;V).

The endpoint violates this by exactly 1/3 bit. With the completion equations
it yields H(W)<=40 and H(W)<=40t for all tensors. Independent LDL and all-
principal-minor certificates, separate source enumeration and analytical
reviews verify the proof. Hypercontractivity-ribbon methods are prior work;
the exact application is recorded without a historical novelty claim.

These fixed-source results do not prove Q for all nonlinear schemes or
exclude arbitrary schemes approaching 50/33. A local all-four-group audit
also establishes a precise barrier to substituting more four-variable
entropy inequalities. The next question is whether the full cyclic
conditions force a sufficient statistic or a useful information-ribbon
bound, or permit a source evading both. No exhaustive dichotomy is proved.

Full proofs, scope, failed tests and reproduction:
`notes/unrestricted_sprint_piece11.md`. Manuscript and stable branch unchanged;
all changes local, no push.

## Focused piece 12: global compatibility and research assessment

20 October 2026. No main bound or construction improvement. An exact
polynomial certificate satisfies all 768 specified scalar two-row
agreement/ANOVA nonnegativity constraints for every endpoint alphabet
parameter b>=2. A separate implementation verifies the inverse transforms,
normalizations and signs. This uses an additional uniform exceptional-four
ansatz and supplies no actual joint law, code or almost-entropic realization.

Simultaneous independent completion residuals of the seven authorized bases
are available on the almost-entropic closure by conditional source coding.
However a general truncated-direct-sum polymatroid preserves ANY original
profile and satisfies these residual equalities. The endpoint specialization
passes all 860,175 fifteen-label Shannon rows exactly. Residual availability
alone therefore cannot strengthen that relaxation.

Both actual F17/F101 schemes have the short statistics in every context,
while their conditional common parts refute the proposed strong ordinary
ribbon in every context. The full qualitative conditions alone do not force
that ribbon. Literal original-variable auxiliaries also miss the desired
endpoint statistic budget. A local Shearer bound excludes approximate
deterministic compression of the already excluded alternative core.

The deep review proposes the weaker conjectural local tradeoff
Delta<=3L, with Delta=I(U;V)-I(U;V|W) and
L=I(U;W|V)+I(V;W|U), under all local privacy/completion premises.
It would exclude the endpoint, where Delta=7/33 and L=2/33.
A rigorous stress test of the EXISTING extension method instead yields
Delta<=(k-1)L/2+I(U;V)/k. At the endpoint its optimal k=4 gives equality:
no improvement. Exact coefficient checks and an independent review pass.

The construction counterpart is a compatible four-color cyclic decoder
over nine share symbols, with exact balancing of all fourteen private
projections. A de Bruijn closed-walk description specifies a candidate
family; no decoder seed or balancing weights were found. These are
research targets, not theorems or evidence that 8/5 is universally optimal.
Any future exclusion must cover approaching schemes before improving the
infimum. Full checkpoint and creative assessment:
`notes/unrestricted_sprint_piece12.md` and
`notes/sprint12_creative_independent.md`. The stable paper is unchanged.

## Focused piece 13: robust correlation condition and nonlinear decoder test

20 October 2026. Both recommended directions were initiated. An exact
stochastic-auxiliary argument proves Delta<=C1(U;V)+G, where C1 is the
established minimum tension sum and G explicitly measures the three relevant
independence/privacy defects. The conditional version gives a necessary
liminf C1(U;V|E)/H(S)>=7/33 for profiles approaching the forced endpoint.
Growing alphabets cause no continuity assumption: the finite inequality is
applied before taking limits. Original unsymmetrized contexts require
fourteen-context averaging or balancing first. No contradiction or stronger
bound follows without additional global information on this source quantity.

Two shortcuts fail actual-law checks. Leakage coefficient one is sharp
in genuine stationary tightened source chains of F17/F101, all fourteen
contexts per field. A proposed standalone C1<=3L cap is false for the
existing quaternary nonlinear completion with L=0 and C1>0. The intended
Delta<=3L conjecture remains unresolved. A valid product-block UV criterion
does establish Q with otherwise nonlinear variables, without asserting
that arbitrary sources have this structure.

A concrete four-secret/nine-symbol permutation-product decoder was tested.
A general monodromy proof excludes its entire four-state anchored-action
mechanism, for arbitrary alphabets and weights. A conjugacy-class alternative
also violates singleton privacy by parity. Neither theorem excludes general
nonlinear schemes or improves the main bounds. Independent exact checks
and negative assumption controls pass.

A complete finite weighted rectangle-and-label characterization now expresses
the full local premises as conditions on actual laws, with independent
nonuniform controls. It is not a global or almost-entropic classification.
The next decisive object is a new compatible labeling or a new inequality
using that compatibility, beyond the excluded mechanisms. Full scope and
reproduction: `notes/unrestricted_sprint_piece13.md`. Stable paper unchanged.

## Focused piece 14: actual nonlinear labelings and joint compatibility

20 October 2026. Constructed one new 72-row three-share source with three
secrets, six U/V/T symbols and UV graph K6,6 minus a twelve-cycle. Every
three-share probability, decoder and independence condition is verified.
This core is outside the two earlier supports; it is not a full local or
cyclic scheme. A successful six-label completion would have refuted Q.

Instead, two independently implemented exhaustive fiber checks show no W
completion exists. Across ALL palette sizes 1--6, just 297 compatible matching
triples remain, and every one repeats a UV pair across secrets. The
infeasibility already holds at the support level, so any strictly positive
reweighting of the same 72 rows also fails. Dropping rows, different cores
and coupled tensor copies are not excluded.

Independent classifications also identify two types among 48 normalized
three-secret/four-symbol conditional fibers: 12 extend to four secrets,
36 do not. Both types were allowed in the completion test. This is a small
finite design classification, not a global bound or a claimed historical first.

A reverse construction test develops W fibers and decoder rectangles jointly
under one C6 coordinate/C3 secret shift rule. All 720 pattern/palette choices
and 3,888 filtered joins fail ST Cartesian compatibility, with a uniform-law
Markov defect of at least 1/3 bit. Repeated SUV observations with different
W labels also violate completion, a conflict that positive reweighting
cannot fix. This excludes only that specific development mechanism.
No larger core search was launched.

No new bound, full scheme or resolution of Q/L3. The paper is unchanged.
Full certificates, limitations and reproduction:
`notes/unrestricted_sprint_piece14.md`. Future work needs a genuine joint
compatibility mechanism; more variations of the same failed source are not
a justified route to the unrestricted optimum.
