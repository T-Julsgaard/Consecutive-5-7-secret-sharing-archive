# Piece 10: conditional four-participant reduction and a linear obstruction

20 October 2026. This investigation establishes no new unrestricted bound and
constructs no nonlinear scheme. Its purpose is to isolate the quantitative
endpoint difficulty in a smaller exact information problem, and to audit a
tempting but invalid common-information shortcut.

## 1. The smaller conditional access structure

Let E=(X1,X2,X4), U=X0, V=X5, T=X3 and W=X6, and retain the secret S.
Conditioning on each positive value of E preserves the perfect access rules:
E itself is private, so the conditional secret has the original law. The
residual minimal authorized sets are

    UT, VT, UVW.

Every other residual pair is private, and every residual triple is authorized.
This is access structure #12 in Stinson's 1992 table, with P1=U, P2=T,
P3=V, P4=W. It is not the king-and-pawns access structure: TW is private.

Primary source: D.R. Stinson, *An Explication of Secret Sharing Schemes*,
Designs, Codes and Cryptography 2 (1992), 357--390,
https://www.terpconnect.umd.edu/~abarg/626/Stinson%20Secret%20Sharing%2092.pdf,
Table 1, Theorem 6.1 and Theorem 8.1. The ordinary optimal maximum share ratio
for #12 is 3/2. That known scalar optimum does not decide feasibility of our
particular full conditional entropy profile or its weighted tradeoffs.

At the hypothetical cyclic 50/33 endpoint, the averaged conditional entropies
given E, multiplied by 33, are:

| Residual tuple | 33 H(tuple | E) / H(S) |
| --- | ---: |
| U,V,T individually | 50 |
| W | 42 |
| UT,VT | 100 |
| UV,UW,VW,TW | 84 |
| Every triple, and UVTW | 117 |
| S | 33 |

Adjoining S leaves an authorized tuple's entropy unchanged and adds 33 to a
private tuple's entropy. Thus this table specifies all 32 conditional entropy
coordinates for the five residual labels U,V,T,W,S.

The exact extraction and access verification are independently implemented in
`research_sprint10/candidates/local_profile.py`; its JSON contains the complete
profile. These are conditional entropy averages, not a realized distribution.

## 2. A saturated conditional Markov relation

Recovery from UT and VT makes S a function of each of these pairs. Consequently

    I(U;V | S,T,E) = I(U;V | T,E) - H(S | T,E).

Here the first term on the right is 1 and the second is 1, so

    I(U;V | S,T,E)=0.

All individual information quantities are nonnegative, so this vanishing
average entails conditional independence on every positive (S,T,E) fiber.
The same profile gives I(U;T|E)=I(V;T|E)=0, and private-pair completion
H(U,V,T,W | S,E,L)=0 for L=UV,UW,VW,TW.

The existing quantitative targets become

    D=I(W;U|V,E)+I(W;V|U,E)=2/33,
    J=I(U;V|E)=16/33,
    r=I(W;UV|E)=9/33.

The classical Capocelli bound stated as Stinson Theorem 6.1 yields
H(UT|E)>=3H(S), and symmetrically H(VT|E)>=3H(S). Each has endpoint slack
1/33. Thus these familiar inequalities nearly saturate but do not contradict
the target. The access-structure identification is prior mathematics, not a
new solution or a priority claim.

## 3. An exact linear obstruction in the smaller profile

This section concerns linear sources only. It is not an unrestricted entropy
inequality and does not strengthen the already proved global linear optimum.
It locates the obstruction that an information-theoretic extension would need
to replace.

For a linear profile, first quotient the ambient source row-space by E, then
write the spaces of the residual labels using the same letters. Scale every
dimension by d=dim(S)/33. The table says

    dim(S)=33d; dim(U)=dim(V)=dim(T)=50d; dim(W)=42d;
    dim(U+V)=dim(U+W)=dim(V+W)=dim(T+W)=84d;
    dim(U+T)=dim(V+T)=100d;
    dim(any triple)=117d.

Each private pair has zero intersection with S, while authorized pairs contain
S. Quotient again by S, denoting images by bars. Then

    dim(barU+barV)=84d,
    dim(barU+barT)=dim(barV+barT)=67d,
    dim(barU+barV+barT)=84d.

