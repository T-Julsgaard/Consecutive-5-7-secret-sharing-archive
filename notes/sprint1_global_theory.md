# First focused sprint: universal equality face and nested source audit

Date: 19 October 2026. This note concerns arbitrary perfect schemes and
almost-entropic extensions. It supplies no improved bound by itself.

## A universal quantitative face identity

Use the notation of `universal_gap.md`: E22, B23, C54, A86 and M55.
Normalize H(secret)=1 and dihedrally average the original share profile.
Let W0=E, and let W1,...,W4 be a valid simultaneous reduced source chain.
Define

    D = I(A;B|C)+I(A;C|B),
    D_i = I(A;B|C,W_i)+I(A;C|B,W_i),
    J_i = I(B;C|W_i),
    r_i = I(A;M|W_i),
    e_i = H(W_i|B)+H(W_i|C).

For every i, W_i is determined by M and contains E. The source chain
obeys e_i<=iD and J_(i+1)=I(B;C|A,W_i). Let G_i denote the sum of
the 23 nonnegative Shannon terms in the saved exact certificate
`robust_round4/entropy/sharpened_k_4.json`, evaluated at W_i in place
of its selected auxiliary W. The extension row is excluded from G_i.
The certificate is the exact identity

    h1-50/33 = G_i + (4/33)[(5/2)D+J_0/4-r_i-e_i].

Although the bracket need not be nonnegative at an individual W_i,
averaging the four identities gives the following exact identity:

    33(h1-50/33)
      = (33/4) sum_(i=0)^3 G_i
        + J_4
        + sum_(i=0)^3 (D-D_i)
        + sum_(i=0)^3 (iD-e_i).                    (F)

Every term on the right is nonnegative. Indeed,

    D-D_i = I(A;W_i|B)+I(A;W_i|C),
    r_i = D_i+J_i-J_(i+1),

by chain rules and the source recurrence. Summing these identities yields
(F). No observed zero in a particular saved primal is used as a premise.

Consequently a hypothetical normalized almost-entropic scheme at exactly
50/33 forces ALL of the following, simultaneously:

* J4=0;
* D_i=D and e_i=iD for i=0,1,2,3;
* every positive Shannon term in the saved certificate vanishes at each
  of W0,W1,W2,W3.

More generally, if h1=50/33+epsilon, every displayed nonnegative loss is
at most 33epsilon, G_i<=4epsilon, and an individual Shannon summand with
certificate weight alpha is at most 4epsilon/alpha. These are uniform
stability bounds in entropy units; no alphabet-size bound is assumed.

The separate standard-library symbolic checker
`research_sprint1/theory/check_face_identity.py` independently reconstructs
the access rule and symmetry substitutions, verifies the certificate at
all four auxiliaries, verifies both chain-rule identities, and verifies
(F) modulo the exact CMI recurrences using rational coefficient maps.
Its generated JSON records a PASS. This is an arithmetic verification of
the identity, not an independent proof of the cited source extension.

The old optimized joint-ZY witness is consistent with this face:
D=2/33, J0=16/33 and (J1,J2,J3,J4)=(9,4,1,0)/33.
Thus deriving the identity does not itself contradict the known endpoint
relaxation. A further valid entropy consequence must separate the entire
face, rather than one arbitrary point of it.

## Independent audit of the proposed nested-chain improvement

The chain-audit agent proposed retaining the individual conditional copies
and applying coordinate reductions before grouping them. I checked the
primary statement in Csirmaz, *Revisiting the Stability of the Ingleton
Inequality*, arXiv:2607.16773v1, Lemma5:
<https://arxiv.org/html/2607.16773v1>. Its coordinate map preserves the
almost-entropic cone and subtracts the full conditional entropy from every
set containing the reduced coordinate.

Let N be the entire original tuple, with A and M among its aggregate
labels. Add R1,...,Rk conditionally independently with the conditional law
of A given M. Put c=H(A|M). For every j,

    H(R_j | N, R_(not j)) = c.

Applying the cited coordinate map successively therefore gives

    g(Q) = f(Q)-c |Q intersect {R1,...,Rk}|.

The full original profile is unchanged. At a later reduction, all earlier
subtractions cancel between full and full-minus-R_j, so the next reduction
constant is still c. The resulting joint profile is almost entropic and
symmetric under permutations of the reduced coordinates V1,...,Vk.
Every Vj is determined by M. Set U_i=(E,V1,...,Vi). Then U_i is truly
nested: H(U_i|U_(i+1))=0. Conditional-copy symmetry gives, for every T
contained in M,

    H_g(T,U_i)=H_g(T,A,U_(i-1))-c.

This construction avoids assuming that independent applications of the
generic reduction lemma preserve relations between their outputs.
It supports adding nestedness to the source model. For an arbitrary
almost-entropic original profile, construct copies on finite entropic
approximants and take a bounded subsequence; all copied-coordinate
entropies are bounded by their original single-coordinate counterparts.
The finite number of coordinate reductions then preserves the limit.

An additional necessary consequence of permutation symmetry is discrete
concavity for every original spectator tuple T, not just T contained in M:

    2H(T,U_i) >= H(T,U_(i-1))+H(T,U_(i+1)).

Apply submodularity to the two i-element copy subsets with i-1 common
coordinates; exchangeability identifies their equal entropies. Some of
these inequalities may already follow from nestedness and the recorded
recurrences, but those on arbitrary original spectators need not be
explicit in a cumulative-label relaxation.

This is a new model premise with a primary-source proof audit, not a
claim that the numerical main bound has improved. A new certificate and
independent verification remain necessary after reoptimization.

