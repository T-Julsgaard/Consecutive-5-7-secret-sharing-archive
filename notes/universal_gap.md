# A uniform lower bound for arbitrary perfect cyclic (5,7) schemes

Research date: 19 October 2026. The argument below applies directly to the
original access structure, including nonlinear schemes. It does not use
unrestricted duality or Ingleton's inequality as an unrestricted premise.

## First explicit bound

**Theorem.** Every finite perfect cyclic (5,7) scheme has maximum entropy
ratio at least **50/33**. Consequently

    50/33 <= c(5,7) <= 8/5.

In particular, c(5,7)>3/2. This is a uniform improvement of 1/66 over the old
lower bound, rather than merely exclusion of finite attainment. It does not
determine the unrestricted optimum. The exact arithmetic certificate is
`robust_round4/entropy/sharpened_k_4.json`, checked by the separately implemented,
standard-library program `robust_round4/entropy/check_finite_k.py`.

The new ingredient is a conditional, quantitative refinement of the
spectator-preserving construction in L. Csirmaz, *Revisiting the Stability of
the Ingleton Inequality: A Tropicalization-Free Approach*,
[arXiv:2607.16773v1](https://arxiv.org/html/2607.16773v1), Construction 1,
Lemma 6, and Construction 2. The source supplies the construction; the
conditional initialization and sharper averaging estimate below are derived
here. They should not be misidentified as literal statements of its Lemma 7.

## The extension lemma actually needed

Let an almost-entropic profile contain labels a,x,y, an arbitrary tuple of
additional spectators, and a tuple E determined by both x and y. Write

    D = I(a;x|y)+I(a;y|x),       J_E = I(x;y|E).

For every integer k>=1 and real lambda>=0 there is an almost-entropic
extension of the **entire original profile** by W with

    H(W|x,y)=0,       H(E|W)=0,
    r+lambda*e <= [1+lambda*(k-1)/2]*D + J_E/k,        (1)

where r=I(a;x,y|W) and e=H(W|x)+H(W|y).
Only the entropy extension is asserted; W need not be an exact finite
random variable. Shannon inequalities on that extension are sufficient.

### Conditional construction, with spectators preserved

Use the source's Construction 1 with M={x,y}, but initialize z_0 as a
deterministic duplicate of E instead of a constant. The source's inductive
copy construction z_(i+1)=(r_i,z_i), with r_i a copy of a over (M,z_i), still
gives

    H(S,a,z_i)=H(S,z_(i+1))                  (S subset M),
    H(z_i|J,M)=i*H(a|M)                     (J subset aT).

The initial conditional entropy is zero because E is determined by M.
Every z_i determines E. The elementary induction underlying Claim 3 now
gives H(z_i|S)<=H(E|S)+i*H(a|S); the extra initial term vanishes for
S={x} and S={y}.

Apply the source's Lemma 6 to each z_i over the full original tuple N=aMT,
retaining all other labels as spectators. The resulting w_i satisfies
H(J|w_i)=H(J|z_i) for every original subset J. More explicitly the reduction
subtracts alpha_i=H(z_i|N)=i*H(a|M) from every entropy involving the new
auxiliary. Hence

    H(w_i|x,y)=0,             H(E|w_i)=0,
    H(w_i|x)<=i*I(a;y|x),    H(w_i|y)<=i*I(a;x|y),
    I(x;y|w_(i+1))=I(x;y|a,w_i).

Also w_0 is equivalent to E, including its joint entropies with every
original spectator. These are an explicit modification of the source
construction, not an assumed lifting of arbitrary conditional extensions.

### Sharper averaging

Set e_i=H(w_i|x)+H(w_i|y), r_i=I(a;x,y|w_i), and

    q_i=I(x;y|w_i)-I(x;y|w_(i+1)).

Since H(w_i|x,y)=0, two chain-rule identities give

    I(a;x|y,w_i)=I(a;x|y)-I(a;w_i|y),
    I(a;y|x,w_i)=I(a;y|x)-I(a;w_i|x).

Their sum D_i is at most D. Another chain-rule identity and the recursion
give r_i=D_i+q_i, so r_i<=D+q_i. Therefore

    sum_(i=0)^(k-1) (r_i+lambda*e_i)
       <= [k+lambda*k*(k-1)/2]*D + J_E.

Here the q_i telescope and the final conditional mutual information is
nonnegative. Individual q_i need not be nonnegative. Choose a summand no
larger than the average and discard the other auxiliaries. This proves (1).

## Application and the exact certificate

Normalize H(S)=1. Average a scheme's entropy profile over the dihedral
symmetries of the seven-cycle. The almost-entropic cone is convex and is
closed under scaling, so the averaged normalized profile is almost
entropic. All original perfectness equations are preserved. Its singleton
entropy h_1 is the original average share entropy, at most the maximum.
It is unnecessary to assume the original distribution is symmetric.

Use tuples of shares with masks

    E=22={1,2,4},   x=B=23={0,1,2,4},
    y=C=54={1,2,4,5},   a=A=86={1,2,4,6}.

Their labels may be made distinct deterministic aggregates while retaining
all eight original variables, including the secret, as spectators. Overlap
of the underlying tuples does not violate the source's disjoint-label
partition. Deterministic aggregation is continuous on entropy coordinates
and therefore also valid on almost-entropic profiles.

With k=4 and lambda=1, (1) gives

    (5/2)*D + (1/4)*J_E - r - e >= 0.                 (2)

The rational certificate combines (2) with 23 elementary nine-variable
Shannon inequalities, using only original perfectness, dihedral symmetry,
H(E|W)=0 and H(W|B,C)=0. Its sum proves h_1>=50/33. The independent checker
regenerates the access rule as five consecutive positions, constructs every
entropy substitution independently, checks the dual with exact fractions,
and checks a relaxation witness against every nine-variable elemental
inequality. The witness certifies sharpness only for this specified
relaxation; it is not a secret-sharing construction.

Finally take a uniform secret in any finite perfect alphabet scheme.
H(X_i)<=log|X_i| and H(S)=log|S| transfer the entropy lower bound to its
alphabet-log ratio. Taking the infimum preserves this same uniform bound.

## Independent scrutiny and limitations

The parent derived the conditional initialization and sharpened chain-rule
estimate. A separate literature agent checked them against the full primary
construction and independently verified both identities. The entropy agent
generated exact certificates and independently reimplemented the arithmetic
checker. A further adversarial review is recorded separately when complete.
These are AI-assisted checks, not independent human peer review.

The recent source's general extension theorem is prior work; applying it
through the conditional refinement and cyclic certificate is the contribution
under investigation. Historical priority remains subject to the dated
literature audit. No claim of a complete unrestricted solution is made.