In particular C=barU intersection barV has dimension 16d and is contained in
barT: this is the linear form of I(U;V|S,T,E)=0.

Because UV is private, its original space is the graph of a lift f over its
84d-dimensional quotient. W is also private and is the graph of a lift g over
barW. Recovery from UVW implies barW is contained in barU+barV. Furthermore

    dim ker(g-f)=dim(W intersection (U+V))=9d.

Both barW intersection barU and barW intersection barV, each of dimension 8d,
lie in this kernel: privacy of UW and VW forces their lifts to agree there.
Their intersection therefore has dimension at least 7d. Call it K. We have

    K subset barW intersection barU intersection barV subset barT.

Privacy of TW now forces W's lift also to agree with T's lift on K. Thus U's
and T's lifts agree on K. But original U and T are independent, so the lift
difference on barU intersection barT is injective (its kernel is U intersection
T, which is zero). This contradicts dim(K)>=7d>0.

Every step is finite-dimensional linear algebra. In particular, the inclusion
C subset barT uses a deterministic common subspace, an additional property
not implied by arbitrary conditional independence of random variables.

## 4. Why the same proof cannot simply be declared universal

Let T be a uniform bit, and let independent N1,N2 be Bernoulli(1/4), independent
of T. Set U=T xor N1 and V=T xor N2. Then U and V are independent given T.
Their unconditional joint law has masses 5/16 on 00 and 11 and 3/16 on 01 and
10. All four pairs have positive probability, so every deterministic variable
that is a function of both U and V is constant. Nevertheless I(U;V)>0, because
P(U=1,V=1)=5/16 differs from P(U=1)P(V=1)=1/4.

`check_markov_commonpart.py` verifies the conditional independence and these
probabilities with exact fractions. This is a probability control only, not a
secret-sharing scheme. It invalidates the inference that a Markov mediator
automatically supplies a deterministic common part of entropy I(U;V).

A stronger control was subsequently supplied by the root researcher and
independently checked in `sprint10_nonlinear_core_review.md`: an actual finite
three-share perfect scheme realizes ALL 16 endpoint marginal coordinates on
S,U,V,T, including secret entropy 33, each share entropy 50, UV entropy 84, UT
and VT entropy 100, and full entropy 117 bits. Its UV support is connected
despite I(U;V)=16 bits. Thus even the exact numerical S,U,V,T marginal and its
privacy/decoder/Markov properties do not justify extracting a deterministic
16-bit common part. It supplies no W and no cyclic seven-share construction.

Therefore a universal version of the linear argument must derive an additional
functional/common-information property from all the decoding and privacy
requirements, or replace the intersection argument by a closed information
inequality. A conditional equality theorem restricted to finite endpoint
attainment would still not improve the infimum without a robustness argument.

## 5. A finite alphabet-endpoint design target

This paragraph assumes exact attainment of the ALPHABET ratio 50/33 with a
uniform secret, and uses the independently reviewed uniform-support theorem
from piece 6. It makes no assertion about almost-entropic limits.

That theorem gives an integer b>1 with secret alphabet m=b^33, each share
alphabet q=b^50, and uniform maximal-private projections. Fix a positive value
e of E. The authorized-five independence makes U,V,T individually uniform on
their q symbols, and UT and VT full uniform products. The private projection
EUV is uniform, so its conditional UV support is a q by q bipartite graph G
with every vertex of degree d=b^34 and with uniform edge probabilities.

For each secret s and T-value t, the conditional Markov relation makes the
positive (U,V) fiber a complete rectangle A_st times B_st. Recovery of S from
UT, privacy of ST, and the uniform UT product imply |A_st|=q/m=b^17; the
same calculation gives |B_st|=b^17. Every pair (s,t) is positive.

For fixed s, the q rectangles partition the SAME edge set of G: privacy of UV
fixes its law independently of s, and private-pair completion makes T unique
once (s,U,V,e) is given. For fixed t, the m sets A_st partition all q U symbols,
and likewise the sets B_st partition all q V symbols. Each U vertex occurs in
b^17 rectangles for a fixed s, and similarly each V vertex does.

