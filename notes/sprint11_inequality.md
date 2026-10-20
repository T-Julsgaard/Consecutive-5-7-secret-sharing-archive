# Piece 11: the conditional inequality target, method barriers, and a new core

20 October 2026. No universal proof or counterexample to Q is established in
this note. The unrestricted cyclic bounds remain 50/33 and 8/5. All new sources
below realize only the three-share marginal S,U,V,T unless W is explicitly
specified. None is a seven-participant construction.

## 1. Exact hypotheses and algebraic target

The proposed local inequality Q concerns the perfect access structure with
minimal authorized sets UT,VT,UVW; maximal private pairs UV,UW,VW,TW; completion
of the whole source by S together with any maximal private pair; U independent
of T, V independent of T; and I(U;V|S,T)=0. All these exact hypotheses matter.
Conditioning by E in the cyclic problem is suppressed in this section.

Write s=H(S), u=H(U), v=H(V), t=H(T), p=H(UV), w=H(W). Completion and privacy
imply H(full)=p+s and H(UW)=H(VW)=H(TW)=p. Every residual triple determines
the full source. Authorized recovery, independence, and the Markov relation give

    0=I(U;V|S,T)=u+v+t-p-2s,
    p=u+v+t-2s.

The candidate is

    Q: w+u+v+s <= 2p.

Equivalently, Q asks for nonpositive interaction information

    I(U;V)-I(U;V|W) <= 0.

It also has the useful equivalent formulation

    I(T;W) <= 2H(T)-3H(S),

because H(W|T)=p-t=u+v-2s. At the endpoint, the left side is 8/33 and the right
side is 1/33. The established F17 comparison has equality. These equivalences
are exact entropy algebra, not a proof of Q.

## 2. Q does hold for linear sources under these hypotheses

This restricted theorem explains the target but is not an unrestricted result.
Use row spaces for a uniform finite-field source. Let F be the full row space,
and quotient by the secret subspace S, denoting images by bars. Privacy of UV
and of each other private pair gives zero intersection with S, hence each
private pair has dimension p. Completion gives dim(F)=p+s and
F/S=barU+barV; in particular barW is contained in barU+barV.

The original UV space is a graph of a linear lift f over its p-dimensional
quotient, and W is a graph of a lift g over its w-dimensional quotient. Recovery
from UVW gives U+V+W=F, so

    dim ker(g-f)=dim(W intersection (U+V))=w-s.

The subspaces L_U=barW intersection barU and L_V=barW intersection barV have
dimensions w+u-p and w+v-p, respectively. Privacy of UW and VW forces both to
lie in ker(g-f). Their intersection is zero: the conditional Markov relation
puts barU intersection barV inside barT; privacy of UW and TW makes the lifts
of U and T agree on L_U intersection L_V; but U and T are independent, so
their lifts can agree only on zero. Consequently

    (w+u-p)+(w+v-p) <= w-s,

which is Q. The proof uses common linear subspaces. Replacing them by arbitrary
mutual information would be invalid, as piece 10's actual nonlinear marginal
and the stronger example below show.

## 3. Exact local four-variable and specified MEM-family barriers

The older all-four-variable barrier concerned a different 3/2 profile. It did
not automatically establish a barrier for the local five-label 50/33 profile.
The new independent standard-library audit fills this precise scope gap.

`research_sprint11/inequality/check_local_four_group_barrier.py` reads all 32
exact conditional coordinates, checks all 85 elemental Shannon inequalities,
and checks Ingleton for arbitrary overlapping groups A,B,C,D and a common
conditioner Z. Membership in Z removes a label from each group, so each of
five labels has exactly 17 normalized membership possibilities: Z, or one
of the 16 A/B/C/D membership patterns. All 17^5=1,419,857 ordered normalized
choices are covered. Symmetry within A,B and within C,D reduces execution to
385,270 checks. The exact minimum, at integer scale 33, is zero.

This does NOT use Ingleton as a universal entropy inequality. Instead every
grouped/conditioned four-label polymatroid is inside the four-variable Ingleton
cone, which is contained in the closed entropic cone. Therefore every
universally valid homogeneous four-variable entropy inequality already holds
on every such restriction. In particular the conclusions of known conditional
Ingleton inequalities all hold. No direct application of those conclusions can
exclude this profile or prove Q on it.

