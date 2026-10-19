# Piece 8: global secret transport, holonomy, and entropy expansion

20 October 2026. The bounds remain `50/33 <= c(5,7) <= 8/5`.
This note gives an exact global normal form for a hypothetical finite
endpoint, identifies the correct composition laws, and translates the
proved stability bridge into a necessary expansion property. None is an
endpoint contradiction, an improved infimum bound, or a nonlinear
construction for cyclic (5,7). The manuscript is preserved.

## 1. Completion maps are global retractions, not commuting updates

Assume a finite perfect scheme with uniform secret S attains 50/33.
Piece 6 proves its full share support C is uniform and that, for every
maximal private U, (S,X_U) determines the full row. Let C_s be the rows
with secret s. Write m=|S| and D=|C_s|; all slices have the same size.
The projection pi_U:C_s -> pi_U(C) is a bijection, and every positive
private fiber has exactly one row per secret.

For x in C define F_U^t(x) as the unique row having secret t and the
same U coordinates as x. All maps below use the actual same decoders;
they are assertions about functions, not only entropy profiles.

The exact composition laws are:

* F_U^t fixes every row in C_t, and its restriction C_s -> C_t is a
  bijection, with inverse F_U^s.
* Same-base rectangular law: F_U^t F_U^r = F_U^t.
* Same-target absorption, for ANY two bases:
  F_U^t F_V^t = F_V^t. In particular the reverse product is F_U^t;
  the two maps generally do not commute.

Composition is read right to left. The first law follows from uniqueness
given secret and U. Both displayed identities then follow by keeping U
fixed, or by observing that the inner map already lands in C_t.
Commutation or path independence across different bases is not justified.

## 2. A complete permutation and coordinate normal form

Choose a reference secret 0 and a reference private base U0. Put Q=C_0.
Use phi_s(q)=F_U0^s(q) to identify every slice C_s with Q. Let

    g_(U,s)(q) = F_U^0(phi_s(q)),       q in Q.

Every g_(U,s) is a permutation of Q; g_(U,0)=id and g_(U0,s)=id.
The full transport formula is

    F_U^t(phi_s(q))
       = phi_t(g_(U,t)^(-1) g_(U,s)(q)).                 (T)

Proof: the two sides have secret t. Their U projections agree because
transport to secret 0 identifies each U-projection bijectively with Q.
Equivalently, define coordinate maps f_i(s,q)=(phi_s(q))_i and
r_U(q)=pi_U(q). Then the global compatibility equations are

    (f_i(s,q))_(i in U) = r_U(g_(U,s)(q))               (G)

for every private U, secret s and q. Each r_U is injective on Q.
These equations require the SAME participant coordinate to agree in
every private base that contains it. Independent choices of permutations
or locally compatible decoder tables do not suffice.

There is also an exact converse, so this is a parameterization rather
than just necessary identities. Given finite sets of secrets and Q,
coordinate functions f_i satisfying (G) with bijective g_(U,s), injective
r_U, and authorized reconstruction, sample (s,q) uniformly. Every private
projection has the same uniform image for every s, hence is independent
of S. Authorized reconstruction is an explicit required condition, so
the result is a perfect scheme. Every smaller private set is enclosed
in a maximal private set. Injectivity of r_U also guarantees that full
rows within a secret slice are distinct; authorized reconstruction makes
different secret slices disjoint.

For the ALPHABET endpoint, additional requirements are essential: the
secret set has size b^33, each actual participant alphabet has b^50
symbols and is uniform, |Q|=b^234, and every authorized five-tuple has
the full Cartesian law. Those are not supplied by arbitrary permutation
data. The normal form does not turn general schemes into homomorphic
schemes: the g_(U,s) need not form any group homomorphism in s.

## 3. Holonomy is exactly the old component obstruction

Consider paths made of transports F_U^t. A closed secret path starts in
C_0 and returns to C_0; its restriction is a permutation of Q, since
every step is a bijection between slices. Let G be the group generated
by all such loop permutations. Then:

    G-orbits in Q <-> connected components of the private-fiber graph.

Here an edge joins two full rows that agree on some maximal private U.
Every such edge is exactly one transport step, because it connects the
unique rows for its two secrets in that U fiber. Conversely every
transport is such an edge. Thus a private-fiber path between two rows
of C_0 is precisely a secret loop, proving the correspondence. Every
component meets C_0, because any row can be transported to secret 0.

A variable is a function of every private projection exactly when it is
constant on these components. Therefore the loop-orbit label is the
maximal exact common-function label, not a new independent source of
common information. Piece 6/7 proves that label is constant at a finite
endpoint. Consequently the hypothetical endpoint requires a transitive
holonomy action. This neither establishes consistency nor contradicts
it. Transitivity says nothing by itself about approximate common
information: large connected actions can have bottlenecks.

There is a further correct cyclic endpoint constraint. If U != V and
s != t, then F_U^t(x) != F_V^t(x) for every x in C_s. Otherwise the
common image and x agree on U union V, containing at least six shares.
At the endpoint every six-share tuple determines the full row, so they
would be equal despite different secrets. Thus every cross-base loop
F_V^s F_U^t is a derangement of C_s. It preserves the coordinates in
U intersection V. This is a global permutation restriction, not a
contradiction: the known slice cardinalities are much larger than the
number of bases.

