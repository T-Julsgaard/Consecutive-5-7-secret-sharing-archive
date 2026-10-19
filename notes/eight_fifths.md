# An 8/5 linear construction for complement(C 7)

## Verified conclusion and scope

The explicit scheme `entropy_round2/graph_8_5_F101.json` is a perfect linear
scheme for the graph access structure complement(C 7), over the prime field
F 101. Its secret has dimension 5, it uses 13 independent random field elements,
and every participant receives 8 field elements. Its information ratio is 8/5.
The independent `verify_scheme.py` checks reconstruction and privacy for all 128
coalitions, without trusting the construction-side linear algebra.

The existing exact common-information lower-bound certificate proves linear
complexity at least 8/5. Consequently **linear complexity is exactly 8/5** for
this graph. Justified linear duality gives the same result for the original
five-consecutive-of-seven structure. The exported original scheme is
`constructions/cyclic_5_7_8_5_F101.json`, with secret dimension 5, randomness 38,
and 8 coordinates per participant, and has also passed all 128 coalition checks.

For arbitrary perfect schemes the conclusion is only

\[
             \frac 32\le c(5,7)\le\frac 85.
\]

No unrestricted lower bound 8/5, unrestricted duality assertion, or exact
unrestricted optimum is claimed. Historical novelty is subject to the
independent literature audit.

## 1. A quotient arrangement with the required intersection dimensions

All indices below are modulo 7. Over a finite field F, take 14 formal atoms:
seven triple atoms t_i associated with

\[
                 T_i=\{i,i+2,i+4\},
\]

and seven edge atoms e_i associated with

\[
                 E_i=\{i,i+3\}.
\]

Let Q be the quotient of the 14-dimensional coordinate space by the line
spanned by the sum of all 14 coordinate generators. Thus dim Q=13. Write the
atom names also for their images in Q. Every proper subset of the 14 atoms is
independent: a vector supported on a proper subset cannot be a nonzero
multiple of the full-support quotient relation.

For participant i, let Q_i be the span of its incident atoms. There are three
incident triple atoms and two incident edge atoms, so dim Q_i=5. Two adjacent
participants share no atoms, and two nonadjacent participants share exactly
two atoms. For distance 2 these are two triple atoms; for distance 3 they are
one triple atom and their common edge atom. Each pair union contains at most 10
atoms, so the quotient creates no additional pair dependence. Therefore

\[
 \dim(Q_i+Q_j)=
 \begin{cases}10,&j=i\pm 1,\\8,&j\ne i,i\pm 1.\end{cases}
\]

Every three consecutive Q_i span Q. For i=0,1,2 their atom union consists of
all seven triple atoms and six edge atoms; the only omitted edge atom is e_3.
These 13 atoms form a basis of Q. Rotation proves the other cases.

Put W_i=Q_i perpendicular in Q*. We have

\[
 \dim W_i=8,\qquad
 \dim(W_i\cap W_j)=
 \begin{cases}3,&j=i\pm 1,\\5,&j\ne i,i\pm 1,\end{cases}
\]

and, crucially,

\[
                W_i\cap W_{i+1}\cap W_{i+2}=0.       \tag 1
\]

## 2. The cycle lifting lemma

Let G be the space of collections f=(f_0,...,f_6), with f_i a scalar linear
form on W_i, satisfying

\[
 f_i|_{W_i\cap W_{i+1}}=f_{i+1}|_{W_i\cap W_{i+1}}
                  \quad\text{for every }i.           \tag 2
\]

For any nonadjacent pair i,j, the map

\[
 D_{ij}:G\longrightarrow(W_i\cap W_j)^*,\qquad
 D_{ij}(f)=(f_i-f_j)|_{W_i\cap W_j}
\]

is **surjective**.

Here is a finite-dimensional dual proof, including the possible dependencies
among the compatibility equations. Put V=direct-sum W_i and
A_k=W_k intersection W_(k+1). Define

\[
 B:\bigoplus_k A_k\longrightarrow V,\qquad
             B(a)_k=a_k-a_{k-1}.
\]

The compatibility space G is the annihilator of im B, so G*=V/im B. The dual
of D_ij sends v in W_i intersection W_j to the coset of the vector delta_ij(v)
having component v at i, component -v at j, and zero elsewhere.