The primary cone fact is Dougherty--Freiling--Zeger, *Non-Shannon Information
Inequalities in Four Random Variables*, arXiv:1104.3602, Section XI. The method
scope and closure argument were previously audited in
`notes/non_shannon_literature.md`.

The same proof mechanism extends the particular Csirmaz--Csirmaz five-variable
MEM-family barrier to this LOCAL endpoint: every grouped four-label restriction
is in the closed linear cone, so their Lemma 9 supplies the relevant n-copy
property for every n. Hence both proved infinite families survive arbitrary
five-group substitution and conditioning here. This does not cover arbitrary
five-variable inequalities or all copy constructions. Primary reference:
arXiv:2512.23316v2, Lemma 9 and Theorems 11,16; theorem numbering differs in
the published version. The existing note contains the audited closure details.

No almost-entropic realization on all five labels follows from these tests.

## 4. A sufficient-statistic inequality: independent audit of the root proof

For ANY finite joint variables U,V,W,S,T,A, the root researcher proposes

    I(U;V)-I(U;V|W)
      <= H(A)-H(S)+H(S|A,T)+I(S;T,W)
         +I(U;V|A)+H(A|U).                              (R)

The derivation passes independent review:

* Adding A gives I(U;V)<=I(A;V)+I(U;V|A).
* The chain rule gives I(U;V|W)>=I(A;V|W)-H(A|U).
* Their difference is at most I(A;W)+I(U;V|A)+H(A|U), because
  I(A;V)-I(A;V|W)=I(A;W)-I(A;W|V).
* Finally H(S)=H(S|TW)+I(S;TW)
  <=H(A|TW)+H(S|ATW)+I(S;TW)
  <=H(A|W)+H(S|AT)+I(S;TW).

Rearranging the last line bounds I(A;W) as in (R). No secret-sharing premise
is needed for this universal inequality.

Thus an A=f(U) with H(A)=H(S), S recoverable from AT, and U independent of V
given A proves Q whenever S is private to TW. This rigorously controls the
previous piece's particular nonlinear core, including all couplings across
its tensor blocks. It is a sufficient condition, not automatic extraction of A
for an arbitrary secret-sharing scheme. The root checkpoint contains the exact
algebraic certificate and the coupled-W application.

## 5. A different actual core defeats automatic minimum-entropy extraction

The following new core was derived analytically to test that missing extraction
step. Let S,c be independent uniform Z4 values and k,i,j independent uniform
bits. Define

    T=(c,k),
    U=(S-c-i*k mod4,i),
    V=(S-c-(2+j)*k mod4,j).

Write U=(a,i), V=(b,j). UT decodes S=a+c+i*k and VT decodes
S=b+c+(2+j)*k. Replacing c by the uniform a shows that UV has a law independent
of S. Moreover

    a-b=k*(2+j-i) mod4,

and 2+j-i is one of 1,2,3, all nonzero. Thus S,U,V uniquely determine k, then c,
and therefore T and the whole source. Given S,T, U and V use independent i,j.
Each of U,T and V,T is an independent product, because for each fixed T and
the local bit the first share coordinate is a permutation of the uniform S.

This actual distribution has exactly the same sixteen S,U,V,T entropy
coordinates as the previous four-secret block: secret 2 bits, each share 3,
UV entropy 5, UT and VT entropy 6, and full entropy 7. All projection laws are
uniform on powers of two. The UV graph is connected. The separate exhaustive
checker `check_decoder_rich_core.py` verifies all these statements on 128 rows.

However, the minimum deterministic U-statistic sufficient to decode S with T
has entropy 3, not 2. Because U,T have full product support, any A=f(U) permitting
S recovery from AT must distinguish U values with different complete decoder
rows t -> S. For this core every U row is different: k=0 distinguishes a, and
k=1 then distinguishes i. Likewise every V row is different: k=0 distinguishes
b and k=1 distinguishes j. Therefore such A must be injective on U (or V).

