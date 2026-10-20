# Piece 10: independent audit of the conditional local copy relaxation

This note checks the mathematical scope of the root seven-variable copy
challenge. It is not a proof that its endpoint profile is entropic.

## Independently rebuilt exact constraints

The labels in mask order are U,V,T,W,S,U',V'. The new JOINT pair (U',V')
copies (U,V) over (S,T), independently of the old (U,V,W) conditional on
(S,T). This requires all marginal entropy equalities on subsets of the
four labels S,T,U',V', together with

    I(U',V';U,V,W | S,T)=0.

It is essential to copy the pair jointly; independently copying its two
members would impose a stronger condition without justification.

`research_sprint10/controls/check_local_copy.py` imports no root discovery,
LP, or equality-generation implementation. It reads the saved original
profile and candidate only, then constructs all constraints independently.
The updated saved candidate passes exactly:

* 31 nonempty original marginal equalities, scaled by 33;
* 12 new joint copy marginal equalities;
* one joint conditional independence equality;
* 679 elemental Shannon inequalities: seven full conditional entropies
  and 21*32 conditional mutual informations;
* 3,360 conditioned atomic Zhang--Yeung inequalities, independently
  enumerating A<B, ordered distinct C,D, and every conditioning subset Z
  of the three remaining labels.

The last family uses the standard valid inequality

    2 I(A;B|C,Z) + I(A;B|D,Z) + I(C;D|Z) - I(A;B|Z)
      + I(A;C|B,Z) + I(B;C|A,Z) >= 0.

It is conditioned by applying the four-variable inequality to each
conditional law and averaging; continuity extends it to the almost-entropic
cone. Atomic distinct substitutions are the specified scope, not all
grouped-variable substitutions or all non-Shannon information inequalities.

All computations use rational arithmetic. The minimum Shannon and
Zhang--Yeung slacks are both zero, and an altered original coordinate is
rejected. The checker accepts a filename argument and can audit later
candidate replacements. It does not claim to check any additional cuts
beyond these specifically enumerated families.

## Why conditional-on-E profiles admit this necessary extension

For any finite law (E,U,V,T,W,S), and each positive E=e, construct the
copied pair with conditional law

    P(U',V' | S,T,E=e)=P(U,V | S,T,E=e),

independently of old U,V,W given S,T,E=e. Every original marginal is
preserved, the full conditional joint copy marginal matches, and the
displayed conditional mutual information is zero, also after averaging
over E.

The entropy vector averaged over E is a convex combination of entropy
vectors of the laws conditional on E=e. It therefore lies in the closed
almost-entropic cone: rational weights are realized, up to a common scale,
by independent concatenation, and arbitrary weights follow by limits.
This applies both to the original conditional vector and to its constructed
seven-variable conditional extension. The conditional entropy vector need
not itself be the entropy vector of a single finite law.

If a sequence of normalized conditional vectors approaches the forced
endpoint, perform this copy construction at every stage. The normalized
entropy of the full extended tuple is at most twice the original full
conditional entropy, by subadditivity and equality of the copied pair's
marginal. Hence all extended coordinates remain bounded. A convergent
subsequence exists in finite dimension; its limit is almost entropic and
obeys the original limit coordinates, all copy equalities, and all Shannon
inequalities exactly. No unjustified assumption that an arbitrary
projection of a closed cone is closed is required: bounded extensions
provide the subsequence directly.

Thus a rigorous infeasibility certificate for this necessary extension
would be relevant to the endpoint's almost-entropic feasibility, including
approaching schemes. The current feasible Shannon-plus-Zhang--Yeung vector gives the
opposite sort of information: these particular necessary constraints do
not suffice to refute the profile. Its existence does not produce an
almost-entropic extension, a finite probability law, or any actual scheme.

Any later information inequality must be valid on the closed almost-entropic
domain used here. Exact finite-law conditional statements with unstable
zero hypotheses cannot be inserted merely because their antecedent
coordinates vanish in the limiting profile.

## Reproduction

    python research_sprint10/controls/check_local_copy.py

The check is independent AI-assisted exact verification, not human peer
review. It establishes neither historical priority nor a new universal
secret-sharing lower bound.
