# Combined compression obstruction for the explicit baseline

Research resumed 2026-10-19 after the five-hour usage reset. This result closes
a specific gap in the previous baseline rigidity analysis. It does not improve
either the unrestricted or linear information-ratio bounds.

## Statement and exact scope

Let V be the 29-dimensional row-functional space of the explicit F_23 graph
scheme, S its eight-dimensional secret subspace, and U_i its seven
13-dimensional share subspaces. Choose any subspace K with K intersect S=0,
pass to V/K, and replace each image of U_i by an arbitrary subspace V_i of that
image. If the resulting uniform linear scheme still perfectly realizes
complement(C7) with secret S, then K=0 and every V_i=U_i. In particular even
simultaneously applying a secret-injective source quotient and local linear
postprocessing cannot reduce this baseline's total share dimension.

This concerns one fixed baseline copy, the same secret subspace, and linear
operations over F_23. It does not exclude a new arrangement, changing the secret
subspace, combining vectorized baseline copies with general linear operations,
or nonlinear operations. Coordinate changes preserving all row spaces are
allowed and are not classified as share-size reductions.

## Proof

Write q:V->V/K. Let L=sum_i dim(V_i). Each dim(V_i)<=13, so L<=91. Cyclically
concatenate seven rotated copies of any resulting scheme. The new secret has
dimension 56 and every participant's share dimension is L. The prior linear
lower bound 8/5, independently reproduced by the package's graph
common-information certificate, therefore gives L/56>=8/5. Since L is an
integer, L>=90.

Put W_j=U_j+U_(j+1). Exact calculations establish S direct-sum W_j=V for
every j, and

    intersection of W_j over all five adjacent pairs avoiding i = {0}

for every participant i. If the full q(W_j) is private, then

    dim(q(S) intersect q(W_j)) = dim(K)-dim(K intersect W_j).

The equality follows from S+W_j=V, dim S=8, dim W_j=21, and K intersect S=0.
Privacy forces K subset W_j.

If L=90, exactly one participant i has dimension 12 and all others have
dimension 13. For any other participant j, V_j subset q(U_j) and both have
dimension 13, so V_j=q(U_j). Thus each of the five adjacent pairs avoiding i
exposes its full q(W_j); privacy forces K into their zero intersection. Hence
K=0. But at K=0 the previous local rigidity calculation applies: for each of
the two distance 3 neighbors j of i, the sum U_i+U_j is direct, and the unique
U_i components of the secret span U_i when both neighbors are used. Exact
reconstruction would require V_i to contain those components, hence all of
U_i, contradicting its dimension 12.

If L=91, every V_i=q(U_i) has dimension 13. Privacy of all adjacent pairs again
forces K=0, and then V_i=U_i. Values below 90 are excluded by the prior linear
bound. This exhausts all cases. QED.

## Verification

The generator writes all adjacent annihilator bases and all distance 3 secret
reconstruction coefficients. A separate checker imports none of the
construction-side linear algebra: it checks orthogonality, all ranks, the seven
five-pair intersections, reconstruction equations, and the full local spans
using exact prime-field arithmetic. The prior 8/5 certificate is a separate
explicit prerequisite, rather than an unsupported assumption.

```
python baseline_round2/joint_compression.py
python baseline_round2/check_joint_compression.py
python entropy/check_extensions.py --ci entropy/graph_ci_certificate.json
```

The graph-track reviewer independently checked the dimension/equality argument.
No novelty claim is made about this baseline-specific obstruction.