Take sixteen independent copies of this four-secret block and one of the
previous binary blocks. All sixteen coordinates of the resulting S,U,V,T
marginal match the endpoint exactly: S has 33 bits, each share 50, UV 84,
UT=VT=100, full 117. The complete decoder-row statistic now has entropy 49
bits from EITHER U or V, because every four-secret block contributes 3 and
the binary block contributes 1. Hence no deterministic statistic from either
single share can satisfy H(A)=H(S)=33 together with S recovery from AT.

The checker verifies the block classes and every tensor marginal coordinate;
tensor additivity and the product of decoder equivalence classes give the
49-bit statement without enumerating 2^117 rows. That generation file constructs
only the three-share marginal. A separate construction in
`research_sprint11/completion/check_W_completion.py` supplies the valid block
completion W=S+(i xor k)+2(j xor k) modulo 4, with two-bit W. Together with the
binary completion, its tensor has W entropy 34 and satisfies ALL the exact
qualitative local Q hypotheses. Thus automatic secret-entropy deterministic
decoder-statistic extraction fails even under those qualitative hypotheses,
not only for an uncompleted marginal. The 42-bit endpoint requirement remains
unmet. This does not refute Q or exclude usefulness of randomized or other
auxiliaries in (R).

## 6. The new core also has a coupled-encoding obstruction

The new three-share core evades the minimum-entropy sufficient-statistic proof,
but it does not supply an endpoint completion. A separate tensor-stable norm
argument proves H(W)<=40t for every t-fold power of the alternative 33-bit
core, allowing arbitrary coupling across all blocks. The endpoint would need
42t; universal Q would give the stronger 35t and remains unproved.

The self-contained derivative, matrix, tensorization and entropy proofs are in
`notes/sprint11_core_hypercontractivity.md`. The exact finite matrix certificate
and indicator controls are in `check_core_hypercontractivity.py/.json`.
The root researcher additionally derived the stronger auxiliary-information
form of the same operator bound:

    I(W;UV)>=(1/2)I(W;U)+(2/3)I(W;V),

for every auxiliary W attached to these fixed UV marginals and all their tensor
powers. This linear inequality has a fixed normalized separation from the
desired endpoint, so its use does not rely solely on finite support counting.
It is not asserted for other distributions sharing only the entropy values.

## 7. Bounded small coset counterexample controls

Uniform left-coset variables of a finite group provide actual finite
distributions. For subgroups K_i, their joint entropy is
log(|G|/|intersection_i K_i|). All privacy, reconstruction, completion and Markov
tests can therefore be performed using only exact integer orders and subset
relations. Q is violated precisely when

    |G|^2 |K_U intersection K_V|^2
       > |K_S| |K_U| |K_V| |K_W|.

`check_small_coset_controls.py` enumerates all subgroups of S3 (6) and S4 (30),
checks subgroup closure independently, and examines all ordered tuples through
the full exact premises. There are 23 and 667 eligible three-share cores,
respectively, but ZERO completed four-share tuples. Thus there is no tested
Q-sign instance in these two groups: the absence of a violating tuple is
vacuous evidence for Q, not a theorem supporting it. This counterexample attempt
stops at these two small groups.

A genuine positive premise control uses one fixed F2^5 source, with bit-form
masks S=[1], U=[3,8], V=[7,16], T=[2,4], W=[13,20]. It satisfies all premises
and has Q ratio 1/2, agreeing with the independently constructed binary local
completion. No subgroup search of that larger group is performed.

## 8. What remains missing

Q is still unproved for arbitrary perfect schemes and for the corresponding
closed almost-entropic face. No actual counterexample is supplied. The new
core shows that the first construction family's compressible decoder was a
substantial special property rather than a consequence of the exact marginal.
Its W compatibility is nevertheless excluded by the different norm argument
above, even after arbitrary coupling across tensor blocks. A new marginal
would have to evade both currently proved mechanisms, or a universal argument
must derive a suitable statistic or operator bound from the cyclic constraints.
A finite conditional theorem alone would still not strengthen the infimum;
a robust inequality or a result on the closed face is required.