Suppose this coset is zero. Then delta_ij(v)=B(a) for edge vectors a_k in A_k.
At every vertex other than i and j, the equality says a_k=a_(k-1). Hence the
edge vectors are constant along each of the two i-to-j arcs of the cycle.
Because i,j are nonadjacent, each arc has at least two edges. Its constant
vector therefore belongs to three consecutive W spaces and is zero by(1).
Both arc constants are zero, and the equality at i now gives v=0. Thus the
dual of D_ij is injective, proving surjectivity.

For completeness, dim G=35. The map B is injective: a vector in its kernel
has all edge vectors equal, hence in all W_i, and(1) makes it zero. Thus B
has rank 7*3=21 and dim G=7*8-21=35. The implementation represents each f_i by
an extension to Q*, introducing 35 irrelevant annihilator parameters; its
equivalent compatibility system has 91 unknowns and 21 independent equations.

## 3. Five compatible lifts simultaneously reconstruct every graph edge

Choose five elements f^(1),...,f^(5) of G. For a nonadjacent pair i,j, form
the five-by-five matrix whose rows are D_ij(f^(a)), in any basis of
(W_i intersection W_j)*. Surjectivity of D_ij implies that its determinant
is a nonzero polynomial in the coordinates of the five selected elements
of G. Each such determinant has degree 5. There are 14 nonadjacent pairs.

The product of all 14 determinants is therefore a nonzero polynomial of
degree 70. Over a finite field with more than 70 elements, it has a nonzero
evaluation by the elementary polynomial zero bound. We may thus choose the
five lifts so that every nonadjacent pair matrix is invertible simultaneously.
The explicit artifact makes this choice overF 101; the deterministic seeded
search succeeds on its first trial.

Define F_i:W_i -> F^5 by

\[
 F_i(v)=(f_i^{(1)}(v),...,f_i^{(5)}(v)),
\]

and define the lifted coefficient subspaces

\[
             V_i=\{(F_i(v),v):v\in W_i\}
                         \subseteq F^5\oplus Q^*.
\]

They have dimension 8. An element of (V_i+V_j) intersection F^5 must have
opposite Q* components, so this secret intersection is precisely

\[
                (F_i-F_j)(W_i\cap W_j).
\]

For adjacent i,j it is zero by compatibility(2). For nonadjacent i,j it is
all of F^5 by the invertible determinant choice.

## 4. The perfect linear secret-sharing scheme

Take the secret S uniform in F^5 and independent randomness R uniform in
F^13. Choose a basis of each W_i. For each basis vector v, participant i
receives the linear form whose coefficient row is

\[
                         (F_i(v),v).
\]

There are eight rows for each participant. Singles have full rank 8 in their
randomness columns and therefore learn no secret information. An adjacent
pair has randomness rank 13 and full rank 13, since its secret intersection
is zero. A nonadjacent pair has randomness rank 11 and full rank 16, since its
secret intersection is five-dimensional. Hence the exact leakage dimensions
are respectively 0,0,and 5.

The only nonempty unauthorized graph coalitions are singles and adjacent
pairs: every three vertices contain a nonadjacent pair. The pair checks
therefore prove perfect privacy and reconstruction for the entire graph
access structure. All shares are uniform on F^8, so the alphabet ratio is
exactly 8/5.

## 5. Explicit implementation and independent verification

The generator uses the coordinate quotient basis with the first 13 atoms as
the standard basis and the last atom as minus their sum. It computes W_i and
the compatibility nullspace using exact arithmetic modulo 101. With seed 174291
it chooses five compatible functionals and exports every share matrix.
The saved metadata includes the functionals, atom incidences, seed and trial.

```
python entropy_round2/quotient_lift.py --make-scheme
python verify_scheme.py entropy_round2/graph_8_5_F101.json
python verify_scheme.py constructions/cyclic_5_7_8_5_F101.json
python entropy/check_extensions.py --ci entropy/graph_ci_certificate.json
```

The first graph verifier result is

```
valid: true
field:101; secret_dim:5; random_dim:13
share_lengths:[8,8,8,8,8,8,8]
share_ranks:[8,8,8,8,8,8,8]
ratio:8/5; coalitions_checked:128; failures:[]
```

The orthogonal-code dual has dealer dimension 5, seven participant blocks of
dimension 8, and code dimension 43, hence 38 randomness coordinates. The root
track and an additional independent checker have verified all 128 coalitions
for that original-structure scheme too. The exact 57-term CI certificate
supplies the matching linear lower bound. Its premise is limited to linear
schemes; the upper-bound construction itself is of course a valid perfect
scheme in the unrestricted class as well.
