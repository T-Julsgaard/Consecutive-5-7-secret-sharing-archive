# Independent audit of the alternative core's coupled-W obstruction

This review confirms the H(W)<=40 bound for the fixed decoder-rich 16+1
core, including arbitrarily coupled W and all tensor powers. It does not
prove the proposed inequality Q universally or determine c(5,7).

## Exact matrix premise

Rebuild the eight-by-eight bipartite adjacency B directly from the 128
source outcomes of the decoder-rich m=4 core, rather than reusing the
discovery implementation's adjacency formula. Both sides are uniform and
degree four. The independent checker verifies that every principal minor
of each matrix

    8I+3J-2BB^T,   8I+3J-2B^TB

is nonnegative, using rational Gaussian determinants. This is a complete
finite PSD certificate (255 minors in each orientation), independent of
the other implementation's LDL factorization. Thus, for K=B/4 and uniform
eight-point norms,

    ||K f||_2^2 <= (E f)^2 + (1/4) Var(f).

One orientation of the PSD certificate alone also suffices, by equality
of the nonconstant singular values for K and K^T. Checking both removes
any orientation ambiguity. All 256 indicator functions additionally pass
the norm inequality below; those finite controls are not its proof for
arbitrary functions.

## The global norm bound follows analytically

For p=3/2 and every real eight-point function f,

    ||f||_p^2 >= (E f)^2 + (p-1)||f-E f||_p^2
                >= (E f)^2 + (1/4)Var(f).

Here the finite-dimensional norm comparison contributes
8^(1-2/p)=1/2, and p-1=1/2. This is precisely the constant needed by the
PSD bound; it is not an inference from a spectral gap alone.

For completeness the first inequality has a direct calculus proof for
nonnegative f, which is sufficient for all palette indicators and their
positive-kernel images. Put mu=E f, g=f-mu, v_t=mu+t*g and
F(t)=(E v_t^p)^(2/p). When mu>0, v_t>0 for t<1. Differentiation gives

    F''(t) = 2(2-p)(E v_t^p)^(2/p-2)(E v_t^(p-1)g)^2
             +2(p-1)(E v_t^p)^(2/p-1) E v_t^(p-2)g^2
           >= 2(p-1)||g||_p^2.

The last step is Holder's inequality applied to
|g|^p=(v_t^(p-2)g^2)^(p/2) v_t^(p*(2-p)/2).
Since F'(0)=0, integrate with weight 1-t and take the endpoint limit.
The mu=0 case is trivial for nonnegative f. For signed functions use
positivity |Kf|<=K|f| after proving the norm inequality for |f|.
Consequently the all-functions operator bound is

    ||K f||_2 <= ||f||_(3/2).

## Tensorization is valid

For p<=2, the mixed-norm Minkowski inequality permits the order of an
outer L2 norm and inner Lp norm to be interchanged in the needed direction.
Apply the first kernel to each slice, interchange the two norms, then
apply the second kernel to each remaining slice. This proves that a
product of Lp-to-L2 contractions is another such contraction. Iteration
covers any number of m=4 factors. The old m=2 block has independent U,V,
so its kernel is expectation and is also an Lp-to-L2 contraction.

The constant is independent of the number of factors. This step concerns
arbitrary functions on the whole product, not only separable functions,
and therefore applies to a W jointly coupling every block.

## Stronger auxiliary-information formulation

The norm proof also yields a closed linear entropy obstruction, without
requiring deterministic W, a uniform W fiber, or any secret-sharing premise.
For this fixed actual UV law P, every auxiliary W satisfies

    I(W;UV) >= (1/2)I(W;U)+(2/3)I(W;V).                  (MI)

To verify this directly, let Q be any distribution supported on P and set

    F(U,V)=(1/2)log(Q_U/P_U)+(2/3)log(Q_V/P_V).

The bilinear norm inequality implies E_P exp(F)<=1, since each marginal
likelihood-ratio factor has its corresponding L2 or L(3/2) norm exactly
one. The Gibbs variational inequality gives

    D(Q||P) >= E_Q F-log E_P exp(F)
             >= (1/2)D(Q_U||P_U)+(2/3)D(Q_V||P_V).

Zero marginal probabilities are handled by approximation or the usual
zero-mass convention. Average this inequality over Q=P_(UV|W=w) to obtain
(MI). Tensorization of the norm inequality proves the same (MI) for every
number of independent factors and every globally coupled auxiliary W.

The target profile has I(W;UV)=9 and I(W;U)=I(W;V)=8, violating (MI) by
exactly 1/3 bit. Under the private-completion numerical relations, put
w=H(W). Then I(W;UV)=w-33 and I(W;U)=I(W;V)=w-34; (MI) reads

    (40-w)/6 >= 0.

This recovers w<=40 and supplies a quantitative error budget if the other
entropy coordinates are not exact. It is a fixed-source information
inequality, valid for ANY auxiliary, not a universal inequality valid for
all UV distributions. In particular no uniform perturbation theorem for
growing UV alphabets follows simply by writing it in closed entropy form.

## Palette deduction and entropy bound

For the fixed 16+1 product, the UV support has q=2^50 vertices on each
side, degree d=2^34, and a uniform secret with m=2^33 values. The full
source is uniform on 2^117 outcomes. Private UV completion makes W a
deterministic coloring of that source.

Fix a positive W color. Privacy and completion of UW imply exactly one
row for each secret and every U value in its palette; the analogous
statement holds for V. Thus its two palettes A,B have the same size n,
and the color fiber has m*n rows. UVW recovery forbids two different
secrets on the same UV edge in the color, so each included U vertex has
m distinct included neighbors. With alpha=n/q,

    P_UV(A,B) >= n*m/(q*d) = alpha/2.

The unconditional UV law is uniform on the support edges. Cauchy-Schwarz
and the product operator bound give

    P_UV(A,B) <= ||1_A||_2 ||K 1_B||_2
               <= alpha^(1/2) alpha^(2/3)=alpha^(7/6).

Therefore alpha>=2^-6 and n>=2^44. Every positive W value consequently
has probability m*n/2^117 >=2^-40. It follows directly that H(W)<=40.
Neither equality of W probabilities nor factorization of its fibers is
assumed.

For t independent copies of the entire source, the same product norm
bound holds, but m/d=2^-t. Hence alpha>=2^-6t, n>=2^44t and each positive
fiber has probability at least 2^-40t, proving H(W)<=40t. The required
endpoint value would be 42t, so this fixed-source endpoint route is
excluded even asymptotically under arbitrary exact W coupling.

## Scope

This proof uses the particular source's exact uniform support graph and
finite eight-point norm certificate. These have not been derived for
arbitrary possible endpoint or near-endpoint secret-sharing laws. It
therefore excludes the alternative nonlinear core as an endpoint building
block, not the unrestricted endpoint or schemes approaching it. It also
does not prove the sharper candidate Q bound of 35 for this core.

Reproduce the independent finite premises with

    python research_sprint11/completion/check_hypercontractive_review.py

The matrix audit and the analytic norm, tensorization and palette arguments
are independent AI-assisted verification, not human peer review or a
historical novelty claim for the underlying norm methods.
