# Sprint 3: independent audit of the coupled endpoint conditions

This audit does not run an optimizer. It determines exactly which proved
endpoint consequences can be exported and checks them against the saved
Sprint 2 candidate. No manuscript theorem or main bound changes here.

## A concrete check: the old candidate already satisfies the endpoint rows

`research_sprint3/theory/endpoint_rows.py` independently translates the
saved positive certificate terms into full counted-source entropy rows.
It imports neither a source-model generator nor an LP solver. For two
families at rotations 0 and 3 with three sources each, it exports 248
necessary endpoint equations:

* the 23 positive Shannon summands at each stage 0,1,2,3 of each family;
* the two directional target/source conditional independences at those
  stages;
* both directional leakage values, the cumulative-source entropy, and
  the residual mutual information at each stage;
* all 16 cross-family conditional independences from orientation 3 to
  orientation 0, including the deterministic stage-zero cases.

**Every one of the 248 equations holds exactly** at the reconstructed
Sprint 2 point `coupled_0_3_m3_face_simple_highs-ipm.json`. Therefore its
failed exact verification cannot be explained by violation of these
particular endpoint equations. Its known negative elementary Shannon
slack remains a separate obstruction. Exact satisfaction of these
equations does not repair that obstruction.

The generated equations and audit counts are preserved in
`research_sprint3/theory/endpoint_rows.json`. This check neither proves
that the equations are implied by every three-copy Shannon model with
the fixed original profile, nor proves that a valid joint profile exists.

## What stage 4 contributes, and what it does not

For each orientation let U_i=(E,V_1,...,V_i). The nonnegative identity (F)
uses four stages and gives, at the endpoint,

    G_i=0, D_i=D, e_i=iD  (0<=i<=3), and J_4=0.

The original endpoint profile then fixes

    H(U_i) = [150+i(10-i)]/33,
    J_i = (4-i)^2/33,
    H(U_i|B)=H(U_i|C)=i/33     (0<=i<=4).

Only the final line at i=4 and J_4 require fourth-source coordinates in
the tested marginal. Their consequences at i<=3 may be imposed as valid
necessary equations even in a three-source model: the source theorem
supplies a fourth source before marginalizing it away. This does not
show that every feasible three-source relaxation point extends to four
sources. A four-source coupled model tests additional joint coordinates,
Shannon inequalities, and applicable information inequalities.

No result establishes D_4=D. It must not be added as an endpoint premise.
Nor may one condition an own-family copy recurrence on an arbitrary
other-family tuple; the Sprint 2 exact counterexamples still apply.

The first four reduced copies are conditionally independent given B and
given C. The three-copy projection retains only the corresponding
three-copy statement. Neither assertion permits an unrestricted inference
to all copy orders.

## The displayed cross-family CI is redundant after the own-family CI

The arithmetic base identity is M_(s+4)=C_s union {a_s}. If

    I(U_s,k;a_s|C_s)=0, k<=3,

and Q is any tuple determined by M_(s+4), the chain rule gives

    I(U;a|C)-I(U;Q|C)
      = I(U;a|C,Q)-I(U;Q|C,a).

The final term is zero by functionality. Nonnegativity makes
I(U;Q|C)=0. Hence exporting the cross-family CI is useful for transparent
elimination, but it adds no information-theoretic strength once the
own-family CI and full Shannon/functionality system are present. This
does not rule out a stronger joint consequence involving more variables.

## Exact endpoint infeasibility can exclude approaching schemes

There are three logically distinct statements:

1. A rational point satisfies a finite Shannon/copy/information system.
   This is feasibility of that relaxation, not existence of an almost
   entropic extension or a perfect scheme.
2. No finite entropic scheme attains the endpoint. This alone permits
   a sequence of schemes with ratios tending to the endpoint.
3. A necessary **closed finite extension system** has no endpoint point.
   If all schemes sufficiently near the endpoint have such extensions
   with uniformly bounded coordinates, this excludes approaching schemes
   as well.

For the third statement the required compactness is available here.
Normalize H(S)=1 and dihedrally symmetrize each scheme. If h_n tends to
50/33, fix any finite number of simultaneously tightened families and
sources. Every reduced source is a function of original shares. Therefore
every entropy coordinate of the whole extension lies between 0 and

    H(all original shares) <= 7 h_n.

A bounded subsequence converges in this finite coordinate space. All
linear source equations, Shannon inequalities, and fixed unconditional
information inequalities survive the limit. Identity (F), or its
quantitative loss bounds, forces the endpoint zero equations in that
limit. Thus exact infeasibility of such a necessary closed system would
contradict every approaching sequence and establish a strict infimum gap,
even before extracting an explicit rational numerical improvement.

This argument requires a genuine infeasibility proof for the complete
necessary system; numerical failure or actual-distribution-only
nonattainment is insufficient. An explicit improvement would preferably
use a rational separating certificate and the quantitative versions of
the endpoint equalities. Conversely, exact feasibility of any selected
finite horizon leaves larger horizons, other orientations, additional
information inequalities, and almost-entropic realizability unresolved.

## Recommendation within the bounded piece

First repair or rigorously refute the exact rational feasibility of the
existing two-family, three-copy system. The saved point already meets the
proved endpoint equalities, so adding those rows alone is unlikely to
explain its exact failure; they remain valuable elimination equations.
If an exact feasible point is verified, report a limitation of that
specified finite relaxation, not of all coupled entropy arguments.
One fourth-stage or additional-orientation test would have a clearly
identified mathematical increment. Continued numerical tuning without an
exact certificate would not settle the endpoint question. A pivot to
the affine-support target should be justified as a change of research
direction, not as a conclusion that nonlinear constructions exist.
