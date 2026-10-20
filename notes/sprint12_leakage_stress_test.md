# Piece 12: testing the proposed leakage inequality against our existing proof

20 October 2026. This calculation is an audit of a proposed next direction.
It reproduces the existing barrier rather than improving the main bound.
The independently proposed weaker target in `sprint12_creative_independent.md`
is useful only if a new argument can go beyond the calculation below.

Suppress the common conditioning tuple E, and use the exact local premises
from `sprint11_inequality.md`. Put

    Delta = I(U;V)-I(U;V|W),
    L = I(U;W|V)+I(V;W|U),
    J = I(U;V).

The endpoint, in units H(S)/33, has Delta=7, L=2, J=16.
Q would say Delta<=0. The weaker CONJECTURAL inequality Delta<=3L would
still exclude the endpoint because 7>6. Neither implication is proved here.

## An exact auxiliary identity

For any auxiliary K, define e_U=H(K|U), e_V=H(K|V). The expression

    e_U+e_V + I(U;T)+I(U;V|ST)+I(S;W|T) - I(K;W)

is EXACTLY the sum of these eight nonnegative Shannon terms:

    I(U;T|K),       I(K;S|UT),       I(K;ST|V),
    I(U;V|KST),     H(K|UVST),       I(K;T|W),
    I(S;W|KT),      H(K|STW).

Thus under U independent of T, the ST Markov condition, and TW privacy,

    I(K;W) <= e_U+e_V.                            (A)

The V independent of T premise gives a symmetric identity as well.
No replacement of mutual information by a deterministic common part is made.
The displayed identity even gives explicit defect terms if those premises
hold approximately. It uses fewer than the full privacy/completion premises;
those unused requirements are possible places to seek a stronger argument.

If H(K|UV)=0, the chain rule gives the exact relation

    Delta+L = I(W;UV) = I(K;W)+I(W;UV|K).

Write r=I(W;UV|K) and e=e_U+e_V. Combining with (A) gives

    Delta <= r+e-L.                               (B)

## Why the existing extension stops exactly at the endpoint

Apply the already established almost-entropic extension lemma from
`universal_gap.md` with a=W, x=U, y=V and lambda=1. For every positive
integer k it supplies K determined by UV, retaining every original spectator,
with

    r+e <= (k+1)L/2 + J/k.

Consequently the following implication is justified on the almost-entropic
cone, not just for finite exact distributions:

    Delta <= (k-1)L/2 + J/k.                       (C)

With common conditioning E, apply the same eight-term identity conditioned
on E, and use the existing conditional initialization that makes K determine E.
This avoids assuming an arbitrary conditional extension can be lifted.

At the endpoint, (C)'s right side is k-1+16/k in the stated integer units.
Its minimum over ALL positive integers is 7 at k=4. The successive difference
is 1-16/[k(k+1)], negative for k=1,2,3 and positive for every k>=4.
Thus this route reaches equality, rather than the strict inequality needed
to exclude the endpoint. Increasing k, optimizing a float parameter, or
relabeling this same source cannot improve that conclusion.

This is the SAME source mechanism already used for the 50/33 certificate:
in the full problem x=(E,U), y=(E,V), a=(E,W). It is not a newly discovered
non-Shannon inequality or an independent improvement of the lower bound.
The transparent reduction explains why a tempting first attempt at the new
leakage target fails. The proposed coefficient 3 requires an additional
mathematical ingredient, not a more accurate use of this one.

## Checks and consequence for the next piece

`research_sprint12/audit/check_leakage_identity.py` expands all terms as
exact rational coefficient vectors on six labels, verifies the eight-term
identity and the chain rule, and checks the all-integer minimum analytically.
The independent creative reviewer derived the auxiliary bound separately;
its correction from an initially weaker estimate is included in (A).
These are AI-assisted checks, not human peer review.

The preferred next proof question is whether the FULL privacy and completion
premises force a stronger leakage tradeoff such as Delta<=3L, or whether
an actual finite nonlinear distribution refutes that conjecture. Any useful
affirmative result must hold on the closed almost-entropic endpoint face,
or include source-uniform error terms for approaching schemes. A finite
exact implication alone does not settle the infimum. A proof of this weaker
target would exclude 50/33; it would still not by itself prove the optimum 8/5.
