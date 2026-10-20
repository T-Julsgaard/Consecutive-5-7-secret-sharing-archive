# A third exact unrestricted optimum: c(6,9)=7/4

The preceding two-exact-optima note records a cost-2 construction for
(6,9). A better cover now matches our existing Shannon lower certificate:

    c(6,9) = 7/4.

This is attained over F17 by a four-coordinate secret and seven
coordinates per share. The randomness dimension of the original cyclic
scheme is 44. The same optimum holds for average share entropy.

## Cover and proof

The cyclic (6,9) dual has edge differences 3,4,5,6. Relabeling a vertex i
by 2i modulo 9 gives the graph C9(1,3), with edge differences ±1 and ±3.
Use these ideal subgraphs:

* For every t modulo 9, one complete bipartite K_(2,3) with sides
  {t,t+2} and {t-1,t+1,t+3}.
* Two copies of each of the three triangles {t,t+3,t+6}, t=0,1,2.

Each vertex lies in five bipartite blocks and two triangle blocks, giving
seven block shares. Every length-1 edge lies in four bipartite blocks;
every length-3 edge lies in two bipartite and two triangle blocks. Thus
every edge is covered exactly four times, and the ratio is 7/4 by the
standard decomposition method. This is a concrete application of a
standard technique, not a new general decomposition theorem.

For an explicit realization, index the 15 blocks by t=0,...,14 and take
y_t=S_0+t*S_1+t^2*S_2+t^3*S_3 over F17, with a fresh independent uniform
mask R_t for each block. In a bipartite block give R_t to one side and
R_t+y_t to the other. In a triangle assign its vertices distinct nonzero
labels u=1,2,3 and give each R_t+u*y_t. Every edge gets y_t from four
distinct block labels; the four-by-four Vandermonde matrix is invertible.
An independent graph coalition meets at most one side of each bipartite
block and at most one vertex of each triangle, so its full observations
are independent of the secret.

The resulting graph scheme has a four-coordinate secret, 15 random
coordinates and seven coordinates per share. Orthogonal-code duality
preserves the secret and share dimensions. Relabel by the inverse of
multiplication by 2 to recover precisely the original cyclic rule. The
dual code dimension is (4+9*7)-(4+15)=48, hence randomness dimension 44.

The lower bound is already certified in
`family_bounds/shannon_certificates/shannon_cycle_9_j3.json`: 28 positive
Shannon terms give average share entropy at least (7/4)H(S). Unlike the
matching upper construction, that proof does not assume linearity or
unrestricted duality. It therefore proves optimality among ALL perfect
schemes, including limiting infima.

## Verification, comparison and reproduction

`family_bounds/nine_vertex_cover.py` verifies the cover incidences,
constructs the graph and original-rule matrices, matches every minimal
authorized set, and uses the separately implemented rank checker for all
512 coalitions of each scheme. Every singleton has rank seven. Saved
matrices are `constructions/cyclic_6_9_7_4.json`; regeneration is compared
against the saved artifact. The earlier cost-2 construction is retained
as valid but superseded evidence, not described as optimal.

    python family_bounds/nine_vertex_cover.py
    python family_bounds/check_shannon_family.py
    python verify_scheme.py constructions/cyclic_6_9_7_4.json

All checks use only the standard library. Add `--export` to regenerate
the saved scheme. The reported 2025 interval [3/2,5/2] is now closed at
7/4. In particular the upper guarantee falls by 30%, while the true
optimum is established rather than estimated.

The initial new cost-2 construction prompted this refinement; it would
have been premature to call (6,9) solved at 2. The family lower bound was
essential in recognizing when this better construction was optimal.
Together with c(7,11)=c(8,13)=2 this gives three exact unrestricted cases
added during this chat. The original c(5,7) interval remains unchanged.

Primary comparison source: Herranz--Sáez (2025), Theorems 9 and 10,
https://link.springer.com/article/10.1007/s10623-025-01651-7.
This result remains subject to a fuller priority audit and independent
human mathematical review.
