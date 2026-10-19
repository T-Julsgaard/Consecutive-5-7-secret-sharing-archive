# Sprint 4: independent structural audit of the affine-support target

Status: an exact obstruction to the four-secret, ternary, two-coordinate
affine-support target. This is a restricted construction obstruction, not a
new unrestricted lower bound. The manuscript and the interval
`50/33 <= c(5,7) <= 8/5` are unchanged.

## The decisive obstruction: conditional entropy quantization

Suppose the proposed four uniform affine secret-conditioned supports exist.
Choose the four secrets equiprobably; perfect privacy and recovery are
unchanged by this choice of prior. Work in units of `log(3)` and put

    t = log_3(4),
    r(T) = (1/4) sum_s dim(pi_T L_s).

Each `r(T)` is a multiple of `1/4`. Perfectness determines every entropy on
the eight variables (seven participants and the secret) as

    h(K) = r(K intersect P) + t w(K),

where `w(K)=1` precisely when K contains the secret or its participant
coalition is authorized. This identity follows from
`H(X_T)=H(X_T|S)+I(S;X_T)`; the information term is either zero or `H(S)`.

The set function w is monotone and takes only the values zero and one.
Consequently its coefficient in an elemental conditional mutual information
is in `{-1,0,1}`. Its coefficient in a terminal conditional entropy is zero
or one. For a CMI with coefficient -1, Shannon nonnegativity gives

    rSlack >= t > 5/4.

The left side is a multiple of `1/4`, so it is at least `3/2`. The strict
logarithmic comparison is exact: `4^4=256 > 243=3^5`.

Replace t by `3/2` throughout the entropy vector. Every coefficient-minus-one
CMI remains nonnegative by that quantization step; coefficient-zero CMIs
are unchanged; coefficient-plus-one CMIs increase. Terminal conditional
entropies also do not decrease. Thus the modified vector is a Shannon
polymatroid satisfying exactly the same perfectness equations, with secret
entropy `3/2` and participant singleton entropies at most two. It need not
be entropic, which is immaterial to the next step.

The already independently certified **pure Shannon** inequality

    2 h(X_0) + h(X_2) + h(X_4) >= 6 h(S)

holds for every such polymatroid. It would require `8 >= 9`, a contradiction.
Its 53 nonnegative elemental terms are checked without a solver by
`robust_round6/unreduced/review_weighted_shannon.py`. The argument does not
apply a non-Shannon or almost-entropic inequality to the modified vector.

This audit independently checks the quantization proof supplied by the
Sprint 4 audit branch. No representability property of r, Ingleton
inequality, equality of support dimensions, or assumed shared direction
space is needed. The affine hypothesis supplies only the conditional
entropy grid. More generally the same obstruction applies whenever every
secret-conditioned coalition entropy is an integer multiple of `log(3)`
and each actual share alphabet has at most nine elements.

## Auxiliary local geometry, independent of the obstruction

These observations explain what a direct subspace search would have had to
respect. They are not needed for the decisive proof.

Fix a minimal authorized five-set A, delete participant i, and write
`B=A\{i}`. B is private, so all four projected affine supports have the same
image on B, of dimension R_B. In any fixed B fiber their projections on A
are four pairwise disjoint, nonempty affine subsets of `F3^2`. If

    d_s = dim(pi_A L_s) - R_B,

their cardinalities are `3^d_s`; hence `sum_s 3^d_s <= 9`. Therefore every
d_s is zero or one and at most two are one. At least two are zero, giving

    R_B = min_s dim(pi_A L_s).

In particular all five four-deletions of A have the same rank. Consecutive
minimal authorized sets share one four-set, so their minima agree around
the cycle. A single integer R is consequently the rank of all 28 four-sets
contained in a minimal authorized set. The seven remaining four-sets have
complements that are independent three-sets of the seven-cycle. Each
authorized rank is R or R+1, and at most two secrets have rank R+1 there.

There is a further exact geometric constraint when some d_s=1. In the
ambient affine space `pi_B(C_s) x F3^2`, that secret's A image is an affine
hyperplane, with direction V of dimension R_B+1. A disjoint affine image
of any other secret lies in a nonzero level set of the hyperplane's
defining affine functional: a nonconstant affine functional over F3 is
surjective, and therefore would hit the forbidden zero value. All the
other A direction spaces are consequently contained in V. Any second
rank-R_B+1 direction equals V. Thus the sum of all four A direction spaces
has dimension R_B+1, providing a common parity check supported on A.

One must not assert this common-check conclusion when all four increments
are zero. There is a concrete local counterexample. Let b range over F3,
let u range over any four distinct vectors of F3^2, and put

    X_B=b,   X_i=(J+b I)u,   J=[[0,2],[1,0]].

For each fixed secret u this is a uniform affine line in the three observed
coordinates. All B projections agree, and the four A projections are
disjoint because `det(J+bI)=b^2+1` is nonzero for every b in F3. Taking
u=(0,0),(1,0),(0,1),(1,1), the four line directions span the whole
three-dimensional ambient space, so there is no nonzero common parity
check. This satisfies only the stated local privacy/recovery pair; it is
not a cyclic secret-sharing construction.

## Scope

The four affine supports developed in Sprint 2 do not exist. This conclusion
also explains why brute-force searches for that precise target are not a
productive next step. It does not exclude nonlinear supports with
nonintegral conditional entropies, other field/block parameters whose
entropy grid does not create this contradiction, or general nonlinear
secret sharing. It proves neither endpoint nonattainment at 50/33 nor a
strict universal improvement above 50/33, and it supplies no construction
below 8/5.

## Secondary parameter triage: scalar field shares

Simply replacing the rejected ternary block target with larger-field scalar
shares cannot work either. This follows from a short two-secret argument,
not a claim that all affine-switch directions coincide.

For any two affine supports `a_s+L_s` and `a_t+L_t`, put
`D=L_s+L_t` and `delta=a_t-a_s`. Equality of every private affine projection
implies `pi_U(delta) in pi_U(D)`. Disjointness of their authorized affine
projections implies `pi_A(delta) not in pi_A(D)`. Therefore

    X = R + S delta,  R uniform on D,  S uniform on F_q,

is itself a perfect linear scheme for the same access structure. Each
participant uses at most its original ambient number of field coordinates.
If every share had only one coordinate, this would give linear complexity
at most one, contradicting even the established Shannon lower bound
3/2. Thus affine switching with scalar field shares cannot realize this
access structure for even two secrets. The conclusion does not exclude
switching with two or more field coordinates per participant; in that case
this pair construction has a one-dimensional secret and is too inefficient
to supply a relevant obstruction on its own. No historical novelty is
claimed for this elementary two-coset observation.