Combining permutation symmetry with the equality face yields another
useful premise. At h1=50/33, e_i=iD for i<=3 saturates BOTH directional
leakage bounds. Therefore, conditional on B, the first two and first three
reduced copies have additive entropy; the same holds conditional on C.
For example,

    I(V1;V2|B)=I(V1;V2|C)=0.

The first three are mutually conditionally independent given B and also
given C. This follows because the entropy of their tuple equals the sum
of their conditional singleton entropies. These statements coexist with
I(B;C|U4)=0. Whether this larger conditional-independence pattern forces
a contradiction on the whole equality face remains unresolved here.

## Deferred five-variable family screen

Kaced--Romashchenko, arXiv:1207.5742, Theorem2(i)--(iii), supplies three
unconditional five-variable Matus families with an independent fifth
group and all integer parameters. The previous four-group screen does
not automatically cover that fifth-group optimization.
<https://arxiv.org/html/1207.5742>

`research_sprint1/theory/five_variable_matus.py` is a discovery script
prepared to test those families on the old joint-ZY witness. It has not
been run or independently checked. Work was redirected to the more
decisive nested-source premise above. No results from this deferred
script should be cited as evidence.

## A useful exact cut on the replacement copy profile

After the parent optimized the exchangeable-copy model and added its first
27 Zhang--Yeung cuts, I applied the three five-variable families directly
to individual copy coordinates. `copy_five_matus.py` stops at the first
violated row; it does not claim completion of the catalogue.

At `research_sprint1/exchangeable_8_zy1.json`, use

    A=X1, B=X0, C=X6, D=V1, E=V2, Z=(X2,X4).

Condition every information term below on Z. Theorem2(i) at k=2 gives
the universally valid row, multiplied by two,

    2 Ing(C,D;A,B)
      + 2I(A;C|E)+2I(A;E|C)+I(C;E|A)
      + I(A;D|C)+I(A;C|D) >= 0.

Its exact value is -2/99 at that saved relaxation witness. A separately
implemented standard-library checker reconstructs the profile and expands
the formula into 15 entropy coordinates:
`research_sprint1/theory/check_copy_matus_cut.py`, with matching JSON.
The cited primary source establishes validity; conditional application
follows by averaging over each Z distribution and continuity to the AE
closure.

The substitution initially uses five distinct labels, but every entropy
in the expanded row contains at most one of V1,V2. Exchangeability therefore
allows identifying E with D without changing its value. This particular
cut is consequently an effective four-variable k=2 Matus inequality, not
a demonstrated intrinsic five-variable advantage. It is stronger than the
atomic k=1 Zhang--Yeung rows used in the preceding parent optimization.
Reoptimization is still required before inferring any change in the main
lower bound. No such improved theorem is claimed in this note.

## Final bounded test: a genuinely joint-copy obstruction

For the next replacement, `research_sprint1/exchangeable_8_matus5.json`,
the parent requested one restricted test, then a checkpoint. I fixed
D=V1,E=V2, allowed distinct original atomic A,B,C, all common literal
original conditioners, and every permitted count of other copies in the
conditioner. Theorem2(iii) at all positive integer parameters was tested
by exact quadratic minimization. The search stopped at its first cut;
the catalogue was not completed.

Choose A=X1, B=X3, C=X4, D=V1, E=V2, with common conditioner
Z=(X0,X2,X6,V3), original mask69 and one additional copy. At k=1,

    Ing(C,D;A,B) + I(C;D|E) + I(C;E|D) + I(D;E|C) >= 0,

where every term is also conditioned on Z. Its exact slack is -1/44.
All six positive CMI terms in this formula are zero at the saved profile,
whereas I(C;D|Z)=1/44. Unlike the preceding family(i) cut, this expansion
contains entropies jointly involving V1 and V2; mere exchangeability does
not identify them away.

The independent standard-library checker
`research_sprint1/theory/check_distinct_copy_cut.py` separately transcribes
the cited inequality and produces its 14 entropy coefficients, exact
coordinate values, and PASS JSON. The discovery record is
`research_sprint1/theory/copy_five_matus_distinct.json`.

This establishes that this newly optimized Shannon/non-Shannon relaxation
witness is not almost entropic. It does not exclude the entire 50/33 face
and does not improve the main lower bound without another optimization.
The parent subsequently chose to run one final reoptimization with this
row before the first-piece checkpoint. Its result belongs in the parent
checkpoint; this discovery audit does not anticipate that result.

An exact comparison with earlier same-bound profiles prevents confusing
the observed zero premises with universal face constraints. At
`exchangeable_8.json`, I(C;D|A,Z)=1/132. At
`exchangeable_8_zy1.json`, this CMI and both I(C;D|E,Z), I(C;E|D,Z)
are positive, each 2/18117. Those are exact counterexamples to deriving
these three zero conditions from the Shannon/copy equality face alone.
The other three positive CMIs are zero in the inspected profiles, but
their universal vanishing has not been derived. Therefore all six must
remain observations unless a separate entailment argument is supplied.
The unconditional inequality itself requires none of these zero premises.
The independent checker JSON records this comparison and the compressed
12-term orbit coefficient map as well as the 14 labelled-entropy terms.
# Final parent reoptimization checkpoint

After the recorded fixed-witness cuts, the parent reoptimized the full
eight-copy model with all 27 ZY rows and both Matús substitutions. The final
`research_sprint1/exchangeable_8_joint_matus5.json` is still exactly feasible
at 50/33. The separate checker verifies all 26,661 labelled orbit rows and
its exact primal/dual. Thus the violations above separate intermediate
witnesses, not the entire endpoint face. The complete first-piece outcome
is in `notes/unrestricted_sprint_piece1.md`.

