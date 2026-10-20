# A tensor-stable obstruction for the alternative nonlinear core

20 October 2026. This note proves H(W)<=40t for every t-fold power of the
alternative 33-bit-secret core and every coupled fourth-share completion of
the required type. Its endpoint would need H(W)=42t. This is a theorem for
these fixed actual marginals, not universal Q (whose bound would be 35t),
and not a lower bound for arbitrary cyclic schemes.

## 1. Exact matrix premise

For one alternative Z4 block, U and V are uniform on eight symbols (a,i) in
{0,1,2,3} times {0,1}. The positive UV pairs have adjacency matrix

    B[(a,i),(b,j)]=1 iff a-b is 0 or 2+j-i modulo 4.

Every row and column has four ones. K=B/4 maps functions of V to their
conditional expectations given U; its uniform-measure adjoint is K*=B^T/4.
The exact matrix

    M=8I+3J-2BB^T

is positive semidefinite. The standard-library checker
`research_sprint11/inequality/check_core_hypercontractivity.py` produces and
verifies a rational LDL^T factorization with diagonal

    3, 8/3, 5/2, 12/5, 4/3, 0, 0, 0.

The complete matrix and factor are saved in its JSON. No approximate eigenvalue
or norm optimization is needed. Expectations and norms below use the uniform
eight-symbol measure. Positivity of M implies, for every real f,

    ||K*f||_2^2 <= (E f)^2+(1/4)Var(f).               (H1)

The checker ALSO verifies an exact nonnegative-diagonal LDL^T factorization of
8I+3J-2B^TB, establishing the same bound for K rather than K*. Both orientations
are needed for the particular assignment of coefficients in the information
inequality below. Equivalently, regularity preserves constants and the two
Gram matrices have the same nonconstant singular-value bound.

## 2. An elementary norm inequality

For nonnegative f and 1<p<2, put mu=E f and h=f-mu. If mu=0 the result is
trivial. Otherwise f_r=mu+r h>0 for 0<=r<1. Set
F(r)=(E f_r^p)^(2/p). Direct differentiation yields

    F''(r)
      =2(2-p)(E f_r^p)^(2/p-2)(E f_r^(p-1)h)^2
       +2(p-1)(E f_r^p)^(2/p-1) E f_r^(p-2)h^2.

The first term is nonnegative. Holder's inequality gives

    (E |h|^p)^(2/p)
      <= (E f_r^(p-2)h^2)(E f_r^p)^((2-p)/p).

Indeed apply Holder with exponents 2/p and 2/(2-p) to
|h|^p=(f_r^(p-2)h^2)^(p/2) f_r^(p(2-p)/2), then raise to the power 2/p.
It follows that F''(r)>=2(p-1)||h||_p^2. Since F(0)=mu^2 and F'(0)=0,
integrating twice and taking r to 1 gives

    ||f||_p^2 >= mu^2+(p-1)||h||_p^2.

Continuity permits zeros of f at the endpoint; the differentiated path is
strictly positive for every r<1. Comparing unnormalized finite-dimensional
norms gives ||h||_p>=N^(1/2-1/p)||h||_2 on uniform N symbols. With N=8,p=3/2,

    (p-1)N^(1-2/p)=(1/2)8^(-1/3)=1/4.

Consequently ||f||_(3/2)^2 >= mu^2+(1/4)Var(f). Combined with (H1),

    ||K*f||_2 <= ||f||_(3/2).                        (H2)

Positivity extends this to arbitrary real f, since |K*f|<=K*|f|. The exact
checker additionally tests all 256 indicator functions in EACH orientation
(512 controls) for normalization and sign; the argument above proves the
inequality for all functions. The same norm bound holds for K itself.

## 3. The constant survives arbitrary tensor products

If K1,K2 each contract L^p to L^2, with 1<=p<=2, their product does too. Apply
K2's bound on each fixed first output, exchange the mixed norms using
Minkowski, then apply K1's bound. The middle step is

    ||g||_(L^2_y1 L^p_x2) <= ||g||_(L^p_x2 L^2_y1).

The final right side is the L^p norm jointly on both inputs. Iteration proves
the product bound with constant ONE, independent of the number of blocks and
independent of how the test function couples those blocks.

The binary core has independent U,V, so its conditional-expectation operator
is averaging and contracts every L^p to L^2 for p>=1. Therefore (H2) holds for
the product of sixteen alternative Z4 blocks and one binary block, and for
every further tensor power of that entire product.

## 4. A robust mutual-information consequence

