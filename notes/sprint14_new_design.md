# Sprint 14: a new rectangle core and an exact failure of contextual labeling

20 October 2026. This bounded piece constructed an actual finite probability
core outside the two earlier binary/quaternary supports, then proved that
it admits NO fourth share satisfying the full local premises. No full new
local law, counterexample to Q/L3, seven-share scheme, or improved bound
was obtained. The interval remains `50/33 <= c(5,7) <= 8/5`.

## Why this candidate was worth a bounded constructive test

The old q=8,m=4 cores have a degree-four UV support graph. Their palette
closure can be unusually rigid because its degree equals the number of
secrets. Here use m=3 secrets and q=6 values each for U,V,T. The intended
UV graph has degree four, strictly greater than m:

    G={(u,v): 0<=u,v<6, v!=u and v!=u+1 mod6}.

The missing edges form a twelve-cycle. This graph is connected and is
not either old core. No anchored permutation-product decoder is used.
The candidate uses arbitrary decoder partitions rather than an additive
binary-flag formula: the simple scalar-shift formulas over Z3 give one
side a short statistic and were not pursued.

The positive target was concrete. A W fiber with four U/V/T symbols and
twelve source rows could give six equally likely W symbols. Its entropy
would then be log2(6), and the local interaction difference would be
Delta=log2(9/8)>0. Thus a successful completion would have disproved the
universal Q conjecture. This was a motivation, not evidence of existence.

## The constructed source

The following six rows are the U decoder table f_t and V decoder table
g_t. Columns are the values 0,...,5 of the indicated variable.

| t | f_t(U) | g_t(V) |
|---|---|---|
| 0 | 0 0 1 1 2 2 | 1 1 2 2 0 0 |
| 1 | 2 2 0 0 1 1 | 0 1 1 2 2 0 |
| 2 | 1 0 2 1 0 2 | 0 2 1 0 2 1 |
| 3 | 2 1 0 2 1 0 | 1 0 2 1 0 2 |
| 4 | 0 1 1 2 2 0 | 2 2 0 0 1 1 |
| 5 | 1 2 2 0 0 1 | 2 0 0 1 1 2 |

Give probability 1/72 to every row (s,u,v,t) with

    f_t(u)=g_t(v)=s.

There are exactly 72 such rows. Each secret occurs in 24 rows. Each
U,V,T value occurs in twelve rows. Every decoder cell has size two, so
conditioning on S,T gives independent uniform U,V choices in a 2-by-2
rectangle. Direct exact probability tests verify:

* uniform S on three values; uniform U,V,T on six values;
* U independent of T and V independent of T;
* U independent of V conditional on S,T;
* recovery of S from UT and VT;
* S independent of UV;
* completion of the core from S,U,V.

Every UV edge of G occurs exactly once under each secret and determines
T after the secret is specified. Thus this is an actual three-share
probability core, not a feasible entropy vector. It is NOT yet a source
satisfying the full four-share local premises.

Construction was deliberately small. There are eleven ways to partition
all six U and six V vertices into three disjoint K2,2 rectangles within
G. The first six-resolution multiset that covered every G edge three
times admitted a three-coloring of its rectangles. These colors produced
the displayed tables. No further cores were searched after this one.

## What any valid fourth share would have to look like

Completion by S,U,V forces W to be a deterministic label of the 72 rows.
Consider any positive W label w. Privacy and completion for UW, VW and
TW force its rows to have the following form:

* fixed palettes U_w,V_w,T_w of a common size n;
* for each secret, exactly one row at each value of each palette;
* exactly 3n rows in total, with 1<=n<=6;
* no UV pair used by two secrets, since UVW must recover S.

These support conditions do not use the equality of the 72 source-row
weights. They capture every possible W fiber under ANY strictly positive
reweighting of this same support, independently of how many W labels are
allowed. Weight-balance equations would impose additional conditions,
but no possible support fiber survives even before imposing them.
Randomizing W after fixing a source row would violate completion of the
full source from S,U,V.

