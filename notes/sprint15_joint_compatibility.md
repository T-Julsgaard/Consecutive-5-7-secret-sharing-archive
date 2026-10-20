# Sprint 15: a valid uniform-component reduction with exact entropy costs

20 October 2026. This note gives an exact reduction for a family of
proposed robust local inequalities. It does NOT prove Q or L3, improve
the unrestricted bound, or construct a new secret-sharing scheme. The
frontier remains `50/33 <= c(5,7) <= 8/5`. The stable manuscript is
unchanged.

## Source class and component construction

Assume a finite perfect local scheme with minimal authorized sets UT, VT,
UVW, maximal private pairs UV,UW,VW,TW, a uniform secret S, and completion
of the whole source by S together with each maximal private pair. For
this reduction do NOT impose U independent of T, V independent of T, or
U independent of V given ST. Their entropy defects are retained.

On the positive full source rows, join two rows when they have the same
value of any maximal private pair. Let Z label the connected components.
Then Z is determined by each of UV,UW,VW,TW. For a fixed private-pair
value, privacy and completion give exactly one row for every secret,
with the same probability. Thus neighboring rows have equal probability,
and every component has a uniform conditional full-row distribution.

Conditioning on Z preserves S uniformity, perfect privacy/recovery and
all four completion properties. Indeed Z is a function of each private
pair, so S remains independent of that pair after conditioning. Every
component remains connected by construction. These component sources
need not have uniform individual-variable marginals. They also need not
preserve the three independence premises; the exact counterexample
audited in `research_sprint15/components/` shows this limitation.

The useful reduction therefore keeps explicit independence defects
instead of dropping them.

## Exact local quantities

Set

    Delta = I(U;V) - I(U;V|W),
    L = I(U;W|V) + I(V;W|U),
    D = I(U;T) + I(V;T) + I(U;V|S,T).

The full original local premises have D=0. Write Delta_z,L_z,D_z for
the same quantities in a conditional component distribution, and let
d=E[D_z]. Also set

    eU=H(Z|U), eV=H(Z|V), eW=H(Z|W), j=I(Z;T).

All conditional information quantities here are averages over Z unless
a particular component value is displayed. Exact chain-rule algebra gives

    eU+eV = H(Z) + d + j - D,                       (1)
    Delta = E[Delta_z] - d - j + D - eW,            (2)
    L = E[L_z] + H(Z) + d + j - D.                 (3)

For clarity, the conditional-Markov cost has the sign

    I(U;V|S,T,Z)-I(U;V|S,T)
       = H(Z|U,T)+H(Z|V,T)-H(Z|T).

Here UT and VT recover S, Z is determined by UV, and S is independent
of TZ because Z is determined by TW. The last fact gives
H(Z|ST)=H(Z|T). This correct sign is essential: a parity component
can CREATE conditional dependence.

These identities quantify the failure of the naive assertion that
uniform conditioning preserves all local premises. For D=0,
eU+eV-H(Z)=d+j; in particular the component entropy correction in (2)
is nonpositive.

## The reduction theorem

Fix a>=0 and define the proposed robust inequality

    Delta <= a*L + (2a+1)*D.                       (R_a)

Its truth for ALL finite weighted sources in the stated exact
privacy/recovery/completion class is equivalent to its truth for the
UNIFORM CONNECTED sources in that class. This is an equivalence of open
inequality questions; it is not a claim that R_a is true.

To see this particularly simply, use completion and privacy to write

    H(UV)=H(UW)=H(VW)=H(TW)=p,
    H(full)=p+H(S).

Every residual triple determines the full source. Authorized UT and VT
recover S, while T is private. Expanding Delta,L,D then gives

    a*L+(2a+1)*D-Delta
       = a*H(U)+a*H(V)+(2a+1)*H(T)+H(T|W)
                                         -(6a+3)*H(S)
       =: F_a.                                             (4)

The root derived the following exact transfer identity, independently
audited here:

    F_a(P) - E[F_a(P|Z=z)]
       = a*I(Z;U)+a*I(Z;V)+(2a+1)*I(Z;T)+H(Z|W).             (5)

All terms on the right are nonnegative. Its proof is direct: the three
singleton entropy differences are their mutual informations with Z;
S is independent of Z; and

    H(T|W)-H(T|W,Z)=I(T;Z|W)=H(Z|W),

because Z is determined by TW. Thus if F_a>=0 holds in every uniform
connected component, it holds in the original weighted source. The
opposite implication is immediate by restriction. Equation (5) is
stronger and simpler than estimating the correction terms of (1)--(3).