## 4. Exact perfect-scheme controls

For 2-of-2 sharing over F3, take independent uniform S,R and shares
(R,R+S). Keeping the first share gives F_1^t(s,r)=(t,r);
keeping the second gives F_2^t(s,r)=(t,r+s-t). Both private bases are
reversible, all full rows are uniform, and both are genuine perfect
secret-sharing decoders. The loop F_1^0 F_2^1 on C_0 translates r by -1
and acts transitively. Same-target absorption holds, but different-base
maps fail to commute and different paths need not agree. This rejects
those proposed general shortcuts under exact reversibility and privacy.
It is not a cyclic (5,7) endpoint witness.

A second genuine control keeps S uniform on {0,1}, R uniform on Z/nZ,
and shares (R,R+S), for even n>=4. The loop again translates by one,
so the private-fiber graph is connected. Nevertheless the balanced
label Z=1[R<n/2] has

    H(Z)=1, H(Z|X1)=0, H(Z|X2)=2/n bits.

Only two second-share fibers cross the cut, each with a fair binary
conditional label. Hence transitive exact holonomy does NOT rule out
approximately common information. Its share ratio grows with n and it
does not satisfy the cyclic endpoint face. It diagnoses the precise
limit of using transitivity alone; it does not invalidate the bridge.

## 5. A necessary global expansion property from the bridge

This corollary uses Piece 7's already proved theorem. It is valid for any
finite perfect cyclic (5,7) scheme. For a private U, let K_U be the
stationary heat bath that redraws a whole row X' from its conditional
law given X_U. It can change the secret; this is different from the
authorized edge operators in Piece 7. If Z=f(X) is any deterministic
label, conditional independence gives the exact identity

    H(f(X') | X) = H(Z | X_U).                           (H)

Thus the bridge H(Z)<=57 delta+(620/11) max_U H(Z|X_U)
is an entropy-expansion requirement on the family of private updates.
It is not a claim that such updates must have a low-entropy invariant.

For a cut A in the full row space, put p=P(X in A), a_U=P(A|X_U),
and Q_U=P(X in A, X' outside A)=E[a_U(1-a_U)]. With binary entropy h2,

    H(1_A | X_U) = E h2(a_U) <= h2(2 Q_U).

For a in [0,1], 2a(1-a) lies between min(a,1-a) and 1/2.
Symmetry and monotonicity of h2 on [0,1/2] imply the pointwise entropy
inequality; concavity supplies Jensen's final step. Therefore, whenever
d=h2(p)-57 delta>0, at least one private U satisfies

    Q_U >= (1/2) h2^(-1)((11/620) d),                   (E)

where the inverse has range [0,1/2]. At an exact endpoint delta=0.
For example every cut with 1/4<=p<=3/4 has some Q_U>1/4096.
An elementary rigorous constant check is: h2(p)>=1/2; if Q_U<=1/4096
for all U, then h2(2Q_U)<=h2(1/2048)<13/2048<11/1240,
using -(1-x)log2(1-x)<=x log2(e)<2x. This contradicts the bridge.
The uniform mixture of the fourteen heat baths has directed cut flow
greater than 1/57344 for such cuts.

This strengthens mere connectivity to a necessary balanced-cut expansion
property of a finite endpoint. It remains a consequence of the bridge,
not an independent lower bound. Importantly, delta is in ABSOLUTE entropy
units. Along a sequence with growing H(S), delta/H(S)->0 need not give
delta->0, so a one-bit cut may make d nonpositive. No normalized-infimum
gap follows from this cut corollary alone. Macroscopic labels whose
entropy is proportional to H(S) retain the original useful normalization.

## 6. What is learned and the remaining mathematical target

Global compatibility can be expressed without assuming linear or group
encoders: equations (G), authorized reconstruction, and the exact size
and independence requirements form a finite permutation-coordinate
target. Holonomy supplies the correct composition laws and proves that
loop invariants merely recover the already controlled common component.
The bridge forces substantial entropy expansion at an endpoint, while
connectedness by itself neither supplies nor excludes approximate common
information.

The promising question is now whether cyclic coordinate compatibility,
full authorized independence and private reversibility FORCE a violation
of that expansion requirement, or instead permit compatible nonlinear
permutations. No such theorem or example is proved here. Merely imposing
commutation, path independence or a nontrivial loop invariant would build
in false assumptions. A proof excluding the infimum must use a closed
normalized inequality or a quantitative argument on labels of macroscopic
entropy; a finite permutation impossibility would need an additional
robustness step.

Reproduce the exact finite controls with the standard library:

    python research_sprint8/global/check_transport.py

The script verifies all transports, normal-form identities, absorption,
same-base laws, inverses, component/orbit correspondence and applicable
derangements on two genuine small perfect schemes, plus the connected
large-cycle approximate-common-label control. These controls establish
the scope of the abstract arguments, not a cyclic endpoint realization.
