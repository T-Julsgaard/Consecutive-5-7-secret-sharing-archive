# Graph constructions and restricted-cover barriers

## Exact 13/8 baseline

Let G be the graph on Z/7 with edges of cyclic distance 2 or 3. Use all seven
rotations of the following multipartite subgraphs:

* B: parts {0,1}|{3,4,5}, a K(2,3), weight 1/8;
* T: parts {0}|{2}|{4,5}, a K(1,1,2), weight 1/4.

B has two edges of distance 2 and four of distance 3; T has three of distance 2
and two of distance 3. Therefore each distance-2 edge has total weight
2/8+3/4=1 and each distance-3 edge has total weight 4/8+2/4=1. Each vertex has
load 5/8+4/4=13/8. This reproduces the published upper endpoint, not a new bound.

An explicit finite scheme avoids relying only on a decomposition theorem.
Take S in F_23^8 and 21 blocks: seven rotations of B once and seven rotations of
T twice. For block j=1,...,21 set t_j=sum(k=0,...,7) j^k S_k. Choose independent
uniform r_j. A vertex in part a of block j receives r_j+a*t_j, with a=1,2 or
a=1,2,3. Any graph edge recovers eight distinct t_j and hence S by Vandermonde
inversion. An unauthorized coalition is empty, a singleton, or a consecutive pair;
in each block it sees at most one distinct masked value. These values are jointly
uniform independently of S, since the r_j are independent. Every vertex receives
13 field coordinates. The generator and full share matrices are
`graph/generate_baseline.py` and `graph/baseline_graph_13_8.json`.

## Exact multipartite-family optimum

`graph/multipartite.py` enumerates all multipartite subgraphs and reduces by
rotation, producing 18 representatives and 13 distinct profiles (v,a2,a3).
The cyclic fractional cover LP is min sum(v*w), subject to sum(a2*w)>=1 and
sum(a3*w)>=1. Exact rational primal and dual enumeration gives 13/8. The dual is
(y2,y3)=(3/4,7/8), meaning every enumerated subgraph satisfies

    6*a2+7*a3 <= 8*v.

The corresponding certificate is `graph/multipartite_certificate.json`.
This proves optimality only within fractional complete-multipartite covers.

## Leaky ideal graph pieces

Gharahi and Khazaei introduced a (lambda,omega)-weighted decomposition that can
allow blocks to reveal some outer code symbols to forbidden coalitions, charging
this leakage against the recovered symbols. Source: *Optimal Linear Secret
Sharing Schemes for Graph Access Structures on Six Participants*,
Theoretical Computer Science 771 (2019), DOI 10.1016/j.tcs.2018.11.007;
primary preprint https://eprint.iacr.org/2017/1232.pdf, Section 3.
The author-uploaded full text was accessible at
https://www.researchgate.net/publication/328949997_Optimal_Linear_Secret_Sharing_Schemes_for_Graph_Access_Structures_on_Six_Participants
on 2026-10-19; the ePrint PDF fetch returned 403 in the web tool.

`graph/leaky_multipartite.py` permits every multipartite graph on any subset of
the seven vertices, including edges of distance 1, and also singleton-OR pieces.
There are 593 representatives modulo rotation. Let a1 count the consecutive
pairs authorized by a block. The LP constraints become sum((a2-a1)*w)>=1 and
sum((a3-a1)*w)>=1. Its exact optimum remains 13/8. The same dual works:

    6*(a2-a1)+7*(a3-a1) <= 8*v.

The exact enumeration covers this family completely. In fact, the following
entropy argument extends the barrier to arbitrary perfect ideal blocks, even
when the block access structure has larger minimal authorized sets. This is a
restriction on a construction technique; it is not a lower bound for arbitrary
secret-sharing schemes for G.

### Lemma: pair profiles of arbitrary ideal perfect blocks

Let S be uniform with entropy d>0, let a perfect block have H(X_v)<=d for every
participant, and first remove all vertices whose singleton is authorized. Let
H be the graph whose edges are the authorized pairs on the remaining vertices.
Every nontrivial connected component of H is complete multipartite.

Proof. An authorized pair ab, together with singleton secrecy and H(X_b)<=d,
gives

    d = I(S;X_b|X_a) <= H(X_b|X_a) <= H(X_b) <= d.

Thus both shares have entropy d and H(X_b|S,X_a)=H(X_a|S,X_b)=0. If ab and bc
are authorized, X_c is consequently determined by (S,X_a), so
H(X_a,X_c|S)=d. If ac is forbidden, perfect privacy gives H(X_a,X_c)=d, and
therefore X_a and X_c determine each other. Call this functional equivalence.

