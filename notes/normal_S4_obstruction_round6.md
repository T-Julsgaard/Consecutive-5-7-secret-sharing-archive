# Normal four-valued secrets in full S4 powers: a simplified obstruction

Date: 19 October 2026. This note replaces the unfinished normal-secret
candidate analysis with a short argument using an unsymmetrized Shannon
inequality discovered by the root agent. Its group classification and
linear replacement are self-contained below. The standalone Shannon checker
was rerun in this track and passed all 53 exact terms with no residual.
The root reports a further independent reconstruction from the raw dual.

**Theorem.** A perfect uniform-coset scheme for the cyclic five-consecutive-
of-seven access structure, on the full ambient group G=S4^m with a normal
secret subgroup K of index four, has some share alphabet of size at least
twelve.

Together with `notes/robust_nonlinear_round6.md`, which handles every
nonnormal index-four K, this excludes **all** four-valued-secret coset
schemes on full direct powers of S4 with every share alphabet smaller than
twelve. Arbitrary participant subgroups, including entangled ones, are
allowed. Proper subgroups as ambient groups, other secret sizes, other
groups, and arbitrary perfect schemes are outside the result. The universal
interval remains `50/33 <= c(5,7) <= 8/5`; historical priority of this
restricted obstruction is unestablished.

## 1. An ordinary entropy inequality removes every share index at most six

The original access rule and ordinary Shannon inequalities imply, with
indices modulo seven,

    2 H(X_i)+H(X_(i+2))+H(X_(i+4)) >= 6 H(S).             (1)

This statement does not assume normality, a group model, or symmetry. Run

    python robust_round6/root/check_weighted_shannon.py

The standalone checker expands all 53 positive rational source weights into
elementary Shannon inequalities, substitutes only perfect privacy/recovery,
and verifies the symbolic target with H(S) left formal. It imports no search
implementation. Its output is `robust_round6/root/check_weighted_shannon.json`.
The source dual is
`robust_round6/root/alphabet__shannon_k4_6_9_8_9_8_9_9.json`.
No numerical LP optimum is used as proof here.

For uniform cosets with four secret values, H(S)=log4 and H(X_i)=log q_i,
where q_i=[G:H_i]. Every positive q_i below twelve dividing |G|=24^m lies
in `1,2,3,4,6,8,9`. If some q_i<=6, then (1) would require

    q_i^2*q_(i+2)*q_(i+4) >=4^6,

whereas

    q_i^2*q_(i+2)*q_(i+4) <=6^2*9^2=2916<4096=4^6.

Thus, under the assumption that all shares are smaller than twelve,
**every** participant subgroup has index eight or nine. Relative-S3
diagonals and twisted D8-character shares have index six, so they need not
be simulated or excluded by a separate group argument.

## 2. Classify only index-eight and index-nine subgroups

For H<=S4 x R, let L,M be its projections and N normal in L the kernel of
projection to R. The elementary Goursat calculation gives a common quotient
Q of L and M and

    [S4 x R:H]=[S4:L]*[R:M]*|Q|.                         (2)

The derivation is given in `notes/robust_nonlinear_round6.md`, Section 2.
It retains arbitrary subgroup correlations, rather than assuming product
participant subgroups.

Every index-two subgroup of S4^n is a parity hyperplane: it is the kernel
of a homomorphism to C2, and each factor's abelianization is C2. Every
index-four subgroup is either a kernel of two independent parity forms or
a point stabilizer in one coordinate times all remaining factors. For a
direct proof, apply (2): the coordinate projection index divides four, so
L is S4, A4, or S3. Their possible common quotients dividing four are,
respectively, 1/C2, 1, and 1. A C2 quotient leaves remaining index two;
every character of that parity hyperplane vanishes on A4^n and is a
restriction of a global parity form. This proves the asserted index-four
classification by induction.

For index nine, a projection L has index dividing nine and is therefore
S4 or D8. Every quotient of S4 has order 1,2,6,24; every quotient of D8
has power-of-two order. The common quotient in (2) must have order dividing
nine, so it is trivial. Peeling off full coordinates gives two distinct
coordinates with D8 point stabilizers for the three-partition action:

    H=D8_j x D8_k x product_(ell !=j,k) S4_ell.           (3)

Thus an index-nine variable is exactly two partition observations, in
distinct coordinates.

For index eight, L has index dividing eight and is S4, A4, S3, or C3.

* For L=S4, Q is trivial or C2. The latter leaves remaining index four.
  If M is a normal parity kernel, its characters vanish on A4 factors and
  extend to global parity forms. If M is a point stabilizer times the
  remaining S4 factors, its characters likewise are restrictions of global
  parity forms, because S3's only nontrivial binary character is sign.
