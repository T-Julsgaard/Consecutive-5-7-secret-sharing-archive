# Second piece: whole-face and cross-orientation entropy relations

Date: 19 October 2026. These are necessary conditions on the entire
hypothetical almost-entropic endpoint face at `h1=50/33`. They do not
exclude that face or improve the unrestricted bound. The construction
premises and the universal identity (F) are those independently audited in
`notes/sprint1_global_theory.md`.

## Original profile is forced, not a selected solver point

There are 17 nonempty dihedral share-set orbits. Substitute W0=E22 into
all 23 positive Shannon summands of the exact 50/33 certificate. Identity
(F) forces every summand to vanish at equality. These linear equations,
together with h1=50/33, have exact rational rank 17. Consequently the
original profile on the entire equality face is unique:

| Orbit representative | Entropy |
|---|---|
| 1 | 50/33 |
| 3,5,9 | 100/33 |
| 7,11,19,21 | 150/33 |
| 15,23,27 | 200/33 |
| 31 | 250/33 |
| 43 | 192/33 |
| 47,55 | 234/33 |
| 63,127 | 267/33 |

`research_sprint2/theory/original_face.py` reconstructs the access rule,
dihedral maps, and certificate equations independently of the LP builder,
then performs exact Fraction Gaussian elimination. Its JSON includes every
input row, its label, the full reduced basis, and the resulting profile.
Matching a stored witness is only a consistency check; full rank is the
argument for uniqueness.

In particular, let M_s be the rotation by s of M55. Then

    I(M0;M_s | M0 intersect M_s)
       = 1/33 for s=3,4;
       = 17/11 for s=1,2,5,6.

Offsets 3 and 4 therefore have much smaller conditional information
capacity than adjacent orientations. This is a face property and can
legitimately guide coupled-model selection.

## All four initial copy layers have fixed scalar coordinates

Write U_i=(E,V1,...,Vi) for the individually tightened source, and use
B23, C54, A86, M55. Original-face uniqueness gives

    D=2/33, J0=16/33, H(E)=150/33,
    H(M)=234/33, H(B)=H(C)=200/33,
    H(A|M)=1.

Each positive dual Shannon sum G_i vanishes for i=0,...,3. The individual
dual identity then gives r_i+e_i=9/33. Combining this with the already
proved equality-face conclusions yields

    e_i=2i/33,             r_i=(9-2i)/33       (i=0,...,3),
    J_i=(4-i)^2/33,        H(U_i)=[150+i(10-i)]/33 (i=0,...,4).

For the entropy formula, note that the source recurrence gives
H(U_(i+1))=H(A,U_i)-1, while U_i is a function of M. Thus
r_i=I(A;M|U_i)=H(U_(i+1))-H(U_i).

There is a useful extra endpoint equality at stage 4. Since J4=0,

    e4=H(U4)+H(M)-H(B)-H(C)+J4=8/33.

The two directional leakage bounds are each <=i/33. Their sums are now
known to attain 2i/33 for every i<=4, so

    H(U_i|B)=H(U_i|C)=i/33,  i=0,...,4.

The first FOUR individual reduced copies, rather than merely the first
three, are therefore mutually conditionally independent given B and also
given C. This does not prove D4=D; that condition remains established only
through stage 3. Fourth-order source/target dependence can still exist.

## A cross-orientation conditional independence on the whole face

Let U_(s,k) be the k-copy cumulative source for orientation s, and let
C_s and a_s be the rotations of C54 and the single target share X6.
All families can be constructed simultaneously before tightening; only
within-family source-copy entropy permutations are used. The arithmetic
identity

    M_(s+4) = C_s union {a_s}

holds for all seven orientations. Each U_(s+4,ell) is a function of this
base. The equality D_k=D at k<=3 forces

    I(a_s; U_(s,k) | C_s)=0.

Conditional data processing therefore proves the genuinely coupled relation

    I(U_(s,k); U_(s+4,ell) | C_s)=0,
           0<=k<=3, every finite ell, every s in Z7.       (C)

A direct entropy-chain derivation is

    I(U;a|C)-I(U;Q|C)
       = I(U;a|C,Q)-I(U;Q|C,a) >= 0,

where Q is a function of (C,a), making the last term zero. No extra
independence of separately reduced families is assumed. Relation (C) is
also valid with any tuple of variables determined by M_(s+4) replacing Q.
In particular, the conditional joint profile of the first three copies
given C_s is unchanged by additionally conditioning on the entire finite
opposite family. Their conditional mutual independence survives that
conditioning.

The result has a quantitative version. For h1=50/33+epsilon, identity (F)
gives I(a_s;U_(s,k)|C_s)<=33epsilon, hence the left side of (C) is at most
33epsilon. The conditional total correlation of the first three copies,
given C_s and the opposite family, is at most 66epsilon: its old total
correlation is <=33epsilon, and conditioning adds at most the tuple/family
mutual information. These are valid stability constraints; no uniform
alphabet bound or unproved continuity of a finite common part is used.

`research_sprint2/theory/check_cross_face.py` independently checks the
conditional chain identity, all seven arithmetic base identities, and
all scalar rational deductions. It is not an independent proof of the
source extension theorem and does not certify infeasibility of (C).

## A limit on one possible next inference

Infinite exchangeability of an entropy profile is weaker than
exchangeability of one fixed-alphabet joint distribution. One must not
apply de Finetti to the tightened entropy coordinates. For example,
normalized uniform-matroid profiles H(V_J)=min(|J|,r) are almost entropic
at every finite horizon, have bounded total entropy and pairwise independent
coordinates when r>=2, and extend to arbitrary horizons over growing
finite fields. Thus pairwise conditional independence and infinitely many
entropy-exchangeable copies alone do not imply independence at every
order. A decisive argument needs the original spectators or additional
almost-entropic restrictions, not that invalid step.

## Outcome

The coupled relations and stage-4 leakage equality are rigorously derived
whole-face consequences. They expose a seven-cycle of cross-family Markov
constraints and identify the low-capacity base overlaps to test. They do
not contradict a polymatroid extension or supply a stronger lower bound by
themselves. A coupled Shannon model can already imply these relations;
adding them there is a transparent face reduction, not a new information
inequality. Non-Shannon/robust consequences of the combined pattern remain
an open, genuinely cross-orientation direction.