For each n, the checker independently enumerates subsets of n rows in
each secret slice having distinct U,V,T values. It groups those partial
matchings by their exact three palettes. A W fiber is possible precisely
when one matching under each secret has the same palettes and their UV
edge sets are pairwise disjoint. This search includes every Latin or
non-Latin pattern; it does not impose the F4 completion pattern or a
specific quasigroup operation.

## Exact outcome: not even one admissible W fiber

| n | Common palette triples | Matching triples tested | Maximum distinct UV pairs | Required UV pairs |
|---|---:|---:|---:|---:|
| 1 | 0 | 0 | — | 3 |
| 2 | 0 | 0 | — | 6 |
| 3 | 8 | 8 | 3 | 9 |
| 4 | 9 | 9 | 8 | 12 |
| 5 | 216 | 216 | 13 | 15 |
| 6 | 1 | 64 | 15 | 18 |

There are only 297 matching triples after the exact palette filter.
Every one repeats a UV pair across secrets. Consequently no positive
W label is possible, and hence no W completion exists for this fixed
core, or for any strictly positive reweighting of its same 72-row
support. There is no need to solve a label exact-cover problem or a
rational weight LP: the set of admissible label classes is empty.
Dropping source rows changes the support and is not covered. Nor is a
tensor-stable obstruction asserted: possible activation by coupled
labels across several copies remains unexamined.

The discovery and independent checker use separate implementations. The
checker reads only the decoder tables, rebuilds the source, checks the
probability conditions by integer marginal identities, and enumerates
all possible fibers using the standard library. It imports neither the
generator nor the discovery matching code. Its JSON certificate lists
the palettes, matching counts and maximum distinct-UV count for every
common palette triple. Runtime is a few seconds on one local process.

## A graph-only restriction, with its precise scope

For n=4, every selected U vertex needs three distinct selected V
neighbors, and vice versa. Hence every selected vertex has at most one
missing neighbor in the induced 4-by-4 graph. Its two missing neighbors
in the full graph require at least one omitted neighbor. There are only
four incidences from the two omitted V vertices, so all four incidences
must go to selected U vertices, each exactly once. Apply the same
argument with U,V exchanged.

Thus the twelve-cycle has no edges between its two omitted U and two
omitted V vertices. Those four omitted vertices form an independent set
that dominates all remaining eight vertices, each exactly once. In the
cycle, consecutive omitted vertices are therefore separated by exactly
two retained vertices: the four positions are spaced three steps apart.
Equivalently, for j modulo three,

    omitted V={j,j+3}, omitted U={j+1,j+4} (mod6).

There are exactly three possible UV palette pairs. Each induced G is
K4,4 minus a matching and has twelve edges. A valid n=4 W fiber would
have to use all twelve edges. The checker independently enumerates the
possible UV palette pairs and confirms this claim.

This graph restriction ALONE does not rule out all decoder tables on G.
The final incompatibility depends on the displayed T decoder tables:
their nine common palette triples each have one matching per secret,
and those matchings together contain only four or eight distinct UV
edges. No statement about every rectangle decomposition on this graph
is claimed.

## What was learned and where this piece stops

The rectangle normal form did produce a new exact core with the desired
independence and completion relations. Its failure is simultaneous
labeling: separately valid core rectangles need not admit even one
fourth-share fiber that both balances private pairs and separates
secrets above UV. We now have a small, explicit negative control for
that compatibility condition, rather than another floating-point
entropy candidate.

This result does not refute Q or L3, does not exclude all m=3,q=6 cores,
and is not a general nonlinear construction barrier. It does not justify
more core variations or a larger search. To move constructively, a new
source should build compatible W fibers and decoder rectangles together,
rather than treating a perfectly good three-share core as evidence that
W can later be attached. The root's parallel fiber classification gives
both the completable and noncompletable n=4 Latin-rectangle types; neither
was omitted here. An actual successful joint design is still missing.

## One bounded W-first joint design, proposed by the root

Before checkpointing, the root proposed a genuinely different mechanism:
start with an already valid W fiber, then develop all six fibers while
trying to obtain the decoder rectangles simultaneously. This is not
another choice of the failed core's decoder tables.