The missing W assignment has a useful exact combinatorial formulation. For
each s, private UV completion defines a color f_s(u,v)=w on every edge of G.
Private UW and VW completion make this a proper edge coloring: an incident
pair of edges at U or at V cannot have the same W color. Private TW completion
requires all d edges inside a T-indexed rectangle to have distinct colors.
Privacy of UW,VW,TW makes the palette at each U,V,T vertex independent of s.
Recovery from UVW requires, for each fixed edge (u,v), that the m colors
f_s(u,v) obtained by varying s be distinct.

For a fixed positive w, let U_w,V_w,T_w be the vertices whose palettes contain
w. Conditional UW,VW,TW are uniform projections on b^84 pairs, so the three
sets have the same cardinality n_(e,w), and

    P(W=w | E=e)=n_(e,w)/b^84.

For every s the w-colored edges form a simultaneous matching covering these
three fixed vertex sets. Moreover sum_w n_(e,w)=b^84. The endpoint's averaged
conditional entropy H(W|E)=42 log(b) is equivalently

    average_e sum_w [n_(e,w)/b^84] log(n_(e,w))=42 log(b).

Individual H(W|E=e) values need not all equal that average; no such additional
uniformity is assumed. These are necessary simultaneous color/rectangle and
entropy requirements, not an existence proof.

Thus any finite alphabet-endpoint realization requires many mutually compatible
biclique partitions of the same regular graph and these W colorings. If G were
a union of complete K_(d,d) components,
its component label would have entropy 16 log(b), exactly I(U;V|E=e). We have
not proved that G has this form; replacing it by this special form would repeat
the invalid deterministic-common-part shortcut. No graph or decoder meeting
all the endpoint requirements is supplied here. These finite counting
conditions alone cannot exclude approaching schemes.

## 6. A precise unproved conditional-information target

Under the perfect four-participant access structure UT,VT,UVW, exact private
completion for UV,UW,VW,TW, independence of UT and VT, and
I(U;V|S,T,E)=0, a useful candidate is

    H(W|E)+H(U|E)+H(V|E)+H(S) <= 2 H(UV|E).             (Q)

No unrestricted proof is given. This is a proposed research target, not an
established inequality. The hypotheses above are substantial and must all be
retained in any test or proof.

Under private completion, r=H(W|E)-H(S) and
D=2H(UV|E)-H(U|E)-H(V|E)-2H(S). Thus (Q) is exactly r<=D.
More generally the universally valid algebraic identity

    r-D = I(U;V|E)-I(U;V|W,E)

shows that it asks for nonpositive triple interaction information among U,V,W.
The forced endpoint violates (Q) by 7/33, while the established F17 comparison
has equality. For equal U,V,T entropies q and secret entropy s, the Markov
relation and completion give p=H(UV|E)=3q-2s, so (Q) becomes H(W|E)<=4q-5s.
The endpoint would require 42/33<=35/33; the F17 construction has 7<=7 when
the secret is measured in its five field coordinates.

As a LINEAR-RANK comparison only, the four-variable Ingleton expression with
groups U,V,W,(S,T), conditional on E, evaluates to

    I(U;V|W,E)+I(U;V|S,T,E)+I(W;ST|E)-I(U;V|E)=1/33

at the endpoint. Even this individual rank inequality does not exclude the
profile. Ingleton is not a universal entropy inequality, so it must not be
used as an unrestricted proof.

A proof of (Q) only under exact finite equality hypotheses would not alone
improve the unrestricted infimum. The useful objective is a version on the
corresponding closed almost-entropic face, or an alphabet-independent robust
inequality with controlled penalties for deviations from those hypotheses.

## 7. Research decision

The five-label conditional profile is a concrete, smaller target for a justified
copy or information-inequality challenge. It retains the numerical relations
that qualitative mixing arguments omitted. Its biclique partitions and W
colorings offer a more structural finite design target if the entropy challenge
does not separate it. Repeating the classical 3/2 bound or treating the Markov
relation as a common subspace cannot resolve it. A useful next result would be
an exact almost-entropic infeasibility certificate, a proven robust obstruction
to the simultaneous partitions/colorings, or an actual distribution realizing
the profile and exposing a nonlinear mechanism. None is established here.