The root researcher supplied the following stronger consequence of the same
norm bound; its derivation is included to make the claim self-contained.
The general norm/relative-entropy/auxiliary-information correspondence and
its tensorization are established hypercontractivity-ribbon methods, not a
new general theorem here. Primary references include Beigi--Gohari,
*On the Duality of Additivity and Tensorization*,
https://arxiv.org/abs/1502.00827, and Wang--Gohari,
*Ribbons from Independence Structure: Hypercontractivity, Phi-Mutual
Information, and Matrix Phi-Entropy*, https://arxiv.org/html/2601.18516v1.
Our contribution in this research piece is the exact application and certificate
for this particular nonlinear core; no historical-priority claim is made.
For nonnegative f(U),g(V), Cauchy--Schwarz and (H2) give

    E_P[f(U)g(V)] <= ||f||_2 ||g||_(3/2).             (H3)

Let Q be any law absolutely continuous with respect to P=P_UV. Choose
f=(Q_U/P_U)^(1/2), g=(Q_V/P_V)^(2/3). The two norms on the right are exactly
one, so E_P exp(F)<=1 for

    F=(1/2)log(Q_U/P_U)+(2/3)log(Q_V/P_V).

The variational inequality for relative entropy gives

    D(Q||P) >= E_Q F-log E_P exp(F)
             >= (1/2)D(Q_U||P_U)+(2/3)D(Q_V||P_V).

Zero marginal probabilities cause no difficulty: restrict to Q's support or
use positive regularizations and continuity. All alphabets here are finite.
Apply this to Q=P_UV|W=w and average to obtain, for ANY auxiliary W,

    I(W;UV) >= (1/2)I(W;U)+(2/3)I(W;V).             (H4)

This conclusion needs no uniform W, deterministic encoder, exact privacy, or
completion assumptions. It is a closed linear inequality on the extended
entropy profile attached to this fixed UV law. The same coefficients hold
for every tensor power and for auxiliaries coupling all blocks.

## 5. Excluding the required fourth-share entropy

For the t-fold core, H(S)=33t, H(U)=H(V)=50t, H(UV)=84t and full entropy is
117t. Private UW,VW completion and privacy would require
H(UW)=H(VW)=84t; reconstruction from UVW would give H(UVW)=117t. Writing w=H(W),

    I(W;UV)=w-33t,
    I(W;U)=I(W;V)=w-34t.

Substitution in (H4) yields

    w-33t >= (7/6)(w-34t), hence w<=40t.

The endpoint requires w=42t. Equivalently its mutual-information coordinates
would violate (H4) by t/3 bits. Because (H4) is linear and applies to every W,
small entropy-coordinate errors cannot bridge that fixed normalized gap for
these certified UV marginals. This statement does not assume that all other
nearby or entropy-equivalent UV distributions satisfy the same norm bound.

## 6. Independent palette interpretation

There is also a direct combinatorial proof of the same entropy bound. The
uniform tensor has m=2^(33t) secrets, q=2^(50t) symbols per share, and a regular
UV graph of degree d=2^(34t). The full source has 2^(117t) equiprobable rows.
Any W permitted by private UV completion is deterministic from S,U,V.

For a positive w, let A_w,B_w be its U,V palettes. Privacy of UW and completion
from S,U,W imply exactly one full row for every secret and every u in A_w.
The analogous fact for V makes |A_w|=|B_w|=n_w, with m*n_w rows in the W fiber.
Recovery from UVW requires different secrets at fixed u,w to use different v.
Thus each u in A_w has at least m neighbors in B_w, giving

    P(U in A_w,V in B_w) >= m*n_w/(q*d)=alpha_w*2^(-t),
    alpha_w=n_w/q.

But (H3), with indicator functions, bounds the left side by alpha_w^(7/6).
Hence alpha_w>=2^(-6t), n_w>=2^(44t), and

    H(W)=84t-E log2(n_W) <= 40t.

This proof permits unequal fiber sizes and arbitrary encodings across blocks.
It does not require TW privacy. For a SINGLE Z4 block, degree equals secret
count four; the palette neighbor condition forces all neighbors to remain
inside each palette. Connectedness then forces the full eight-symbol palettes
and H(W)=2. That elementary argument alone does not handle the mixed tensor,
where degree/secret=2^t; the norm bound resolves that missing coupling issue.

## 7. Scope

The alternative core has no secret-entropy deterministic decoder statistic
from either U or V, but it still has the certified tensor-stable norm bound.
Thus it evades the old sufficient-statistic proof and is obstructed by a
different information-theoretic mechanism. Neither mechanism has been derived
for every entropy-equivalent core, every local perfect scheme, or every cyclic
scheme. Q remains open; the unrestricted cyclic bounds remain unchanged.