Choose a four-value palette T_0 subset Z6. Index it by i=0,...,3. Choose
one of all 48 normalized three-secret/four-symbol Latin-fiber patterns
(P_s,Q_s), and injections A,B from four symbols into Z6. The twelve base
rows are

    (s,u,v,t)=(s,A[P_s(i)],B[Q_s(i)],T_0[i]).

For w=0,...,5 develop them into the 72 rows

    (S,U,V,T,W)=(s+w mod3,u+w mod6,v+w mod6,t+w mod6,w).

Every row has probability 1/72. The choice of a valid normalized fiber
ensures the private-pair label/completion conditions within each W label
and separation of the secrets above UVW. However, UT/VT decoding and
independence, ST conditional independence, UV privacy, and SUV completion
still need verification across the six labels.

There are fifteen T palettes, 48 fiber patterns, and 360 injections per
side. For a base row set lambda=s-t modulo three. For each lambda there
are four base rows. For UT to decode S independently with the intended
uniform distribution, their differences u-t modulo six must consist
of exactly two values, each twice; the three two-value sets must
partition Z6. Apply the same separate condition to V. If these pass,
U,V conditional independence given ST is equivalent to the four ordered
difference pairs (u-t,v-t) in each lambda being the four distinct points
of the resulting 2-by-2 Cartesian product.

Finally, UV privacy and SUV completion require grouping the twelve base
rows by delta=u-v modulo six: exactly four deltas must occur, and for
each delta the three values s-u modulo three must be 0,1,2 exactly once.
This final condition was specified but never reached by a candidate.

The full bounded test completed all 15*48=720 palette/pattern pairs in
about 1.1 seconds; it did not hit its thirty-second cap. Filtering the
injections separately gave 864 surviving U mappings and 864 V mappings
(counted across the palette/pattern pairs), with 3,888 possible joins.
ZERO joins passed the Cartesian conditional-independence condition.
Consequently no actual source survived to the UV privacy check.

A separately implemented direct-row checker independently regenerated
the 48 patterns, checked the actual 72-row UT/VT marginals rather than
the difference formula, then checked conditional independence through
integer marginal identities on each developed source. It reproduced
the counts 720,864,864,3888 and found failure of ST conditional
independence in all 3,888 joins. It uses only the standard library and
imports neither discovery program. The independent direct-row run took
about seven seconds. The saved JSON includes an explicit first failed
integer conditional-independence identity.

This excludes only the specified uniform one-orbit mechanism, with all
six W labels, the same additive shift w on U,V,T modulo six and the
shift w on S modulo three. It does NOT exclude all C6-covariant laws,
nonuniform orbit mixtures, other development actions, arbitrary W-first
designs, or nonlinear constructions. No additional family was tested.
There is no novel-general-theorem claim: this was a constructive proposal
and an exact bounded countercheck. The promising hypothetical
Delta=log2(9/8) source was not obtained.

The separate review `research_sprint14/review/check_W_first_review.py`
also measures the failure exactly: 2,592 candidates have eighteen binary
matching ST cells and I(U;V|S,T)=1 bit; 1,296 have six matching and twelve
independent cells, giving 1/3 bit. In each matching cell, identical
(S,U,V,T) observations occur with different W labels. Hence SUV completion
fails at support level as well. Keeping positive probability on all these
rows cannot repair this deterministic conflict. The 1/3-bit numerical
minimum is a statement about the specified uniform family; dropping rows,
other weight limits or other decoder designs are not excluded by it.

## Reproduction

```
python research_sprint14/design/build_rectangle_core.py
python research_sprint14/design/complete_rectangle_core.py
python research_sprint14/design/check_rectangle_core.py
python research_sprint14/design/develop_W_first.py
python research_sprint14/design/check_W_first_development.py
python research_sprint14/review/check_W_first_review.py
```

No external optimizer is used. The final independent audit is sufficient
to check the written fixed-core infeasibility claim from the saved
decoder tables. No manuscript files were changed and no commits were
created by this delegated subtask.
