# Sprint 12: independent strategic assessment

20 October 2026. This is a research plan and critical review, not a new
bound or construction. The unrestricted interval remains
`50/33 <= c(5,7) <= 8/5`. The stable manuscript should remain unchanged.

## What the new barriers actually say

The all-alphabet scalar two-row agreement/ANOVA certificate and the
independent-residual truncation extension are reasons to stop enlarging
those particular models. They do not establish an almost-entropic point,
a distribution, or a code. Neither encodes how several actual decoder
fibers and their conditional laws coexist. The next useful proof mechanism
must exploit that missing coexistence, or establish a genuinely new
five-or-more-variable information inequality. The next construction must
change joint support and decoder fibers: fixed-encoder compression,
reweighting, and the two old local cores have already been dealt with.

There is no justified basis for assuming that the answer is 8/5. In
particular, none of the mechanisms below is evidence that its proposed
lemma is true.

## 1. Preferred proof target: a weaker, leakage-sensitive substitute for Q

In one contracted context use the established variables S,U,V,T,W and
premises from `sprint11_inequality.md`: minimal authorized sets UT, VT,
UVW; all other pairs private; completion by S and a maximal private pair;
U independent of T; V independent of T; and I(U;V|S,T)=0. Suppress the
common conditioner E. Define

    Delta = I(U;V) - I(U;V|W),
    x = I(U;W|V),  y = I(V;W|U).

Instead of insisting immediately on the unproved Q, which is Delta<=0,
test the strictly weaker proposed implication

    L3: Delta <= 3*(x+y).

At the local endpoint, in integer units with H(S)=33,

    Delta=7, x=y=1.

Thus L3 would already exclude this point, with slack -1 in those units.
Both known fixed nonlinear cores pass: the old core's statistic argument
gives Delta<=0 for every admissible W; the alternative core's two oriented
hypercontractive bounds give Delta<=min(2*x+3*y,3*x+2*y), hence at most
(5/2)*(x+y). These facts do NOT prove L3 for other sources.

The root's subsequent stress test, independently audited here, shows
that simply reusing the established approximate Double Markov extension
does not prove L3. Its sharp elementary leakage estimate is
I(K;W)<=H(K|U)+H(K|V) for K determined by UV. Retaining the exact chain
rule and applying the existing extension with lambda=1 gives

    Delta <= (k-1)*(x+y)/2 + I(U;V)/k.

At the endpoint this is k-1+16/k, with unique integer minimum 7 at k=4:
it exactly saturates the endpoint. This is the old universal-gap
mechanism in local notation, not a new method or a stronger bound. L3
therefore needs an additional ingredient, for example the UW/VW privacy
and completion conditions unused by that elementary estimate. See
`sprint12_leakage_stress_test.md` for the root's detailed stress test.

The possible new mechanism is a *secret-leakage constrained tension
region*. The ordinary region of tension records, for auxiliaries A, the
triple

    (I(V;A|U), I(U;A|V), I(U;V|A)).

Here it must additionally record I(S;A,T), I(S;A,U), I(S;A,V), all zero
when A=W is an admissible share. This matters: a common U,V statistic in
the genuine F17 source defeats a source-uniform ordinary strong ribbon,
but can reveal secret information when combined with T. Ignoring this
leakage coordinate repeats the invalid unconditional-ribbon proposal.
The region-of-tension literature supplies an operational framework, not
a ready-made theorem for this access structure. In particular no secure
sampling protocol or monotonicity reduction has yet been constructed.

**Decisive next lemma:** prove or disprove L3 under every listed local
premise. A counterexample would be useful because it would distinguish
the full local target from the two unusually rigid cores. Begin with
exact finite distributions satisfying the premises, rather than only an
entropy table. If proposing a secure-sampling reduction, exhibit the
actual views, setup, protocol, and privacy guarantees before invoking a
monotone.

**Why this escapes the barrier:** it no longer requires a short
deterministic statistic, a universal UV spectral gap, or a four-variable
inequality. It asks for a weaker tradeoff sensitive to the missing
secret/privacy structure. This is still a difficult unproved
five-variable conditional inequality, not a claim that the existing copy
models will now solve it.

**Fast adversarial tests:** the actual F17 scheme in every rotated
context; both old nonlinear cores with all admissible completions; the
known common-UV auxiliary after dropping TW privacy, which must be
rejected by the premises; and any small perfect local scheme generated
without the chosen core formulas. Audit every completion and conditional
independence exactly.

