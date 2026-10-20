# An entropic nonlinear control at the exact three-share marginal

20 October 2026. This is a proof-method control, not a construction for
Gamma(5,7) and not a new bound on its unrestricted complexity.

## What the control establishes

The conditioned endpoint profile on U=X0, V=X5, T=X3 and S, with
E=(X1,X2,X4) contracted, is itself realizable up to the integer scale 33.
Moreover it is realizable with **no nonconstant deterministic common
function of U and V**, despite I(U;V)=16 bits. All the secret privacy,
decoding and conditional independence equations on these four labels hold.

Thus substituting a linear intersection/common component for the
U,V correlation fails even when these exact endpoint numbers and the
three-share secret-sharing requirements are retained. The fourth share W
is missing. Its simultaneous compatibility is the essential unresolved
condition; this control does not settle that condition.

## Elementary blocks

For m=4 or m=2, sample independently S,c uniform in Z/mZ and k,i,j uniform
bits. Put g(j)=1+j for m=4, and g(j)=1 for m=2. Define

    T=(c,k), U=(S-c,i), V=(S-c-k g(j),j),

where first coordinates are taken modulo m. The tuple has respectively
128 or 32 equally likely outcomes.

Both UT and VT recover S. Write a=U_first and b=V_first. From U,V one
can recover k: a-b is either 0 or the nonzero element g(j), and these two
possibilities are distinct. Then (S,U,V) determines c and hence T.
The law of U,V does not depend on S, since a=S-c is uniform independently
of S. U and T are independent; V and T are independent. Conditional on
S,T, the remaining U and V randomness comes from the independent bits i,j.
Consequently I(U;V|S,T)=0.

Every subset projection is uniform. Entropies in bits are:

| Quantity | m=4 | m=2 |
|---|---:|---:|
| S | 2 | 1 |
| U,V,T individually | 3 | 2 |
| UV | 5 | 4 |
| UT,VT | 6 | 4 |
| US,VS,TS | 5 | 3 |
| UTS,VTS | 6 | 4 |
| UVS,UVT,UVTS | 7 | 5 |

The finite enumeration independently checks each projection count,
independence and decoding equation. These are exact integer probability
checks, with no numerical logarithms.

## Exact match to the endpoint marginal

Take sixteen independent m=4 blocks and one independent m=2 block,
concatenating the corresponding variables. Entropy additivity gives

    H(S)=33, H(U)=H(V)=H(T)=50,
    H(UV)=84, H(UT)=H(VT)=100,
    H(US)=H(VS)=H(TS)=83,
    H(UVS)=H(UVT)=H(UVTS)=117,
    H(UTS)=H(VTS)=100.

These are all sixteen coordinates of the saved endpoint marginal on
U,V,T,S, multiplied by 33. In particular I(U;V)=16. The total source
space has 2^117 outcomes, but checking its two factors and additivity
avoids enumerating that space.

## Why the common function is constant

Make the bipartite support graph with left vertices U and right vertices V.
For j=0 the edges join a to b=a and b=a-1. The resulting two-edge walks
connect successive a modulo m. Both i copies of each a have the same
neighbors, and every j=1 vertex attaches to this component. Thus the
support graph is connected for both blocks.

The bipartite support graph of the independent product is also connected
on its synchronized left and right vertex sets. Between any two left
vertices, choose an even walk in each factor, padding shorter walks by
two-step backtracking. Taking the walks simultaneously connects the
product vertices. Every right vertex has a left neighbor.

If F(U)=G(V) almost surely, its value agrees on every support edge and
therefore on every connected component. It is constant here. In contrast,
two linear observations of a uniform finite-field source have a common
linear observation of entropy I(U;V), namely their row-space intersection.
This control has positive I(U;V), so its law cannot be such a uniform linear
observation law even after separate bijective relabelings of U and V.
Its entropy marginal alone can have linear realizations: we make no claim
that these four-label entropy numbers exclude linear rank functions.

## Limit and next question

There is no W in this construction, no E variable, and no other cyclic
shares. In particular it gives neither an unrestricted scheme below 8/5
nor an entropic realization of the full five-label local endpoint.

A precise candidate suggested by the linear proof is

    H(W)+H(U)+H(V)+H(S) <= 2H(UV),

under the local decoding, privacy, independence and reversibility
requirements specified in sprint10_quantitative_candidates.md. It is
**not proved for general random variables**. At the target profile its
right side minus left side is -7 bits. In the symmetric notation
H(U)=H(V)=H(T)=q, H(S)=s, H(UV)=p, the Markov equality gives p=3q-2s,
so the proposed inequality reads H(W)<=4q-5s. The actual F17 conditioned
profile q=8,s=5,p=14,H(W)=7 saturates it.

The appropriate next step is a proof or an actual counterexample to a
fully stated local inequality, including an almost-entropic/quantitative
version if it is to improve the unrestricted infimum. Assuming the
correlated U,V core has a deterministic common part is not available.

## Reproduce

    python research_sprint10/root/nonlinear_core.py

Independent audit and enumeration:

    python research_sprint10/candidates/check_nonlinear_core_review.py

See sprint10_nonlinear_core_review.md. No novelty claim is made for the
elementary sharing primitive. Its purpose is an exact numerical and
probabilistic control of this research argument.