* For L=A4 the common quotient is trivial, leaving index four in R.
* For L=S3 the common quotient is trivial or C2, leaving index two or
  one in R.
* For L=C3 the common quotient and the remaining projection index are both
  trivial.

Induction therefore gives precisely these two possibilities:

    H=kernel of three independent global parity forms;  (4)
    H=Stab_j(p) intersect kernel(lambda),               (5)

where lambda is a global parity form nontrivial on Stab_j(p). Formula (5)
includes a C3 subgroup in one factor by taking lambda=sign_j. Its coset
is equivalent to the pair (g_j(p),lambda(g)). This list covers arbitrary
entangled index-eight subgroups; extensions of characters are justified
by vanishing on the indicated A4 factors, not assumed.

## 3. Replace the relevant local sign information over F4

Normal K of index four means the secret consists of two independent binary
forms L in the coordinate sign bits tau_j. The quotient G/K cannot be C4,
since every abelian quotient of G has exponent two. Hence its quotient is
V4 and L has rank two over F2.

Before observing any global parity forms, the observations in (3)--(5)
are just four-point and three-partition observations in independent S4
coordinates. A local coalition's sign bit is either fully determined or
still uniform. More precisely, its stabilizer image in S4/V4=S3 is S3,
one of the three C2 point stabilizers, or the identity. Its sign remains
uniform in the first two cases and is determined in the last.

Let F4={0,1,w,w+1}, w^2=w+1. Use a uniform vector Y_j in F4^3, independently
for each coordinate, and the local secret row v=(1,w,w+1). Represent the
four point labels by

    (1,0,0), (0,1,0), (0,0,1), (1,1,1),

and the three partitions by

    (1,1,0), (1,0,1), (0,1,1).

The partition rows span P={x+y+z=0}, which also contains v. A local
observation span intersects P in zero, the corresponding partition line,
or all of P precisely for the S3, C2, or identity stabilizer image above.
The seven-row port therefore determines the local secret v.Y_j in
exactly the same coalitions as the original sign secret. Otherwise that
F4 secret remains perfectly private. The projective-quadrangle argument
and all 128 local cases are given and independently computed in
`notes/robust_normal_S4_round6.md`, Section 3 and
`robust_round6/nonlinear/normal_local_ports.py`.

Now let tau'_j=v.Y_j. Keep the same 0/1 matrices for all global parity
observations and the two target secret forms, interpreted over F4.
Conditional on the local observations, the original sign vector is
uniform on an affine binary space obtained by fixing its locally known
coordinates. The replacement vector tau' is uniform on the corresponding
affine F4 space. Adding global parity forms reduces privacy/reconstruction
to binary row-space intersection and inclusion tests. Those tests are
unchanged under the extension F2 subset F4. Thus the replacement is a
perfect **linear** scheme with the same access structure.

Each index-nine participant receives two F4 scalar partition observations.
Each index-eight participant of type (5) receives one F4 point observation
and one F4 parity form. Each participant of type (4) receives three F4
parity forms. The secret has two F4 scalars. Consequently the maximum
linear ratio is at most 3/2, contradicting the independently established
linear optimum 8/5. This contradiction proves the theorem using the checked
exact Shannon certificate for (1).

The construction changes alphabet sizes and need not preserve the original
group entropy profile. It preserves the required privacy and recovery
information about the parity secret. No assertion that general S4 coset
vectors are linear rank vectors is made.

## 4. Status and relation to the exploratory notes

There is also a shorter deduction for the nonnormal secret using the same
index-eight/nine classification. Every nonnormal index-four K is a point
secret at one coordinate j, as proved in the companion note. Every index-
nine subgroup (3) contains V4_j, and every parity kernel (4) does too.
An index-eight subgroup of form (5) at a coordinate other than j also
contains V4_j. A form-(5) subgroup at j cannot be private: the secret
g_j(p) and the observed g_j(p') are identical if p'=p, and are always
distinct otherwise, hence are correlated in either case. Consequently all
private share subgroups contain V4_j, so their intersection cannot lie in
the point-secret K. Full recovery fails. Thus (1), the classification in
Section 2, and the normal-secret replacement prove the obstruction for
**every** index-four secret subgroup, with no need for the earlier
critical-share entropy counting proof.

The difficult twisted D8-character candidate in the earlier normal-secret
and refinement notes was not disproved by its failed local simulation.
It is eliminated directly by (1) and its small share index. Those earlier
notes and tests remain valid records of the narrower simulations and their
limits, but their list of remaining construction cases is superseded by
the entropy step in this note.

There is no need to enumerate any S4^m subgroup lattice, increase CPU
limits, or assume a finite bound on m. The proof consists of a uniform
entropy inequality, the dimension-independent low-index classification,
and the explicit field-extension replacement. All publication and priority
qualifications from the companion notes remain in force.