**Stop criterion:** if a finite exact counterexample to L3 satisfies all
premises, abandon L3. If the only attempted derivation replaces mutual
information by common deterministic information, assumes a short decoder
statistic, or uses an ordinary ribbon irrespective of T, stop that
derivation immediately. Do not merely enumerate more instances of the
two excluded cores.

## 2. Essential robustness requirement and a global decoder-algebra route

A local finite-distribution conditional inequality does not automatically
exclude an approaching sequence. Conditional inequalities can behave
differently on entropic and almost-entropic vectors; this is an actual
theorem-level issue, not a numerical precaution.

Let E_i,U_i,V_i,T_i,W_i be the seven rotations of the contracted context,
and write delta_i for the conditional version of Delta. Set

    D = 33*(sum_i H(X_i)/7) - 50*H(S).

The established universal lower bound, together with cyclic balancing by
independent products of rotated schemes, gives D>=0. At the verified
symmetric endpoint H(S)=1, each delta_i=7/33 and D=0. Two precise useful
targets are:

* prove the proposed conclusion on the CLOSED almost-entropic endpoint
  face, using only implications whose validity under limits is justified;
* or prove a source-uniform quantitative inequality such as
  `sum_i delta_i <= K*D` for some finite explicit constant K, under the
  perfect secret-sharing constraints.

These are proposed targets, not established inequalities. The second is
stronger than merely excluding the exact endpoint. It would yield a
rigorous gap after combining its certificate with the known endpoint-face
relations. It would not automatically give the full value 8/5. A proof
of 8/5 still requires an optimal supporting inequality or a further
argument that reaches that value.

For a mechanism, use conditional-expectation projections P_A onto
functions of X_A and P_S onto functions of S on the actual probability
space. Authorized recovery gives P_A P_S=P_S; privacy gives
P_B P_S=P_empty. Inclusion gives P_A P_B=P_A when A is contained in B.
Conditional independence gives commuting-square identities such as
P_(AC) P_(BC)=P_C. All seven contexts live on ONE probability space.
Products of several projections encode multi-row conditional-law
compatibility absent from separate scalar agreement counts.

**Decisive next lemma:** identify a specific product-of-projections or
decoder-fiber identity involving overlapping contexts which cannot be
reduced to the already certified pairwise collision/ANOVA data, then
derive an entropy or dimension inequality from it. Without this identity,
a larger semidefinite program is just another unsupported search.

**Fast adversarial test:** verify the proposed identities directly on
small genuine controls and F17 fiber descriptions. Never assume that
conditional expectations for different coordinate sets commute. A
permutation transport between private fibers need not be path independent.

**Stop criterion:** if the proposed inequality depends only on the same
scalar norms or reproduces the independent residual truncation rules,
the existing exact witnesses already explain why it cannot work. If it
only excludes exact uniform finite supports, record endpoint
nonattainment; do not call it an infimum improvement. Projection ranks
measure support cardinality, not Shannon entropy for arbitrary laws, so
a trace/rank calculation needs its own limiting or alphabet argument.

## 3. Preferred construction seed: compatible cyclic decoders first

Four secret values and at most nine symbols per participant would give

    log(9)/log(4) = 1.5849625... < 8/5.

The old uniform affine F3 supports at this alphabet have been excluded.
Arbitrary nonlinear, nonuniform conditional laws have not. Piece 5
already supplied weighted-trade and exact balancing tools; describing
those tools again is not a new construction idea. The missing object is
a compatible decoder seed.

One concrete scaffold is a colored de Bruijn graph. Let Q have nine
symbols. Vertices are four-tuples over Q, and a five-tuple
(a,b,c,d,e) is the edge from (a,b,c,d) to (b,c,d,e). Choose a partial
edge coloring d:Q^5 -> {0,1,2,3,unused}. For a seven-tuple z define

    C_s = {z : d(z_i,z_(i+1),...,z_(i+4))=s for every i mod 7}.

Thus rows are monochromatic length-seven closed walks, with a specified
starting coordinate. This couples all seven authorized decoders before
choosing probabilities. The graph has 9^4 vertices and 9^5 edges; this
count is a description of the scaffold, not a proposal to enumerate
every coloring.

**Exact sufficient construction lemma:** if nonnegative rational weights
w_s on C_s, each summing to one, have the same projection on EVERY
maximal private five-set for every s, then choose S uniformly from four
values and sample z with law w_S. Every authorized consecutive five-set
decodes S using d; equal maximal-private projections imply all required
privacy by marginalization. The resulting scheme has ratio at most
log(9)/log(4). This lemma follows directly from the access definition and
does not assume distinct-row uniformity, affine support, or linear duality.

