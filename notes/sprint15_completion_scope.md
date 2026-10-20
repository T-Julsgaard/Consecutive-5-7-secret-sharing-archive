# Piece 15: the exact-completion restriction cannot be hidden

20 October 2026. No new unrestricted bound is established. This note
audits the scope of the positive component reduction in
`sprint15_joint_compatibility.md` and gives a reproducible error identity.

## What would and would not pass to a limit

Let C be the finite local laws with a uniform secret, perfect access
structure UT, VT, UVW, and exact completion of the whole source by S and
each maximal private pair UV,UW,VW,TW. The component theorem proves an
equivalence of robust inequality questions inside C. A proof for every
uniform connected law in C would therefore prove the same inequality
for all weighted laws in C and their normalized entropy closure.

That closure is not automatically the intersection of the almost-entropic
cone with the equations defining C. A sequence of actual cyclic schemes
approaching the forced endpoint need only have vanishing NORMALIZED
completion defects, not exact completion at every finite stage. No density
or repair theorem putting this sequence in the closure of C is proved.
Thus the component theorem alone does not yet supply an argument excluding
the unrestricted infimum, even if its proposed component inequality were
proved. This is an additional missing step, separate from proving that
inequality.

This distinction has a real precedent: Kaced--Romashchenko, *Conditional
Information Inequalities for Entropic and Almost Entropic Points*,
[primary paper](https://arxiv.org/pdf/1207.5742), Section V-A, Theorem 5,
gives conditional inequalities valid for finite distributions but invalid
at almost-entropic points satisfying their zero constraints. Their result
is a warning about the inference, not a counterexample to our particular
completion class or to Q/L3. No claim that this specific density theorem
is false is made here.

## A formula retaining the completion errors

Allow arbitrary finite perfect laws for the same local access structure,
without imposing either completion or the three additional independences.
Write X=(S,U,V,T,W), and use Delta,L,D as in the joint note. For a>=0 put

    F_a = aL+(2a+1)D-Delta,
    J_a = aH(U)+aH(V)+(2a+1)H(T)+H(T|W)-(6a+3)H(S).

For a private pair AB define epsilon_AB=H(X|S,A,B), and for an authorized
triple ABC define epsilon_ABC=H(X|A,B,C). Exact entropy expansion gives

    F_a-J_a = -(2a+1)*epsilon_UV
              -(a+1)*(epsilon_UW+epsilon_VW)
              +(2a+1)*(epsilon_UVW+epsilon_UVT)
              +epsilon_TW.                                  (1)

Proof: privacy gives H(AB)=H(X)-H(S)-epsilon_AB. Authorized triples give
H(ABC)=H(X)-epsilon_ABC. UT and VT recover S and S is independent of T,
so D=H(U)+H(V)+H(T)-H(UVT)-H(S). Expanding Delta and L and substituting
these relations cancels every H(X) term and gives (1). No missing error
is silently set to zero. On C every epsilon vanishes and F_a=J_a.

For reference, epsilon_UVW and epsilon_UVT are no larger than epsilon_UV
by conditioning and authorized recovery. In particular, if all four
private completion errors vanish after normalization, every correction
in (1) vanishes after normalization. This transfers VALUES of F_a and
J_a at that limit. It does not prove either value is nonnegative there:
we still lack a theorem applying to those approaching laws.

## Actual control showing completion is essential to the weighted form

Take independent uniform bits S,R,A,B and define

    U=(R,A), V=(R,B), T=S xor R, W=S xor R xor A xor B.

All sixteen coalitions have precisely the required privacy/recovery
behavior. U is independent of T, V is independent of T, and U,V are
independent given ST. The first three completing private pairs UV,UW,VW
recover X together with S. TW does not: with S,T,W fixed, R and A xor B
are known, but there is one remaining bit distinguishing A and B. Thus

    epsilon_UV=epsilon_UW=epsilon_VW=0,
    epsilon_TW=1,
    epsilon_UVW=epsilon_UVT=0.

Directly Delta=L=D=0, while J_a=-1 bit for EVERY a. Equation (1) reads
0=(-1)+1. Hence the proposed weighted forms cannot be asserted for all
perfect local schemes after discarding their completion hypotheses.
This is NOT a counterexample to Q, L3, or the proposed robust inequality
F_a>=0. The error identity explains exactly why it is not one.

## Consequence for the next research piece

A decisive proof should target an inequality applicable to approximate
completion, for example

    Delta <= 3L+7D+K*sum_AB H(X|S,A,B),                       (2)

with a finite source-independent K and the sum over the four private pairs,
or a different uniformly vanishing error bound. Equation (2) is an OPEN
target, not a proved inequality, and no claim is made that such a K exists.
A direct almost-entropic proof or a justified completion-repair theorem
would also address the gap. Merely proving an exact support theorem and
then invoking continuity would not.

The uniform connected class remains a useful adversarial test for (2):
it can disprove the proposed theorem if a valid counterexample is found.
No such counterexample is produced here. Large repeated design searches
are not justified by this reduction alone.

The exact symbolic identity and sixteen-row control are checked by
`research_sprint15/root/check_completion_errors.py`. The coefficient
identity is affine in a, so checks at a=0,1 verify it for all a; the
research value a=3 is additionally checked. Independent review is in
`sprint15_independent_review.md`. Stable manuscript and main bounds remain
unchanged.