There cannot be a shortest H-path a-b-c-d of length three: ac and bd would be
forbidden, hence X_a is equivalent to X_c and X_b to X_d, making ad authorized
because ab is authorized. A shortest longer path contains such a shortest
length-three subpath. Consequently every two vertices of a connected component
have H-distance at most two. Every missing edge in that component therefore
joins functionally equivalent shares. Functional equivalence is transitive and
cannot join an authorized pair (singletons are forbidden). Its equivalence
classes are exactly the independent parts of a complete multipartite graph. QED.

Now restore the vertices with authorized singletons. Their pair profile is a
single singleton-OR piece, and each has share cost at least one secret unit.
The other pair edges are precisely the disjoint components classified above,
each of whose incident shares also costs one secret unit. Vertices appearing
only in larger minimal authorized sets contribute no pair coverage and may be
ignored for a lower bound on cost. Thus every ideal perfect block's pair
profile is the sum of one singleton-OR profile and disjoint multipartite
profiles, at no larger total cost. Since these pair-edge sets are disjoint,
their a1,a2,a3 counts add exactly. This proves the dual inequality for all
perfect ideal blocks, including nonlinear ones with uniform secret and
alphabet ratios at most one.

### Consequence for all ideal (lambda,omega)-decompositions

Consider any finite collection of ideal perfect blocks, with nonnegative
rational multiplicities. Let lambda be the least authorized-edge coverage and
omega the largest forbidden-pair coverage, with lambda>omega. No symmetry
assumption is needed. There are seven edges in each distance orbit, so

    sum_j (a2_j-a1_j)*w_j >= 7*(lambda-omega),
    sum_j (a3_j-a1_j)*w_j >= 7*(lambda-omega).

The verified per-block inequality gives

    total share load >= (3/4+7/8)*7*(lambda-omega).

The maximum participant load is at least the average total load divided by
seven. Dividing by lambda-omega proves that this decomposition method has
ratio at least 13/8. The baseline attains equality. Hence 13/8 is the exact
optimum for all fractional (lambda,omega)-decompositions into perfect ideal
blocks, including asymmetric collections and blocks with larger minimal sets.
This statement has been derived here from an elementary entropy lemma and the
finite exact dual check; its novelty has not been checked against all prior
decomposition literature.

Here "ratio of the decomposition method" refers to its usual total block-load
formula divided by lambda-omega. For the standard uniform outer MDS/ramp
implementation, this also equals the individual concatenated share cost after
discarding unused coordinates: forbidden-singleton inner shares are independent
of the encoded inner secret and use independent inner randomness; a participant
can receive direct secret symbols in at most omega blocks, and omega<lambda
ensures those outer symbols are mutually independent. The theorem does not
assert a barrier for arbitrary correlated composition of ideal schemes or for
further changes to the construction that fall outside this load accounting.

`graph/verify_ideal_barrier.py` supplies a second exhaustive enumeration, using
direct restricted-growth labels rather than the optimization script's set
partition generator. It checks all 4012 labeled nontrivial multipartite pieces
and all 127 nonempty singleton-OR pieces. The maximum left side of the integer
dual inequality by cost v=1,...,7 is respectively
(0,13,20,32,40,40,46), each at most 8v. The exact resulting artifact is
`graph/ideal_barrier_certificate.json`.

## Six nonideal published weighted blocks

`graph/known_pieces.py` encodes the scalar schemes in Figures 2 and 3 and the
two-secret schemes in Table 5 (I,II,III) and Figure 6 of Gharahi--Khazaei.
It independently calculates each pair's exact secret-information dimension over
F_101 and enumerates all injective placements of six vertices among seven,
modulo cyclic rotation: 720 placements per scheme. The resulting 254 source
profiles, together with ideal pieces, reduce to 349 distinct cost/benefit
profiles. No source profile violates the 13/8 dual inequality. The exact LP
optimum for this enlarged finite dictionary is still 13/8.

This result concerns these six explicit schemes over F_101 and their rotations,
fractional mixtures, and the ideal pieces above. It says nothing about all
six-participant schemes, arbitrary field characteristics, or arbitrary linear
schemes on seven participants. The profile certificate is
`graph/known_pieces_certificate.json`.

## Direct scalar and vector linear weighted-block search

`graph/scalar_piece_search.py` searches arbitrary subspace assignments, with a
fixed secret subspace in an ambient vector space. Every participant
subspace avoids the secret subspace, so singleton leakage is zero. Pair leakage is
computed exactly from intersections with the secret line. The objective is

    6*(a2-a1)+7*(a3-a1)-8*sum(participant subspace dimensions).

A positive objective would yield a block outside the established cover barrier.
The algorithm is randomized exact coordinate ascent, with random and perturbed
ideal seeds; each coordinate update checks all allowed subspaces. It is a bounded
stochastic search, not exhaustive enumeration of seven-participant schemes.
Preserved JSON logs specify the field, ambient dimension, share-dimension cap,
number of restarts, random seed, and best result. Current runs found no positive
objective. Empty blocks are excluded as sole recorded best witnesses by a tie
break favoring nonempty saturation examples.

