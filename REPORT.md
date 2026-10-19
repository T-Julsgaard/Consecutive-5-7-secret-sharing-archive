# Research checkpoint: 2026-10-19

**The strongest verified finding is a barrier to lower-bound methods:** the
explicit 3/2 polymatroid satisfies every universally valid homogeneous
four-variable entropy inequality, with arbitrary overlapping groups and
arbitrary common conditioning. The same point admits exact Shannon extensions
for all 523 grouped single-copy cases modulo cycle symmetry. None of these
witnesses is claimed to be a probability distribution.

**A construction-method barrier is also proved:** the standard additive
objective for fractional (lambda,omega) decompositions into perfect ideal blocks
has optimum 13/8 for complement(C7), including asymmetric collections, nonlinear
ideal blocks, and larger minimal authorized sets. It excludes partial leakage
of a block secret, arbitrary correlated compositions, and custom compression.
The classification lemma is classical; novelty of this application is unclaimed.

The published interval **3/2 <= c(5,7) <= 13/8 is reproduced**. An explicit
13/8 vector-linear construction for the original seven-participant structure
passes exact reconstruction/privacy checks for all 128 coalitions. No improved
unrestricted bound or exact solution is claimed at this checkpoint. Research
is continuing. Separately, the prior linear interval is [8/5,13/8]. The 8/5
lower bound follows from the induced graph complement(P6)=Gamma_93 and linear
duality, and is independently reproduced by a 57-term rational common-information
certificate. This does not improve the unrestricted interval.

## 1. Established prior results reproduced

The definition uses finite alphabet cardinalities and an infimum over perfect
schemes, as in Herranz--Saez, Definitions 2--7. With a uniform secret,
H(S)=log|S| and H(X_i)<=log|S_i|; entropy lower bounds therefore apply to the
requested cardinality ratio. The paper's Proposition 2 and Theorem 7 give
the uniform lower bound 3/2. The upper endpoint 13/8 is stated after Theorem 9;
the paper does not display its covering there. The reconstruction here supplies
that certificate and explicit matrices.

The dual is the graph access structure of complement(C7): its minimal sets are
the 14 nonconsecutive pairs. This is checked independently for all 128 sets.
Only linear complexity is transferred through duality (paper Lemma 3).

The graph construction over F_23 uses secret dimension 8, 21 independent random
coordinates, and 13 coordinates per participant. It consists of seven rotated
K_(2,3) blocks and fourteen rotated K_(1,1,2) blocks. Each edge recovers eight
distinct Vandermonde encodings of the secret. Orthogonal-code duality produces
the original structure with secret dimension 8, 62 independent random
coordinates, and the same share lengths. See the two JSON matrices, the
construction generator, and certificates/baseline_verification.json.

## 2. New verified work and structural results

The exact symmetric Shannon optimum is 3/2. A 17-variable,74-inequality LP has
a rational primal and matching 12-term dual. The independent checker rebuilds
the inequalities and checks all 256 secret/share entropy sets. Thirty-four
additional exact coordinate certificates determine the symmetric optimal face:
all orbit values are fixed except h({0,1,3,5}) in [23/4,6], with H(S)=1.
At an attained maximum entropy ratio 3/2, all triples of participant shares
must be mutually independent: their averaged entropy saturates each triple's
subadditivity upper bound, forcing saturation before averaging too. Alphabet
equality additionally forces every share to be uniform. These conditions
exclude neither attainment nor an approaching family.

The explicit point with h({0,1,3,5})=23/4 passes 276,376,329 exact integer
conditioned Ingleton tests, covering 17^8 normalized raw group substitutions.
The scan and its coverage were independently reimplemented. Every resulting
four-variable projection is in the Shannon-plus-Ingleton cone, which the
primary four-variable cone theorem places inside the closed entropic cone.
Continuity therefore proves that every valid homogeneous four-variable
entropy inequality passes, including infinite families and overlapping groups.
Ingleton is used to locate the relaxation point in that inner cone; it is not
assumed valid for arbitrary distributions. See notes/non_shannon_literature.md
for the full proof, citations, closure audit, and the specified 2026 five-variable
MEM-family consequence. Other five-variable inequalities remain open.

For every nonempty disjoint original-variable group pair (C,K), one aggregate
conditional copyZ has an exact 9-variable Shannon extension of the SAME point:
h(Z,B)=h(C,B) for B subset K and I(Z;all originals | K)=0. The separate integer
checker verifies all 523 dihedral orbits, every elemental inequality, all copy
identities and complete coverage. See copy_extensions/fixed_point_results.json.
This rules out those single-copy LPs and separate-extension conjunctions,
not joint multi-copy constructions with cross-auxiliary entropies.

All 435 disjoint ordered AK pair orbits with at least two original variables
in the left group also admit exact extensions of that
same point, with every subset equality in the strong pair AK formulation.
The separate standard-library checker verifies all nine-variable elemental
inequalities and complete orbit coverage. This excludes the recorded disjoint
pair extensions, not overlapping, conditioned, or joint/iterated AK methods.
The seeded two-copy search examined 154 cases in 180 seconds without a
numerical obstruction. It has no exact feasibility certificate and supplies
only bounded exploratory evidence.