This cyclic decoder family is a candidate restriction, not a universal
normal form at nine symbols. An infeasible family of colorings would not
exclude arbitrary nonlinear schemes. The acceptance test, however, is
complete for any candidate supplied in this form.

**Decisive next object:** a structured, nontrivial edge coloring with four
nonempty C_s that survives exact balancing of all fourteen private
projections. Supply the coloring rule, then solve its rational weight
problem; do not launch a blind search of all edge colors or merely copy
an additive decoder. A rule that looks locally nonlinear but amounts to
relabeling existing linear encoder outputs does not escape the known
compression barrier.

**Fast adversarial test:** the fourteen full private five-projection
tables, not only privacy of consecutive four-tuples or singleton shares.
This is precisely where a tempting cellular-automaton or sequential
construction can authorize unintended coalitions. If exact balance fails,
produce the balanced-score Farkas certificate already developed in Piece
5, identifying which private projection obstructs the seed.

**Stop criterion:** reject a seed immediately for an authorized decoder
collision or a failed private projection. If there is no structural seed
after a bounded attempt, do not spend the sprint scaling an unmotivated
MILP. Pivot back to the proof target. A nonlinear nine-symbol code would
be a major discovery; the scaffold itself is not one.

## 4. A separate constructive stress test: support switching at 8/5

A second construction route is a genuine support switch starting from an
8/5 scheme. It must alter the authorized decoder partition, not merely
the probability weights or symbol names within fixed encoders. A precise
acceptance target is an additional secret color at fixed participant
alphabets, with old colors allowed to deform and all private projections
balanced again. Even one extra color would improve the ratio.

There is an elementary warning. F17 has full independent authorized
five-coordinate projection. Its existing decoder labels every possible
authorized observation. Keeping all those old supports unchanged leaves
no authorized observation for a new color. Any new color must remove
old authorized fibers as part of the same coupled switch. Infinitesimal
reweighting while retaining all old positive supports cannot do this.
This is compatible with the stronger pre-existing fixed-encoder barrier.

**Decisive next object:** an explicit finite switch that simultaneously
changes the seven decoder partitions and preserves all fourteen private
projection measures. Test it before attempting any alphabet gain. A
switch that only creates another equivalent 8/5 scheme may be a useful
seed, but is not a bound improvement.

**Why it escapes the barrier:** the joint support and decoder fibers
change. **Fast test:** exact recovery and private-margin equations before
any entropy computation. **Stop criterion:** abandon switches that are
only coordinate relabelings, preserve all old authorized supports, or
reduce to the already excluded fixed-encoder operation.

## Priorities and literature checks

The preferred proof step is the explicit weaker L3 conjecture, with a
global or closed-cone robustness audit built into its statement. The
preferred construction step is a decoder-compatible nonlinear seed whose
private projections can be certified exactly. The de Bruijn scaffold
makes that seed's simultaneous compatibility requirement concrete. The
projection-algebra route is promising only after identifying an actual
new identity; it is not permission to run an arbitrary larger SDP.

Primary sources checked for this assessment:

* Kaced and Romashchenko, *Conditional Information Inequalities for
  Entropic and Almost Entropic Points*, IEEE TIT 59(11), 2013,
  https://arxiv.org/abs/1207.5742 . They establish that conditional
  inequalities can differ in whether they hold for almost-entropic
  points. No automatic robustness claim is justified here.
* Prabhakaran and Prabhakaran, *Assisted Common Information with an
  Application to Secure Two-Party Sampling*, IEEE TIT, 2014,
  https://arxiv.org/abs/1206.1282 . Their tension region generalizes
  common information and bounds secure sampling through a protocol
  monotonicity theorem. Applying it here requires a new valid reduction.
* Herranz and Saez, *(k,n)-Consecutive Access Structures*, 2025,
  https://link.springer.com/article/10.1007/s10623-025-01651-7 . Its
  introduction explicitly warns that earlier cellular-automaton ideal
  schemes authorize additional nonconsecutive sets. A CA or de Bruijn
  representation alone therefore proves none of the needed privacy.

No claim of novelty is made for de Bruijn coding, tension regions,
conditional-expectation methods, weighted trades, or support switching.
The proposed L3 implication and the concrete seed search remain open
research targets. No manuscript theorem or main bound should change on
the basis of this assessment.
