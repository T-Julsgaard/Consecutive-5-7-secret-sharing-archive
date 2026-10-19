# Sprint 6: independent entropy-method audit

20 October 2026, Europe/Copenhagen. No improved unrestricted bound is
established here. The existing adaptive endpoint point survives one
additional exact, genuinely six-variable information-inequality screen.

## An unused six-variable family

Primary source checked directly: L. Csirmaz, *Revisiting the Stability of
the Ingleton Inequality: A Tropicalization-Free Approach*,
[arXiv:2607.16773v1](https://arxiv.org/html/2607.16773v1), Section V,
Theorem 11, equation (3). Its universally valid family is

    Ing(x,y;a,b) + Ing(x,y;c,d) + D_b
        + I(x;y)/k + (k-1) D_a >= 0,   integer k>=1,

where D_z=I(x;z|y)+I(y;z|x), and
Ing(x,y;a,b)=I(x;y|a)+I(x;y|b)+I(a;b)-I(x;y).
The source's last displayed proposed stronger family, equation (4), is
explicitly conjectural and is NOT imposed. Nor is Ingleton imposed alone.
The theorem applies to overlapping aggregate variables by deterministic
substitution, and common conditioning is valid by conditioning a finite
distribution and then taking almost-entropic limits.

`research_sprint6/audit/six_variable_sum.py` evaluates the proven family on
`research_sprint5/adaptive_s3_4_2_cuts_exact.json`. The declared group pool
has 33 masks: eight original singletons, all earlier/later source blocks
and their union, E/B/C/A/M at orientations 0 and 3, and every maximal
private five-set. The eight conditioners are empty, the secret, E at
orientations 0 and 3, earlier-source prefixes of lengths 1,2,3 and one
later source. Groups may overlap, and may become constant after
conditioning. The exact pool and conditioners are saved in the result.

For fixed x,y, the c,d choice minimizes its Ingleton term independently.
For fixed x,y,a,b, let J=I(x;y), D=D_a and let L be the remaining constant
term after that c,d minimization. The family value is

    L + J/k + (k-1)D.

All values are integers divided by one common entropy denominator. If
D>0, the minimum over integer k>=1 is attained at one of
max(1,floor(sqrt(J/D))) and the next integer. This follows either by
convexity or the successive difference D-J/[k(k+1)]. The integer square
root of floor(J/D) locates these candidates without floating point.
If D=0 and L>=0, all k pass. If D=0 and L<0, choosing
k=floor(J/(-L))+1 gives an explicit finite violation. Thus the test does
not truncate the infinite parameter family.

**Exact outcome:** 3,776,382 x,y,a,b cases, including the independent c,d
minimum, pass for every integer k>=1. The implementation evaluated
5,275,146 finite parameter minima in 7.2 seconds using only standard
Python integer arithmetic after rational input conversion. Minimum tested
slack is zero. The common entropy denominator is
58989212521094492736. Results are in
`research_sprint6/audit/six_variable_sum_result.json`.

This is a demonstrated limitation on this explicit finite substitution
pool, not on all six-variable substitutions, all entropy inequalities, or
the existence of almost-entropic adaptive extensions. The surviving point
is still only a relaxation point. It gives no secret-sharing scheme.

## Why a tempting common-information shortcut remains invalid

At the original endpoint, B=(E,X0) and C=(E,X5) both have product laws,
and E,X0,X5 are pairwise independent. Their mutual information beyond E
is 16/33. These local independence facts alone do not produce a common
variable of entropy I(B;C).

An exact counterexample to that local inference uses independent fair
bits X,Y and independent N with P(N=1)=1/4, setting E=X xor Y xor N.
Every pair from E,X,Y is independent, but conditioned on either E value
the X,Y support graph is the connected complete bipartite graph K2,2.
Consequently every variable determined by both B=(E,X) and C=(E,Y) is a
function of E. Nevertheless I(X;Y|E)>0: for E=0 the probability of X=Y=0
is 3/8 whereas the product of its marginal probabilities is 1/4.
Thus I(B;C)>H(E), exceeding the entropy of the maximal common function.
This counterexample is local; it is not a seven-person scheme and does
not disprove a future argument using all seven perfect decoders.

`check_entropy_mechanisms.py` independently checks all rational
probabilities, pairwise independence, graph connectivity and conditional
dependence. It also compares the parameter minimum rule above with brute
force for 10,100 small integer pairs, with an exact bound on the tail.

## Finite endpoint fibers: valid consequence, unresolved robust bridge

For an actual finite scheme with uniform secret alphabet size s, suppose
an endpoint equality gives H(Xi|X_M)=H(S), where M is a maximal private
five-set missing Xi and one other participant. Recovery and privacy imply

    H(Xi|X_M,S)=H(Xi|X_M)-H(S|X_M)=0.

For every supported M value, Xi therefore bijectively encodes S and has
exactly s equally probable conditional values. The whole tuple also is a
deterministic function of (X_M,S) at the endpoint, so each M fiber in the
full support has s rows of equal probability. This holds for every
maximal private five-set at the recorded endpoint profile.

Join support rows when they agree on any maximal private five-set. Every
connected component is uniform, because probabilities are equal on each
edge. Its component label Q is determined by every maximal private
projection. Conditioning on Q preserves perfect sharing, the uniform
secret, and these equal-size fibers.

**The component label is in fact trivial at this endpoint.** For each Q
value, apply the existing universal average-share bound to that conditional
perfect scheme. Averaging gives

    average_i H(Xi|Q) >= (50/33) H(S).

The unconditional average is exactly this value. The difference is the
nonnegative average of I(Xi;Q), so equality holds. Dihedrally symmetrize the
conditional entropy profile averaged over Q. It is still a valid
almost-entropic perfect-sharing profile at the endpoint, so the proved
original-face uniqueness applies. In particular its total-share entropy
equals the unconditional total-share entropy 267 H(S)/33. Consequently

    I(X_P;Q)=H(X_P)-H(X_P|Q)=0.

But Q is determined by X_P, so H(Q)=0. The support graph is connected and
the whole share tuple is uniform on its support. This is a consequence for
actual finite entropy-endpoint schemes, not an exclusion of their existence.
It does not imply that B,C admit common information of entropy I(B;C).

For completeness, the argument does not require starting from a
distributionally symmetric scheme. Dihedral symmetrization is applied to
entropy profiles. Face uniqueness forces the total-share entropy and the
average maximal-private entropy. Since each H(X_P|X_M,S) is nonnegative,
their zero average makes each vanish. This suffices for the equal-size
uniform-fiber step. One may alternatively first concatenate all fourteen
dihedral images of a scheme.

For a scheme actually attaining the *alphabet* ratio 50/33, every singleton
entropy must also equal its alphabet logarithm and the maximum. With
uniform secret size s, every actual share alphabet therefore has size
s^(50/33). Integer prime valuations imply s=t^33 and each share alphabet
t^50 for an integer t. Full uniformity then gives global support size
t^267, every maximal private projection size t^234, and every minimal
authorized projection size t^250. These necessary cardinalities are
consistent as integers; no combinatorial impossibility is inferred.

This exact support argument has no demonstrated normalized stability
version. Along a block sequence, an entropy error epsilon after H(S)=1
normalization means epsilon H(S) in the actual unnormalized distribution;
it can grow even while epsilon tends to zero. Deterministic-decoder error
bounds based on this residual do not then vanish uniformly. Thus even a
future contradiction for the exact finite fibers would not by itself
exclude approaching schemes or raise the infimum. A robust closed
entropy obstruction, or a separate dimension-independent stability
theorem, remains necessary for that stronger conclusion.

## Reproduction

    python research_sprint6/audit/six_variable_sum.py research_sprint5/adaptive_s3_4_2_cuts_exact.json --seconds 30
    python research_sprint6/audit/check_entropy_mechanisms.py

This audit introduces no new general inequality or historical novelty
claim. It records a previously unused proven family, its exact tested
scope, and the missing common-information/stability premises. The stable
manuscript is unchanged.
