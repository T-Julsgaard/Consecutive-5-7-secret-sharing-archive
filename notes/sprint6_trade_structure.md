# Sprint 6: reversible private fibers and exact finite endpoint structure

This note audits a structural argument developed jointly with the main
research track. It proves necessary conditions for a **finite scheme
attaining** `50/33`. It supplies neither a construction, an endpoint
contradiction, nor a strict improvement of the infimum. No manuscript
change or historical-priority claim is made.

## A general reversible-private-fiber lemma

Let S be uniform on m secret values. Let C be the positive support of the
full share tuple X. Suppose the scheme is perfect and, for every maximal
private coalition U,

    H(X | S,X_U)=0.

Then every positive U tuple has exactly m extensions in C, one for each
secret, and all m extensions have equal probability. Indeed privacy gives
the same positive probability to that U tuple under every secret; the
displayed determinism gives exactly one extension under each secret.
Recovery by the full participant set makes the m rows distinct.

Join two rows of C when they have the same U projection for some maximal
private U. Let Z label the connected components of this graph. Equal
probabilities along edges show that the unconditional law of X, conditioned
on Z=z, is uniform on its component C_z. Every U fiber is wholly contained
in one component. Thus Z is a function of X_U for **every** maximal private
U, and privacy implies S is independent of Z. Conditioning on Z=z preserves
all private-coalition privacy statements and all recovery statements.

In a component, write D_z=|C_z|/m. Each maximal private U is uniform on
exactly D_z projected tuples, because each U fiber has m rows. Each secret
support has D_z rows as well. This says nothing by itself about uniformity
of smaller projections.

The integer-multiplicity freedom of Sprint 5 is therefore constrained at
the putative endpoint: repeated probabilities can only occur through the
component mixture. This statement uses exact zero conditional entropy;
it has not been proved robust for approximately optimal schemes.

## Why the endpoint mixture must have only one component

Use the already verified universal bound `a=50/33` and forced original
endpoint joint entropy `b=267/33`. Independent dihedral concatenation
turns the universal max-share bound into

    sum_i H(X_i) >= 7 a H(S)

for every perfect scheme, without assuming share symmetry. Any finite
scheme attaining max_i H(X_i)/H(S)=a must therefore have every singleton
entropy a H(S), and equality in this sum.

Apply the sum inequality to each scheme conditioned on Z=z. Secret
entropy is unchanged because S is independent of Z. Averaging gives

    sum_i H(X_i|Z) >= 7 a H(S) = sum_i H(X_i).

Every conditioning loss is nonnegative. Consequently all losses vanish,
and each positive component separately attains equality in the sum.
Dihedrally concatenate each conditioned component. Its singleton ratio is
a, so the forced endpoint profile applies and gives

    H(X | Z=z)=b H(S)

for every component. The same forced joint-entropy equality applies to the
original scheme (joint entropy is invariant under participant rotations).
Since Z is a function of X,

    H(Z)=H(X)-H(X|Z)=0.

Thus the original finite endpoint support is connected and uniform.
This step is essential: the reversible-private-fiber hypothesis alone
does permit nontrivial, nonuniform component mixtures. The exact toy
regression below demonstrates this distinction.

For Gamma(5,7), the endpoint profile gives

    H(X)= (89/11) H(S),
    H(X_U)= (78/11) H(S)

for maximal private U. The private entropy also follows from
H(X)=H(X_U)+H(S), so it does not require symmetry of individual U
projections. With m equally likely secrets, uniformity implies

    D^11 = m^78,
    m=t^11, D=t^78, |C|=t^89

for an integer t, by unique prime factorization and gcd(11,78)=1.
This arithmetic restriction on exact finite attainment does not restrict
the entropy infimum: alphabet sizes may grow, and normalized probability
laws may approach deterministic relations without satisfying them exactly.

## A concrete decoder-gluing target at the endpoint

Gamma(5,7) has maximal private five-sets complementary to nonadjacent
participant pairs, and minimal authorized five-sets complementary to
adjacent pairs. In a positive endpoint support:

* Distinct rows cannot differ in one coordinate. Their common authorized
  six-set identifies the secret. A private five-set inside that six-set,
  together with the now common secret, then identifies the entire row,
  contradicting distinctness.
* Rows differing only at a nonadjacent pair must have different secrets,
  since their common maximal private five-tuple and secret determine
  the full row.
* Rows differing only at an adjacent pair must have the same secret,
  since their common authorized five-tuple decodes it.
* Each nonempty nonadjacent-pair fiber is a matching of exactly m pairs:
  it contains one row of each secret and no repeated coordinate value.

These are simultaneous, finite, combinatorial gluing requirements, not
seven independently chosen local trades. They suggest a structured
nonlinear search through colored matchings and their consistency cycles.
No competitive matching system or proof of its impossibility is supplied
here. The conditions concern the endpoint only and should not be imposed
on general candidate constructions below 8/5.

There is also a useful local consistency control. Let B be an exceptional
four-set whose three five-set extensions are all maximal private sets.
Condition on X_B=b. Because those five-set projections are uniform, each
remaining coordinate is uniform on the same number k_b of symbols. The
conditional full support has m k_b rows. Any two remaining coordinates
determine the third (every six-set determines the full tuple), and each
single-coordinate fiber is a size-m secret matching. In particular k_b>=m.

These local requirements alone are consistent: over any finite field of
odd order k, take r uniform in the field and an independent uniform
secret s from any m-element subset, with m<=k. The three coordinates

    (r, r+s, r+2s)

each have the uniform k-symbol law, any two determine (r,s), and every
single-coordinate fiber has one row per secret. All m k rows have the
same weight. Thus this isolated three-variable slice does not yield an
endpoint contradiction. Its compatibility with the other six overlapping
coalition requirements is an additional problem, not supplied by this
control. In particular the lower requirement k_b>=m does not contradict
the root track's endpoint geometric mean k_b=t^42 with m=t^33 under the
stronger alphabet-ratio attainment assumptions.

## Scope and cautions

The argument does not establish uniformity of all singleton or lower
projections. Thus the Sprint 4 conditional-entropy grid obstruction cannot
simply be applied to this uniform full support. Uniform sampling on a
nonaffine finite set can have nonuniform projected laws and logarithmic
entropies outside a fixed rank grid.

The forced endpoint equations are necessary almost-entropic equations,
but the graph/component proof is a finite probability-law argument.
Replacing exact functions by small conditional entropies would require
a dimension-independent stability theorem that is not supplied. Even an
eventual contradiction for all finite endpoint supports would leave
possible approaching sequences open.

Reproduce the elementary component lemma regression:

    python research_sprint6/trades/check_private_fibers.py

The checker uses a two-out-of-two example with an independent shared
component flag of probabilities 1/3 and 2/3. It verifies perfectness,
reversible private fibers, equal row weights within each graph component,
uniform component secret laws and conditioned privacy. The example has
two components and a nonuniform full law, confirming that endpoint
extremality, rather than the fiber lemma alone, is what removes mixtures.
It does not numerically verify the general entropy argument above.
