# Sprint 3: independent exact endpoint verification

The standard-library checker `research_sprint3/audit/audit_endpoint.py` imports
neither an LP solver nor the source-model generator. It reconstructs all
labelled Shannon inequalities in the exchangeable count quotient, original
perfectness and dihedral symmetry, functional support equations in every
cross-family context, and own-base copy recurrences only when every other
family has zero count. It reconstructs all recorded conditioned information
cuts from distinct literal variable labels.

At the endpoint it additionally checks the entire forced original profile,
the entropy, leakage and J-coordinate formulas at every represented layer
through four, all 23 positive dual Shannon summands individually at layers
zero through three, the two target leakage equalities, and every represented
cross-orientation conditional independence of the form established in
Sprint 2. It does not impose the disproved cross-context copy recurrence.

## Why the Sprint 2 candidate failed

The saved file `research_sprint2/coupled_0_3_m3_face_simple_highs-ipm.json`
contains 4,096 full-profile coordinates. The exact residual report is
`research_sprint3/audit/sprint2_candidate_residuals.json`.

Every explicit endpoint equation passes exactly, including all 184 positive
dual summands, 16 cross-family conditional independences, and all scalar
layer formulas. The failures occur elsewhere:

| Constraint class | Failed labelled rows | Largest violation, approximately |
|---|---:|---:|
| Original/original elemental CMI | 1,106 | 1.76e-12 |
| Original/source elemental CMI | 1,348 | 1.85e-12 |
| Same-family source/source elemental CMI | 181 | 9.33e-13 |
| Cross-family source/source elemental CMI | 70 | 2.59e-13 |
| Own-base source recurrence | 5 | 3.99e-14 |
| Recorded conditioned information cut | 1 | 1.47e-15 |

There are 2,711 failed labelled rows in total; some are equivalent under
symmetry or closure, so this is not a count of distinct geometric facets.
The report gives exact fractions and a witnessing label for each maximum.

For example, the largest original/source CMI violation is exactly

    -1929270409225 / 1041694447499553070122192.

The independent rationalization of floating coordinates did not preserve
all zero slack equations. The absence of a coherent exact reconstruction
explains why the file is not a feasibility certificate. The tiny residuals
are compatible with numerical reconstruction error; they do not prove
that an exact feasible vector exists, and do not prove infeasibility.

A denominator-33 grid is not suggested by these data: 2,880 of 4,096
coordinates lie off it, and nearest-grid rounding changes some entropies
by about 0.01514. A few coordinates are exact quarters of units of 1/33
(for example one two-copy entropy is 3/4), but many others are arbitrary
interior values with large rationalization denominators. A rational
reconstruction should preserve the active affine equations jointly,
rather than rounding each entropy independently or assuming that the
denominator of the original profile determines all auxiliary coordinates.

## Exact coherent reconstruction succeeds at three layers

The independently checked file `research_sprint3/reconstructed_m3.json`
contains a coherent rational profile for both orientations 0 and 3, with
three source copies in each family. Running

    python research_sprint3/audit/audit_endpoint.py research_sprint3/reconstructed_m3.json --require-feasible --output research_sprint3/audit/check_reconstructed_m3.json

passes every one of 66,475 labelled checks, including 59,656 elemental
Shannon rows, all 72 recorded conditioned information cuts, 192 copy
recurrences, all 184 individual positive dual summands required to vanish,
and all 16 represented cross-orientation conditional independences. The
checker directly evaluates the full entropy profile with exact fractions;
it does not need to trust the reconstruction's active-set choice or rank
calculation.

The largest numerator has 35 decimal digits and the largest denominator
has 34. All 4,096 coordinate denominators divide

    15411619256414832824333735109574008.

Thus the previous candidate failures were repaired without dropping any
represented inequality or face equation. This proves consistency of this
particular finite relaxation.

## Four layers also pass independently

The larger file `research_sprint3/reconstructed_m4.json` has 6,400 entropy
coordinates and passes every one of 106,989 labelled checks, including
97,544 elemental Shannon inequalities, 170 recorded information cuts,
256 source recurrences, 184 positive dual summands, 20 represented
cross-orientation conditional independences, and 20 explicit conditional
additivity equations given B or C. In particular both orientations satisfy
J4=0, fourth-layer entropy and leakage equalities, and conditional
independence of their first four reduced copies given B and given C.
There is no assertion that D4=D.

The report `research_sprint3/audit/check_reconstructed_m4.json` stores all
counts and zero violation summaries. Its largest numerator has 64 digits,
the largest denominator has 63 digits, and all denominators divide

    673031038815028543323606415690697785701820353088762777231512192.

The manifest checker independently regenerates all applicable cuts from
the archived 29-cut catalog, for each orientation and every possible count
of copies in the other family. It obtains exactly 72 rows for three
layers and 170 for four, identical to the complete recorded manifests.
It also checks that support masks, target masks, rotations, family sizes,
and full coordinate coverage agree.

An additional independent screen applies Zhang--Yeung to two distinct
original atoms and one distinct reduced copy from each family, with every
assignment of the four variables and with original conditioners from
{0,22,51,54}. After removal of overlaps and duplicate linear forms this
gives 600 inequalities for each exact witness. All pass. The screen and
reports are `research_sprint3/audit/cross_family_zy.py` and the associated
`cross_family_zy_m3.json` / `cross_family_zy_m4.json`. This is a bounded
screen of these witnesses, not an exhaustive test of all grouped-variable
information inequalities.

The demonstrated limitation is now exact for these finite two-orientation
models, including the critical fourth layer. It does not cover all seven
orientations, arbitrary horizons, all information inequalities, or
entropic realizability. Those are separate questions.

## Scope of a passing check

A passing file is an exact rational witness for the *specified finite
entropy relaxation*, with the recorded information cuts and necessary
face equalities. It does not establish that the entropy vector is almost
entropic, that any finite alphabet realizes it, or that a perfect scheme
exists at the endpoint. Conversely, an exact contradiction of the closed,
universally necessary endpoint extension constraints can exclude limiting
sequences only after the extension coordinates are shown uniformly
bounded and the limiting construction is justified. Finite-scheme
nonattainment by itself leaves the infimum unchanged.