Completed scopes (seed 20261019 in each):

| Field | Secret dimension | Ambient dimension | Share dimension cap | Restarts | Allowed subspaces |
|---|---:|---:|---:|---:|---:|
| F2 | 1 | 5 | 2 | 1000 | 171 |
| F2 | 1 | 6 | 2 | 10000 | 683 |
| F2 | 1 | 5 | 3 | 10000 | 291 |
| F3 | 1 | 4 | 2 | 10000 | 157 |
| F3 | 1 | 5 | 2 | 20000 | 1291 |
| F2 | 2 | 6 | 3 | 10000 | 1581 |

Every best score was zero, so no improvement resulted. The vector-secret run
took about 98 seconds. Its nonempty saturation witness has share dimensions
(2,2,3,3,2,3,3) and pair-information totals (a1,a2,a3)=(0,10,12).
`graph/verify_piece_search.py` checks all stored best witnesses by an independent
Gaussian-elimination implementation, including singleton secrecy, share ranks,
all 21 pair leakages, and the reported objective.

## Two exact compression obstructions for this baseline

These statements concern the generated F_23 construction only. They do not
bound arbitrary schemes, and do not rule out simultaneously changing the source
space and reducing the individual share spaces.

Write V=F_23^29 for the row-functional space, S for the eight-dimensional secret
row space, and U_i for the thirteen-dimensional participant row spaces.
`graph/baseline_rigidity.py` verifies the following data exactly and preserves
`graph/baseline_rigidity_certificate.json`:

* Distance-2 pair sums have dimension 25; distance-3 pair sums have dimension 26.
* For each i, the projections of S onto U_i along each of its two distance-3
  neighbor spaces together span all of U_i (dimension 13).
* Every adjacent-pair sum A_i=U_i+U_(i+1) has dimension 21 and S+A_i=V.
* The intersection of all seven A_i is zero.

First, fixed-source local linear postprocessing cannot reduce any U_i while
preserving reconstruction. Indeed, for distance-3 neighbors i,j, the sum is
direct, so each s in S has a unique decomposition s=u_i+u_j. If proper subspaces
U'_i<=U_i still reconstruct S with every relevant neighbor, they must contain
all these uniquely required projections. Their span is U_i, a contradiction.

Second, a global quotient q:V->V/K, with all share images q(U_i) retained,
cannot preserve both the eight-dimensional secret and privacy unless K=0.
Preserving secret dimension means K intersects S trivially. Given any k in K,
the direct sum S+A_i=V supplies a decomposition k=s+a. Privacy in the quotient
requires q(S) intersect q(A_i)=0. Hence q(s)=-q(a)=0, so s lies in K intersect S
and must be zero. Thus k lies in every A_i, whose intersection is zero.

The first obstruction rules out simply compressing each participant's existing
thirteen coordinates. The second rules out simply imposing global linear
source relations while retaining all original share images. Their simultaneous
combination needs a separate analysis and is explicitly left open.

## Reproduction

Run, using Python with NumPy available:

    python graph/multipartite.py
    python graph/generate_baseline.py
    python graph/leaky_multipartite.py
    python graph/known_pieces.py
    python graph/scalar_piece_search.py --field 3 --ambient 4 --max-share 2 --restarts 10000
    python graph/verify_piece_search.py
    python graph/verify_ideal_barrier.py
    python graph/baseline_rigidity.py

The first four experiments use only Python's standard library. The scalar-piece
stochastic search additionally uses NumPy.

## Equality rigidity of the ideal decomposition objective

The independent enumeration in graph/optimal_cover_rigidity.py checks all 4012
multipartite components and all 127 singleton-OR profiles. Exactly fourteen
labeled components, in the two baseline rotation types, have zero dual slack;
none authorizes a distance-1 pair. Every singleton-OR profile has positive slack.

If the additive objective attains 13/8, each positive-weight component must be
tight, so omega=0. Normalize lambda=1. Equality in the summed dual forces all
fourteen edge coverages to be 1 and all participant loads to be 13/8. The exact
certificate supplies a rational L with L*A=I_14 for these edge/load equations,
and L*b equals weight 1/4 on all K_(1,1,2) rotations and weight 1/8 on all K_(2,3)
rotations. Thus those aggregate profile weights are unique. In fact the last
seven columns of L vanish, so the edge equations alone are invertible.

This classifies the reduced pair-profile mixture, not the underlying linear
or nonlinear implementations. Zero-cost irrelevant pieces and splitting an
identical piece do not affect the conclusion. Independent adversarial review,
including a second enumeration and direct rational matrix multiplication,
is preserved in notes/optimal_cover_review.md.