There is no new general secret-sharing bound in this reduction. It
identifies exactly which uniform-source theorem would suffice, without
assuming that conditioning preserves the missing independences.

## Two concrete targets

For a=0, the robust Q target is

    Delta <= D,
    equivalently H(T)+H(T|W) >= 3H(S).                       (Q_rob)

If Q_rob holds for all uniform connected exact-completion sources,
then it holds for arbitrary weights in this class, and Q follows for
the original full local premises D=0.

For a=3, a sufficient robust target for L3 is

    Delta <= 3L+7D,
    equivalently 3H(U)+3H(V)+7H(T)+H(T|W) >= 21H(S).          (L3_rob)

The coefficient seven is allowed by the exact component entropy budget;
one need not prove a component theorem with coefficient one or four.
Both targets are statements about the JOINT decoder/fiber compatibility
under privacy and completion. Their weighted entropy forms avoid the
invalid search for a universal short deterministic statistic or strong
ordinary UV ribbon.

At the proposed endpoint, in units H(S)=33, the entropy data are

    H(U)=H(V)=H(T)=50, H(W)=42, p=84,
    H(T|W)=42, D=0, Delta=7, L=2.

Q_rob fails there by seven units and L3_rob by one unit. This means a
proof of either proposed inequality would exclude that point in the
exact-completion class. It is NOT evidence that either target is true.

Small linear searches cannot supply a counterexample to Q_rob. For a
linear source choose K spanning the common UV row space. Then K is
determined by either U or V and I(U;V|K)=0. The same elementary leakage
argument used in earlier pieces, with independence defects retained,
gives

    I(K;W) <= H(K|U)+H(K|V)+I(U;V|ST)
                                      +min(I(U;T),I(V;T)).

Also Delta<=I(K;W)+I(U;V|K). Hence Delta<=D for these linear sources.
This observation does not extend the common-row-space statistic to
arbitrary nonlinear sources. The existing nonlinear cores already show
why that replacement is unjustified.

## Exact controls and meaningful limits

The standard-library checker `research_sprint15/joint/check_component_transfer.py`
reconstructs the parity control

    S,c,k,i,j independent uniform bits,
    U=(S xor c,i), V=(S xor c xor k,j), T=(c,k),
    W=(i xor j,S xor k xor i).

Its private-pair components are Z=i xor j. There are two uniform
sixteen-row components. The original has D=0, Delta=-1,L=2; conditioning
gives d=1, E[Delta_z]=E[L_z]=0. Thus the independence loss is real and
equations (1)--(3) are sharp on an actual source. The checker verifies
them exactly.

A genuinely weighted control appends an independent Bernoulli(1/3)
variable A to U and W. There are four sixteen-row components with
different component probabilities, and Z=(i xor j,A). The checker again
verifies all identities, including (4)--(5) for a=0,1,3. Entropies are
represented exactly as rational coefficients of log2(prime), so the
Bernoulli(1/3) calculations use no floating-point entropy comparisons.
For example the extra correction in (5) at a=3 is 3H(A)>0. A negative
coefficient of log2(2) in that representation does not imply the entropy
or correction is negative; log2(3) contributes as well.

This exact finite transfer is not automatically an almost-entropic
endpoint exclusion or an improvement of the infimum. Continuity extends
a proved linear inequality to the closed cone generated by these exact
privacy/completion laws. It does not prove that every almost-entropic
point with zero normalized completion defects belongs to that closure.
Approaching schemes could have only vanishing normalized completion
defects, with no exact-completion repair known. A robust theorem with
controlled completion errors, or a valid approximation/repair theorem,
is still required before claiming a strict unrestricted lower bound.

Likewise, uniform component rows do not mean uniform U,V,T,W alphabets
or imply their conditional independence. Tensor products do not eliminate
the component defects for free: entropy and the displayed defects add.
No tensor/ergodic shortcut to zero cost is asserted.

## Next mathematical decision

The exact reduction is useful because it replaces an invalid weighted
shortcut by a valid, explicit target. A decisive next proof step would
establish Q_rob or L3_rob for uniform connected decoder/fiber systems;
an actual counterexample in that class would decisively disprove that
robust target. Neither is supplied here. It would be unproductive to
repeat the already exhausted small cyclic families or add independent
source copies without a new compatibility identity.

No manuscript theorem should change on this basis. This is a structural
reduction and an exact audit of its costs, not the requested complete
determination of c(5,7).

## Reproduction

```
python research_sprint15/joint/check_component_transfer.py
```

The script imports no other research modules or optimizers. Independent
review of the component source and reduction is being performed by the
root's separate review track. No shared reports, manuscript files or
commits were edited by this delegated subtask.