An exact cover-family barrier has been computed: fractional decompositions of
complement(C7) into complete multipartite graph pieces have optimum 13/8.
The dual edge-orbit prices are 3/4 for distance 2 and 7/8 for distance 3.
Exhaustive enumeration checks every complete multipartite subgraph on these
seven labeled vertices. This is an exact result about a restricted construction
family, not a lower bound for arbitrary or all linear schemes. Its mathematical
novelty has not been established. A separate enumeration checks all 4012 labeled
multipartite pieces, including forbidden consecutive edges, and 127 singleton-OR
pieces. Each obeys 6*(a2-a1)+7*(a3-a1)<=8*cost, where a_j counts pair authorization
at distance j. An entropy lemma reduces every perfect ideal block's pair profile
to such pieces without increasing cost. Summation proves the broader additive
ideal (lambda,omega) decomposition optimum 13/8. See notes/graph.md and its separate
adversarial review notes/ideal_barrier_review.md for the precise scope.

Exact certificates also obstruct two narrow compression operations on the
particular baseline: proper local linear postprocessing alone, or a
secret-injective source quotient alone retaining each full share image. The
resumed research also rules out combining these operations on one baseline
copy with the same secret subspace. New arrangements and general operations
mixing vectorized copies remain outside the result.

## 3. Candidate arguments with gaps

The unrestricted optimum remains unresolved. No joint distribution realizes
the displayed polymatroid here. The graph track's conjectural cyclic weighted
pair-information rank inequality could prove linear complexity 13/8, but has
no proof. Finite searches support it only within their recorded scopes. Larger
common-information, AK and joint-copy experiments are recorded separately;
none is promoted to a theorem without independent exact checking.

## 4. Computational evidence and scope

Core standard-library tests pass, including exhaustive tiny-distribution checks,
known valid schemes, intentional privacy/reconstruction failures, vector partial
leakage, and duality. Both baseline matrices pass all 128 exact rank checks.
The Shannon, optimal-face, graph common-information 8/5 and 523 single-copy
certificates all pass their independent exact checkers. Six specified published
weighted blocks over F_101, with 720 embeddings each modulo rotation, cannot
improve the dictionary objective. Seeded coordinate searches over F_2/F_3 include
scalar and two-dimensional secrets; no improvement was found. Every saved
best witness has an independent rank check. Exact field, dimension, rank cap,
seed and restart scopes are recorded in notes/graph.md and graph/*search*.json.
These are not exhaustive searches over schemes.

## 5. Failed approaches

Shannon plus all grouped/common-conditioned homogeneous four-variable entropy
inequalities cannot improve 3/2. The specified single-copy family also cannot
remove the displayed point. Ideal-block additive decompositions cannot improve
13/8. These are method barriers, not a solution of the target problem.

A first rational reconstruction of numerical copy output failed its exact
check; tighter solves repaired the export. An initial guess that all authorized
baseline pair ranks were 26 was false: distance 2 gives 25, distance 3 gives 26.
The corrected rigidity proof uses only distance 3. Neither failed guess was
used as a theorem.

## 6. Next steps

Seek intrinsically higher-variable entropy obstructions and carefully chosen
joint-copy/AK extensions; avoid further four-variable catalogues. For linear
schemes, attack the conjectural cyclic rank inequality or partial block-secret
profiles outside the ideal barrier. Expand construction searches deliberately
in new fields, dimensions or structural families. Any improvement still needs
an independently checked exact proof or all-coalition construction certificate.


## Final equality-rigidity and joint-copy checkpoint

Independent review confirms a sharper ideal-decomposition result. Only the
baseline's two block types have zero dual slack; all singleton-OR pieces have
positive slack. At an optimum, omega=0 and every authorized-edge coverage is
tight. An exact rational left inverse proves the edge equations uniquely force
weight 1/4 for each K_(1,1,2) rotation and 1/8 for each K_(2,3) rotation, after
normalizing lambda=1. The participant loads then equal 13/8. This uniqueness
concerns aggregate pair-profile weights in the additive perfect-ideal model,
not the underlying share matrices or all secret-sharing schemes. The separate
review is notes/optimal_cover_review.md and the exact artifact is
graph/optimal_cover_rigidity_certificate.json.

Jointly copying two separate original singleton variables was tested over all
152 dihedral/swap orbits with disjoint nonempty conditioners, allowing the
secret among the copied variables or conditioner. All were numerically feasible
at 3/2 in 125.5 seconds. No exact extension witnesses were extracted; this is
bounded exploratory evidence. The earlier 154-case sequential-copy experiment
and this joint-copy experiment are distinct.

## Resumed research: combined compression obstruction

The previously open combination of a source quotient and local compression is
now excluded for one copy of the explicit F_23 baseline, preserving its secret
subspace. The new certificate verifies that the five adjacent-pair share sums
avoiding any chosen participant have zero intersection. The prior linear 8/5
bound and cyclic concatenation force the total output rank to be at least 90,
whereas the original total is 91. A reduction would therefore affect exactly
one participant. Privacy of the five untouched pairs forces the quotient
kernel to zero, after which the existing local projection-span obstruction
rules out the last one-coordinate reduction. The full proof and limitations
are in notes/baseline_round2.md. An independent exact checker verifies all
finite-field prerequisites; no improved c(5,7) bound follows.
