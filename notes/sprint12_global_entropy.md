# Piece 12: global conditions, auxiliary availability, and precise limitations

20 October 2026. This bounded analysis establishes no improved cyclic bound.
The unrestricted optimum remains between 50/33 and 8/5. It audits whether the
full seven-participant conditions supply one of piece 11's sufficient
obstructions. A global low-budget-statistic or adequate-ribbon theorem at the
forced endpoint is still missing.

## 1. The actual global schemes test the two mechanisms differently

The exact checker `research_sprint12/entropy/check_global_actual_obstructions.py`
uses an independent finite-field elimination implementation on both saved F17
and F101 constructions. It checks all fourteen dihedral images of

    E=(X1,X2,X4), U=X0, V=X5, T=X3.

For each of the two authorized bases EUT and EVT, the forty original field
symbols are independent and recover the five-dimensional secret. Express each
secret row uniquely as a linear combination of that basis. Its U component
defines a five-dimensional statistic A_U; analogously the V component gives
A_V. In every context the checker verifies

    H(A_U|E)=H(S)=5,
    H(S|E,T,A_U)=0,
    I(U;V|E,A_U)=0,

and the corresponding V statements. A_U is explicitly a function of U; the
decomposition and recovery are verified by exact modular arithmetic, not a
floating-point rank computation. Thus the actual globally optimal LINEAR
schemes do have the short statistics needed by the sufficient-statistic lemma.

By contrast their conditional U,V variables have two dimensions of common
linear information in every context:

    I(U;V|E)=2>0.

For linear sources this is the dimension of their conditional common row
space, so choose a two-dimensional common variable K. Then
I(K;UV|E)=I(K;U|E)=I(K;V|E)=2. The proposed ribbon point (1/2,2/3) would require
2>=7/3 and therefore FAILS in every context. In fact any ribbon point whose
two coefficients sum to more than one fails there.

These examples satisfy the actual full seven-participant privacy, decoding,
authorized-five independence, private-five completion and endpoint-style
conditional Markov properties. Thus these qualitative properties cannot
force the proposed strong ribbon in some context. They do not refute the
alternative that a short statistic always exists, nor a statement using the
full numerical 50/33 face, which differs from the 8/5 constructions.

## 2. Literal coalitions cannot supply the missing endpoint statistic

The same exact checker evaluates the universal sufficient-statistic budget at
the forced endpoint for ALL 256 groups A of the eight original labels,
including the secret. With common conditioning E the budget is

    H(A|E)-H(S)+H(S|E,A,T)+I(S;E,T,W)
       +I(U;V|E,A)+H(A|E,U).

Its minimum is 16/33, attained precisely when A is contained in E (including
the empty group). The target interaction information is 7/33, so this gives
only the familiar trivial upper bound by I(U;V|E), not the needed exclusion.

Exactly sixteen literal groups satisfy H(A|E,U)=0. Exactly eight also decode S
with E,T; each of those has H(A|E)=50/33, rather than H(S)=1. Therefore the
desired auxiliary cannot simply be a selection of original labels. A useful
global proof would need a genuine function, an auxiliary justified by a new
availability theorem, or a different quantitative argument. This small exact
audit does not exclude such functions or randomized auxiliaries.

## 3. Independent residuals of every authorized basis are available

There is a natural way to expose the full global source structure. Let X be
the whole participant tuple, and let Y_i be one of the seven authorized
five-share tuples. Set r_i=H(X)-H(Y_i).

For exact finite ALPHABET-endpoint attainment with uniform secret, piece 6's
uniformity theorem supplies a uniform full support, uniform singleton shares,
and an independent uniform product on Y_i. Every Y_i value consequently has
the same number of full completions. Label that fiber by R_i. This gives an
EXACT finite independent residual:

    H(R_i)=r_i, I(R_i;Y_i)=0,
    H(X|Y_i,R_i)=0, H(R_i|X)=0.

At the endpoint, r_i=17/33. Equivalently every authorized five-share tuple can
be supplemented by an independent residual of alphabet b^17. All seven
labelings may be chosen simultaneously as functions of X; no independence
between the different R_i is asserted by this argument.

For general finite distributions, exact independent residuals of this entropy
need not exist. Their required ENTROPY EQUALITIES do exist on the
almost-entropic closure by conditional source coding. For a fixed finite law,
encode X^n with Y_i^n available to the decoder at rate r_i+epsilon. The code
index R_i is deterministic from X^n, and the decoding error tends to zero.
Fano's inequality gives H(X^n|Y_i^n,R_i)=o(n). Therefore

    H(R_i|Y_i^n)>=n r_i-o(n),
    H(R_i)<=n(r_i+epsilon),
    I(R_i;Y_i^n)<=n epsilon+o(n).

Choose the finite seven codes simultaneously, then take normalized entropy
limits with epsilon tending to zero. All desired equalities hold in an
almost-entropic extension. This does NOT assert finite exact independence or
finite zero-error reconstruction for the original unblocked source. The same
extension statement passes to an original almost-entropic limit by bounded
entropy and a diagonal subsequence.

