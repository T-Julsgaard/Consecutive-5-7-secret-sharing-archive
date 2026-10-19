# Second piece: secret-dependent affine support switching

**Sprint 4 update:** the four-secret uniform-affine target below is now
proved impossible by an exact entropy-grid/Shannon argument. See
`unrestricted_sprint_piece4.md` and `sprint4_affine_entropy.md`. The original
proposal and its verification criteria are retained here as research
history; larger secret blocks and general nonlinear supports remain open.

Date: 2026-10-20. Status: a concrete construction target and exact verifier;
**no satisfying construction and no bound improvement**. The interval remains
`50/33 <= c(5,7) <= 8/5`.

The first piece excludes compressing the fixed full-support F17 encoder,
retaining that encoder's raw privacy while changing randomness, and replacing
only its secret interpretation. The present mechanism changes the source
support and the actual encoding matrices together. It does not impose a
single common ambient group quotient or use nonlinear graph duality.

## The finite object to construct

Let the seven shares each lie in `F3^2`. Seek four affine subspaces

    C_s = a_s + L_s subset (F3^2)^7,       s=0,1,2,3.

The dealer chooses a uniform secret s and samples uniformly from C_s.
The directions L_s are allowed to differ. Required conditions are:

1. For each of the fourteen maximal private five-sets U, the affine images
   `pi_U(C_s)` are exactly the same for all four s.
2. For each of the seven minimal authorized five-sets A, the four affine
   images `pi_A(C_s)` are pairwise disjoint.

Every linear projection of a uniform affine subspace is uniform on its
affine image: each image point has the same number of preimages, equal to
the size of the projection kernel. Thus item 1 gives exact privacy, even
when the dimensions of the four full source spaces differ. Item 2 gives
zero-error reconstruction. Monotonicity covers all other coalitions.

Such an object would be a fully explicit nonlinear perfect scheme with

    c(5,7) <= log(9)/log(4) = 1.5849625007... < 8/5.

This is an upper bound on its maximum actual alphabet ratio because some
share projections could use fewer than nine symbols. There is no claim
that the required affine spaces exist. They are a finite, precise missing
combinatorial object. A single direction L reused for all secrets is much
more restrictive; changing the four directions is the active mechanism.

## Exact verification without enumerating source points

Represent L_s by row generators B_s. Project these rows and a_s onto a
coalition's coordinates. For two secrets s,t, write B for their stacked
projected generators and d=pi(a_s-a_t).

* Equality of affine images is equivalent to
  `rank(B_s)=rank(B_t)=rank(B)=rank([B;d])`.
* Disjointness of affine images is equivalent to
  `rank([B;d]) > rank(B)`.

Both assertions follow from row-space equality and the elementary coset
intersection criterion. They do not rely on numerical tolerances. The
standalone standard-library verifier
`research_sprint2/nonlinear/check_affine_switch.py` checks these conditions
on all 128 coalitions, including all six secret pairs. Its input consists
of a prime `field`, seven `share_dims`, and four `supports`, each specifying
an `offset` and generator-row `basis`. Redundant basis rows are permitted.
The verifier is a checking tool; its existence is not existence evidence.

The search size remains substantial: there are four potentially different
subspace directions in fourteen coordinates, tied by fourteen simultaneous
five-projection equality constraints. No bounded exhaustive search was
claimed or attempted. Local code switching must preserve all fourteen
private projections while separating all seven authorized ones; a switch
valid for one projection does not suffice.

The regression driver `research_sprint2/nonlinear/test_affine_switch.py`
restricts the existing verified F17 construction to four distinct secrets,
retains its complete uniform randomness, and verifies all 128 coalitions
in this affine-support format. It then makes two secret supports identical
and confirms rejection at every authorized coalition. A separate small
rank test exercises disjoint affine spaces with different directions.
These validate the checker, not the feasibility of the F3 target.

## An attractive preliminary variant that does not work

A superficially simpler proposal was to keep a common vector-linear ramp
inner encoder, embed the secret in a nonlinear outer code C, and let each
authorized coalition recover a different linear image of the encoded
secret. For example, four secrets could occupy four points of F3^3, while
seven authorized maps to F3^2 distinguish those four points.

This cannot beat the optimal linear rate under the following explicit
hypotheses: all masks are uniform independent linear randomness; share
dimensions are fixed; and the secret enters through a common linear
inner encoder. Quotient each coalition's observation by its randomness
image. Privacy says its residual linear secret map is constant on C.
Translate C to contain zero and let V be its linear span; every private
residual map then vanishes on V. Let r be the minimum rank on V of an
authorized residual map. Authorized decoding is injective on C, so
`|C| <= q^r`.

Over a sufficiently large finite extension of F_q, an r-dimensional
subspace W of V simultaneously has trivial intersection with all seven
authorized kernels. Indeed each rank-r map has some nonzero r-minor;
the product of the seven resulting minor polynomials is nonzero, and over
a sufficiently large extension it has a nonzero value. Restricting the
linear secret to W therefore yields a perfect linear scheme with the same
share dimensions and secret dimension r. The established linear lower
bound gives `max_i d_i/r >= 8/5`, whence
`max_i d_i/log_q|C| >= 8/5` as well. Shares with unused dimensions may first
be reduced to their actual image ranks without changing the reasoning:
singleton privacy makes every singleton residual secret map vanish on V,
so each actual singleton alphabet is one affine randomness image, rather
than an arbitrary nonlinear union whose size is being rounded to a rank.

This argument is triage of the proposal, not an unrestricted theorem or
historical novelty claim. It explains why the direction spaces L_s in the
active affine-switching target must genuinely change with s rather than
merely selecting a nonlinear set of cosets of one linear encoder.

## What remains unresolved

No four-space switching object satisfying both projection conditions is
known from this piece. No evidence here decides whether arbitrary nonlinear
schemes beat 8/5. The next construction task would be a structured solution
of the fourteen projection-equality constraints with nonconstant direction
spaces, followed by the seven disjointness tests. The verification package
already supplies a complete acceptance criterion for any proposed answer.
