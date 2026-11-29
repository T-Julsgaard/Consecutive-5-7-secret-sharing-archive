# Independent review of the 8/5 graph construction

Reviewed 2026-10-19. The supplied `entropy_round2/graph_8_5_F101.json` passes the
separate standard-library verifier on all 128 coalitions. I also independently
derived a deterministic construction over F_17 from the atom incidence pattern,
without the original generator's nullspace or random-coefficient search.
It has a uniform five-coordinate secret, thirteen independent uniform random
coordinates, and eight coordinates per participant. Its exact alphabet ratio
is 8/5. No novelty claim is made here; the literature audit is separate.

## Atom spaces and their dimensions

Index fourteen atoms by

    T_a={a,a+2,a+4},  a=0,...,6;
    E_a={a,a+3},      a=0,...,6,

with participant indices modulo seven and atom order T_0,...,T_6,E_0,...,E_6.
Let

    R={w in F_17^14 : sum_a w_a=0},
    W_i={w in R : w_a=0 whenever atom a contains participant i}.

Each participant is incident with three triple atoms and two edge atoms, so
W_i has nine permitted coordinates subject to one relation, and dimension 8.
Two adjacent participants share no incident atoms: their common permitted
coordinates number four and dim(W_i intersect W_j)=3. Every nonadjacent pair
shares two incident atoms, so it has six common permitted coordinates and
intersection dimension 5. These facts use the full-support relation; none of
the permitted-coordinate restrictions removes that relation.

This is the dual of the quotient construction in the original generator:
fourteen coordinate atoms modulo their all-one relation have dimension thirteen.
The chart pi:R -> F_17^13 drops the final coordinate; it is an isomorphism,
because w_13=-sum_(a=0)^12 w_a.

## A deterministic local-map formula

For each atom a, delete its incident participants from C7. Order the connected
components of the remaining induced cycle by their smallest vertex. Let
c_a(i) in {0,1,2} be the zero-based component number containing i, defined when
i is not incident with atom a. Triple atoms have three components; edge atoms
have two. Put x_a=a+1 and

    gamma_(a,c)=c*(x_a,x_a^2,x_a^3,x_a^4,x_a^5) in F_17^5,
    f_i(w)=sum_(a permitted at i) gamma_(a,c_a(i))*w_a.

The participant row space is the graph

    U_i={(f_i(w),pi(w)) : w in W_i} <= F_17^5 direct_sum F_17^13.

To turn this into the actual sharing map, choose a uniform S in F_17^5 and an
independent uniform Z in F_17^13. For each basis row w of W_i, give participant i
the scalar f_i(w) dot S + pi(w) dot Z. Use the explicit basis e_a-e_b over all
permitted a except b, where b is the largest permitted atom. This produces an
8-by-18 matrix for each participant, with secret columns first. The full
matrices and complete formula metadata are `graph_round2/component_lift_F17.json`.

## Privacy

The projection U_i -> W_i is injective, so a singleton has no secret information.
If i and j are adjacent and both avoid atom a, they are adjacent in the induced
cycle after deleting that atom's incident vertices. Thus c_a(i)=c_a(j), and
f_i=f_j on W_i intersect W_j. A vector in (U_i+U_j) intersect (F_17^5 direct_sum 0)
must be of the form (f_i(w)-f_j(w),0), hence zero. Every adjacent pair is private.

The only independent sets of complement(C7) are empty sets, singletons, and
adjacent pairs. Therefore this proves privacy for every unauthorized coalition.
It does not infer privacy from singleton tests alone.

## Reconstruction and exact determinants

For a nonadjacent pair i,j, let L_ij be its six common permitted atoms and b its
largest element. On the basis e_a-e_b of W_i intersect W_j, the secret-difference
matrix has rows

    (c_a(i)-c_a(j))*(x_a,...,x_a^5)
      -(c_b(i)-c_b(j))*(x_b,...,x_b^5),    a in L_ij minus {b}.

All entries can first be formed as ordinary integers. Fraction-free Bareiss
elimination gives the following determinants modulo seventeen:

| Pair | Determinant | Pair | Determinant |
|---|---:|---|---:|
| 02 | 14 | 03 | 12 |
| 04 | 9 | 05 | 5 |
| 13 | 8 | 14 | 7 |
| 15 | 15 | 16 | 3 |
| 24 | 11 | 25 | 6 |
| 26 | 4 | 35 | 11 |
| 36 | 5 | 46 | 1 |

Every determinant is nonzero. Therefore f_i-f_j maps the five-dimensional
intersection onto the entire five-dimensional secret row space. Each graph edge
reconstructs the secret; every authorized superset does as well. The determinant
calculation is separate from the incremental modular-rank reconstruction/privacy
checker. All integer determinants, their residues, component differences, and
common permitted atoms are recorded in
`graph_round2/component_lift_F17_certificate.json`. The same deterministic formula
also works over F_101, with a separate certificate and matrices.

## Why the original generic lift is not an accidental numerical fit

An additional structural verification permits independent vectors gamma for
every atom/component. For a distance-two pair, exactly one of its six common
permitted atoms puts the endpoints in the same component; the other five put
them in different components. The latter five component-vector differences are
independent parameters, one per atom. Relative to the zero difference at the
same-component atom, they can give any invertible 5-by-5 matrix.

For a distance-three pair, all six common permitted atoms put the endpoints in
different components. Their six vector differences are independent parameters;
five differences relative to the sixth can again be arbitrary. This proves
that each authorized-pair determinant is a nonzero polynomial in the local-map
parameters. The product of fourteen such determinant polynomials is nonzero
and has total degree 70. Over a field of more than seventy elements it therefore
has a nonzero evaluation. This justifies the original F_101 generic-lift route
independently of its successful finite-field matrix check. The deterministic
F_17 formula above supplies a smaller explicit field and needs no probabilistic
existence argument.

## Counterexample to the former weighted-rank conjecture

The previous conjecture claimed that singleton-private linear pieces satisfy

    6*(a2-a1)+7*(a3-a1) <= 8*sum_i dim(U_i),

where a_t sums secret-information dimensions over pairs at cyclic distance t.
For this exact construction, a1=0, a2=a3=35, and sum_i dim(U_i)=56. Thus

    6*35+7*35-8*56 = 7 > 0.

The conjecture is false and must be retired. This does not contradict the proved
ideal-decomposition barrier: each participant receives eight coordinates for a
five-coordinate secret, so this construction is outside that ideal-block model.
The earlier small-dimension searches were explicitly finite and did not cover
this eighteen-dimensional source arrangement.

## Outcome and scope

Exact matrix verification and the elementary determinant proof establish a
linear graph scheme of ratio 8/5. Linear duality transfers it to the original
cyclic five-of-seven consecutive structure with unchanged share ratio. Together
with the independently reproduced prior linear lower bound 8/5, this determines
the optimal linear ratio. The unrestricted lower bound remains 3/2; no equality
of unrestricted and linear complexities is assumed. Subsequent literature
claims should distinguish a verified improvement over the supplied baseline
from an independently established novelty claim.