The coding ingredient is the classical Slepian--Wolf theorem, not a new
coding theorem: D. Slepian and J.K. Wolf, *Noiseless Coding of Correlated
Information Sources*, IEEE Transactions on Information Theory 19(4), 471--480
(1973), https://doi.org/10.1109/TIT.1973.1055037. A primary scan is available at
https://web.mit.edu/6.454/www/www_fall_2001/kusuma/slepwolf.pdf.

## 4. But all these residual equalities alone have a Shannon barrier

The availability is rigorous; it does not by itself imply an improved bound.
For ANY polymatroid h on an original ground set Omega, put H=h(Omega) and
r_i=H-h(Y_i). Add auxiliary elements with independent modular weights r_i.
The direct-sum polymatroid on original set A and auxiliary set J is

    g(A,J)=h(A)+sum_(i in J) r_i.

Now truncate its rank at H:

    h_tilde(A,J)=min(g(A,J),H).                       (B)

Direct sum with nonnegative modular weights preserves monotonicity and
submodularity. Truncation at a constant preserves them as well. For clarity,
submodularity follows by three cases: if both operand ranks are below H use
the original inequality; if both are above H the truncated sum 2H suffices;
if only one is above H, the union contributes at most H and the intersection
at most the smaller untruncated operand. Nonnegativity and the empty-set value
are immediate. Thus (B) is a polymatroid for arbitrary h, not only entropic h.

Because every original h(A)<=H, the whole original profile is unchanged.
Furthermore h_tilde(R_i)=r_i, h_tilde(Y_i,R_i)=H and
h_tilde(Omega,R_i)=H. These are exactly independence of R_i and Y_i,
completion of the whole source from Y_i,R_i, and determinism of R_i from X.

For our endpoint, in integer units, formula (B) is simply

    h_tilde(A,J)=min(h(A)+17|J|,267).

The exact checker `check_basis_residual_extension.py` reconstructs all 32,768
coordinates of this fifteen-label extension and verifies all 860,175 elemental
Shannon inequalities, with minimum slack zero. Every original perfectness
relation is preserved and all seven residual equalities hold. In this witness
the seven residuals even happen to be mutually independent, since their total
weight 119 is below 267; that stronger property is not claimed to be generally
available for actual sources.

No search or numerical solver is used. The general truncation proof explains
the exact certificate. The particular extension is NOT asserted almost
entropic or realizable as a scheme. It proves that merely adding these valid
residual-availability equalities and Shannon inequalities cannot exclude the
endpoint. New cross-basis information restrictions would be necessary.

## 5. A robust local barrier to short-statistic compression

This auxiliary observation concerns the already obstructed alternative local
core from piece 11, not a full cyclic scheme and not a new W search.

For each Z4 block write U=(a,i). After removing the known c, the secret decoder
with T=(c,k) reveals the query a when k=0 and a+i when k=1. The pair of queries
determines (a,i). The two V queries likewise determine (b,j). For the binary
block the only needed query is a. Let R denote all queries for t copies of
the full sixteen-plus-one-block core. R is the canonical decoding statistic
and H(R)=49t, whereas H(S)=33t.

For ANY deterministic A=f(U^t), T is independent of (R,A). The selector k picks
one query from each pair uniformly and always includes each binary query.
Conditional Shearer, with inclusion probability at least one half, gives

    H(R|A)<=2 H(S|A,T).

One can see the cover inequality directly: order the query variables, expand
each selected-tuple entropy by the chain rule, and replace its conditioning
by all earlier queries. Averaging includes each resulting nonnegative term
with probability at least one half. No independence between query coordinates
or between A and individual blocks is assumed.

Consequently

    H(A)>=I(A;R)>=49t-2H(S|A,T).

If normalized decoding uncertainty tends to zero, H(A)>=49t-o(t), so a
33t+o(t) deterministic statistic cannot be recovered by asymptotic block
compression. This strengthens the exact decoder-row observation and blocks
an unproved appeal to coding to extract a secret-entropy statistic from this
fixed local core. It does not treat randomized A or nearly deterministic A,
and does not prove a global failure or success of the desired extraction.

## 6. Research assessment

The full endpoint still has no proved short-statistic or strong-ribbon
availability theorem. Literal coalitions and the natural simultaneous
independent-basis residuals supply no Shannon-level separation. The actual
globally valid schemes show why the ribbon route needs numerical endpoint
conditions or a complementary statistic argument. The local nonlinear core
shows why even approximate deterministic-statistic compression is not generic.

A productive global continuation would need a new cross-basis compatibility
theorem using the simultaneous five-share decoders and private completions,
or an actual nonlinear global design evading the existing obstructions. These
are open requirements, not demonstrated sufficient search recipes. No larger
copy LP, entropy library scan, or fixed-core W search was initiated here.
