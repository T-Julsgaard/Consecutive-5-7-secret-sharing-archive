# Piece 12: global two-row support geometry and an exact scalar barrier

This note investigates the complete seven-coordinate support, rather than
another fixed local nonlinear core. No new bound, construction, or endpoint
exclusion is established. The distinction between an actual code and a
feasible table of scalar necessary constraints is essential below.

## Exact finite alphabet-endpoint geometry

Under exact finite ALPHABET-ratio attainment at 50/33 with uniform secret,
the established endpoint theorems imply, for an integer b>=2,

    alphabet per coordinate Q=b^50, uniform full support size N=b^267,
    secret alphabet m=b^33, each secret slice size N_s=b^234.

Every authorized five-coordinate projection is the full independent product
of size b^250. Its fibers therefore have size a=b^17 and keep the secret
fixed. Every maximal private five-coordinate projection has b^234 values,
with a size-m fiber containing exactly one row of every secret. Every six
coordinates determine the full row. Consequently each two-erasure fiber
is a matching: two distinct rows in it differ in BOTH omitted coordinates.

Each row therefore has exactly

    7*(b^17-1) + 14*(b^33-1)

neighbors at Hamming distance two. Adjacent-coordinate changes preserve
the secret; nonadjacent-coordinate changes change it. These are exact
counts for those fibers, not counts of arbitrary Hamming neighbors in a
full Cartesian ambient space.

There are no triangles in the secret-preserving distance-two graph that
span different authorized-pair fiber cliques. Indeed three distinct
distance-two changes can close a triangle only if the omitted coordinate
pairs are identical or are the three edges on three coordinates. The
seven-cycle has no triangle, and two adjacent-cycle edges on a three-vertex
path would force the third, nonadjacent pair to preserve the secret, which
is forbidden. Thus a row's authorized neighborhood is seven disjoint
cliques of size b^17-1 with no edges between them. This elementary local
restriction does not produce a useful size bound at the endpoint scales.

In particular it would be invalid to infer a low-entropy common invariant
by summing seven fiber dimensions or by treating nonlinear update maps as
commuting linear subspaces. Connectivity or mixing of these update graphs
also remains a separate question; the previous genuine-scheme controls
already warn against qualitative inference alone.

## A finite, explicitly specified scalar relaxation remains feasible

The natural next test is whether exact agreement counts and nonnegative
squared Fourier energies already contradict the full endpoint table. They
do not. An exact polynomial certificate works for EVERY integer b>=2.

Let h(A) be 33 times the already verified normalized endpoint entropy on
participant set A, with h(empty)=0. Thus h(full)=267. Choose the candidate
collision table

    c(A)=b^(-h(A)),
    c_s(A)=b^(-h(A)+33*1_authorized(A)).

Here c is the probability that two independently sampled full-support
rows agree on A. The second table corresponds to independently sampling
two rows in a common secret slice. For every exceptional four-set this
choice assumes a uniform projection on b^192 values. THAT IS AN ADDITIONAL
CANDIDATE ANSATZ, not a consequence of the entropy theorem. It is a useful
stronger candidate to test, but no actual joint law is supplied.

For every T subset of the seven participants, define the polynomial
partner counts

    a(T)   = sum_(A superset T) (-1)^(|A|-|T|) b^(267-h(A)),
    a_s(T) = sum_(A superset T) (-1)^(|A|-|T|)
                                      b^(234-h(A)+33*1_authorized(A)).

These are the exact agreement-set counts per starting row under the
candidate uniform-projection ansatz. The cross-secret count is a(T)-a_s(T),
NOT a(T)-m*a_s(T). Their sums are respectively N,N_s,N-N_s. The numbers
of ordered row pairs multiply these counts by N, including for same-secret
pairs: each of the N starting rows has N_s same-secret partners.

Every one of these 384 partner-count polynomials is nonnegative. Moreover
the table recovers exactly the required support restrictions:

* full agreement has one partner (the row itself);
* six-coordinate agreement has no distinct partner;
* five-coordinate agreement on an authorized set has b^17-1 distinct
  partners, all with the same secret;
* five-coordinate agreement on a private set has b^33-1 distinct partners,
  all with different secrets.

Thus these exact scalar Hamming counts and their secret-color split do not
already contradict the endpoint.

## All subset ANOVA energy constraints also pass

Use the uniform product reference law on Q symbols per coordinate. If a
joint probability law existed, its marginal density would have squared
L2 norm Q^|A| c(A). Orthogonal ANOVA decomposition would require

    e(T)=sum_(A subset T) (-1)^(|T|-|A|) b^(50|A|-h(A)) >=0.

For the within-secret density the analogous table is

    e_s(T)=sum_(A subset T) (-1)^(|T|-|A|)
                                  b^(50|A|-h(A)+33*1_authorized(A)).

The averaged squared ANOVA norm of secret variation would be e_s(T)-e(T),
by the Hilbert-space conditional-expectation identity. All 384 quantities
e,e_s,e_s-e are nonnegative. The required zero constraints also hold:
secret variation vanishes on every private support T, and the full law's
nonconstant ANOVA components vanish on every subset of an authorized five-set.

These are scalar sums of squared coefficients, not individually specified
Fourier coefficients, phases, or a complete PSD matrix of multiple codewords.
No claim of exhausting every possible Delsarte or semidefinite constraint is
made. The exact result covers precisely the displayed 768 nonnegativity rows
and their stated linear/zero/count identities.

## Exact certificate, without a numerical search

Each entry is an integer polynomial in b. The checker substitutes b=t+2
and verifies that EVERY resulting coefficient is a nonnegative integer.
This gives a finite exact proof of nonnegativity simultaneously for all
real b>=2, hence every allowed integer b. There is no floating-point
feasibility claim or extrapolation from one tested alphabet size.

The saved JSON lists all polynomials. The checker independently rebuilds
the access rule and dihedral orbit map and reads only the already verified
endpoint fractions. A full run is less than one second on the local runtime.

    python research_sprint12/support/check_collision_relaxation.py
    python research_sprint12/audit/check_collision_certificate.py

The second implementation imports no discovery code and uses a separately
hardcoded endpoint orbit table. It checks 512 inverse-transform polynomial
identities, 256 cross-secret/variation identities, and symbolic normalization
for all parameters. Independent dense Horner translation verifies all 768
signs, with only 49 distinct polynomials. These are AI-assisted exact checks,
not human peer review.

## What this rules out, and what it does not

The specified scalar two-row collision and ANOVA relaxation is feasible,
even with the extra uniform-exceptional-four ansatz. Therefore enlarging
an implementation that only reproduces those same rows cannot yield a
contradiction. The support-clique geometry and the entropy table need
additional simultaneous consistency to become an actual code.

In particular these numbers do not identify which triples of rows form
triangles or which local coordinate permutations can coexist. Three-row
intersection or matrix-valued constraints could still fail. They have not
been tested here, and are not automatically certified by the scalar table.

This is neither an almost-entropic realization of the original profile
nor a realization of the five-label local entropy target, much less a
nonlinear cyclic scheme. It also says nothing by itself about schemes
approaching the endpoint with growing, nonuniform alphabets. Even an
eventual contradiction of all exact uniform finite endpoint codes would
need a separate robust argument to improve the unrestricted infimum.
