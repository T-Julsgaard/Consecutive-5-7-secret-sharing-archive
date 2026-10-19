# Exact feasibility of the two-base shared-secret relaxation

Date: 20 October 2026. This is one part of focused research piece 8.

## Result and scope

The previously unresolved two-base, shared-fresh-secret **finite Shannon
relaxation is feasible at 50/33**. A rational point is saved in
`research_sprint8/exact/two_bases_exact.json`. The old numerical candidate's
failure under independent coordinate rounding did not signal a contradiction
in the model. Its coupled active equalities simply were not preserved.

The point is provably not almost entropic: a subsequent exact Zhang--Yeung
challenge, independently checked below, rejects this particular certificate.
It is not a distribution or a perfect secret-sharing scheme. It does not
settle endpoint attainment or permit a
construction at 50/33. It proves that the specified finite Shannon model and
the bridge inequalities tested below cannot exclude that endpoint.

## Model and reconstruction

The model is exactly the Sprint 7 one, without adding variables or weakening
constraints. It uses the original seven shares and secret, one independent
fresh secret T, and two pairs of new shares. The missing participant pairs
are {0,2} and {0,3}. Both refreshed schemes use the same T and retain their
respective original private five-share tuple. There are 13 atomic variables.

The builder's exact functional closure leaves 5,178 free entropy coordinates
and 112,592 distinct compressed Shannon rows. We used the saved IPM point
only to select equations with numerical slack at most 10^-8 in absolute
value. Integer Gaussian elimination then treated those equations exactly:

- 18,743 selected equations were mutually consistent;
- their exact rank was 5,178, leaving no free parameters;
- the widest stored pivot row had 276 entries;
- elimination took about 5.5 seconds on the recorded run;
- the resulting rational point satisfied every compressed inequality and
  every nonnegativity bound exactly;
- maximum coordinate displacement from the floating point candidate was
  approximately 5.88 x 10^-11.

Thus correctness does not depend on the numerical tolerance, optimizer's
status, or closeness estimate. The rational point itself is the certificate.
The tolerance selected a successful reconstruction basis, and the subsequent
verification checks all required rows independently.

The full scaled profile's common denominator is

    9006169418590066828061708.

This is large but all validation uses integer or rational arithmetic, with no
floating point acceptance threshold. The rational profile has 2,859 distinct
free-coordinate values. Its complexity is an algebraic property of this
particular vertex; it is not an assertion about actual scheme alphabets.

The first development run exposed an inadvertent Python integer division in
back substitution that produced floats; its rejected output was not accepted
as evidence. Back substitution now begins with Fraction(b), and an explicit
type assertion verifies every coordinate remains rational. The corrected
bounded run produced the certificate described here. No new LP was run.

## Independent full-profile verification

The pre-existing checker `research_sprint7/refresh/check_refresh_profile.py`
imports neither the builder, its Horn closure routine, nor an optimizer. It
accepted the new point and checked:

- all 159,744 elemental conditional mutual information inequalities;
- all 13 terminal conditional entropy inequalities;
- 256 original marginal equalities;
- 256 fresh-secret independence equalities;
- 512 refreshed marginal equalities;
- 256 all-context functional completion equalities;
- conditional independence of the two completed blocks given T and the
  original tuple;
- full scaled entropy 300;
- rejection of a deliberately corrupted secret marginal.

The report is `research_sprint8/exact/two_bases_exact_independent_check.json`.
The actual unscaled entropy is obtained by dividing the saved values by 33.

## Why coordinate-wise rounding failed

The old saved reconstruction violated 4,301 compressed rows. Its worst
negative slack was exactly

    -1514317323875263 / 60000324313264008793490952.

One such row has coefficients +1,-1,-1,+1 on coordinates
2512,2523,2693,2705 and right hand side zero. The coherent rational point makes
its slack exactly zero. Independent rounding had changed four tightly coupled
coordinates independently and broken that cancellation.

The old reconstruction limited individual coordinate denominators to 10^9.
The corrected vertex has a coordinate with denominator
9006169418590066828061708. Rounding each entry separately therefore was not
recovering the vertex's exact rational structure. This diagnoses that saved
candidate; it is not a general theorem that a denominator cap precludes all
feasible points of this model. A different feasible point could conceivably
have simpler coordinates.

`diagnose_rounding.py` reproduces the failure count and the corrected example
using exact arithmetic.

## Closed stability-inequality screen

We applied all three Sprint 7 bridge tests to every one of the 8,192 literal
aggregate choices Z in this full profile:

1. the conditioned source budget;
2. the conditioned full-entropy lower bound;
3. the approximate-common-information inequality.

All passed exactly; each family has minimum slack zero, attained for the empty
aggregate. The normalized profile's common denominator in that test is
297203590813472205326036364. The screen took about 1.4 seconds and is saved in
`research_sprint8/exact/two_bases_bridge_screen.json`.

Literal aggregates do not exhaust arbitrary auxiliary random variables or
nonlinear functions. This test establishes no such universal coverage.

## Independent non-Shannon rejection of this particular point

After reconstruction, the root agent challenged this new profile with the
valid Zhang--Yeung inequality

    2 I(A;B|C) + I(A;B|D) + I(C;D) - I(A;B)
      + I(A;C|B) + I(B;C|A) >= 0,

including conditioning all terms on the same disjoint aggregate Z. The search
stopped after 20 seconds and 4,211,200 substitutions. It was incomplete. The
saved rows are in `research_sprint8/audit/two_bases_zy_challenge.json`.

A separately implemented Fraction-based checker, importing neither the
searcher's entropy expansion nor the model builder, verified all 20 saved
negative substitutions and the separately recorded minimum substitution. In
particular, on atomic indices (A,B,C,D)=(2,3,5,9) and conditioner mask 5394,
the exact normalized slack is

    -8397158250149631882071831 / 74300897703368051331509091.

The recorded minimum is confirmed as the minimum among the saved rows, not as
the global minimum over the incomplete search space. A deliberately corrupted
saved slack is rejected. See
`research_sprint8/audit/check_zy_rejections.py` and its JSON report.

Because Zhang--Yeung is valid for all finite distributions, its conditioned
version is valid by averaging over the conditioning value. It is a continuous
linear entropy inequality. Its strict violation therefore proves this
particular rational profile is **not almost entropic**, despite satisfying
the full Shannon relaxation and all the tested bridge inequalities.

This strengthens our classification of the certificate; it does not invalidate
the exact Shannon feasibility result. It also does not establish infeasibility
of the face after adding the new valid rows: another point on that face could
satisfy them. No new LP or reconstruction was run as part of this rejection
verification, and no universal bound has improved.

## Reproduction

From the repository root, with any suitable Python 3 runtime:

    python research_sprint8/exact/reconstruct_refresh.py --tolerance 1e-8 --seconds 45 --output research_sprint8/exact/two_bases_exact.json
    python research_sprint7/refresh/check_refresh_profile.py research_sprint8/exact/two_bases_exact.json
    python research_sprint8/exact/diagnose_rounding.py
    python research_sprint7/bridge/screen_conditioned_bridge.py research_sprint8/exact/two_bases_exact.json --output research_sprint8/exact/two_bases_bridge_screen.json
    python research_sprint8/audit/check_zy_rejections.py

Only the reconstruction's active-row selection reads floating point values.
The output certificate and independent verification need no numerical solver.
The bound of 45 seconds applies to the elimination phase, and successful
verification is mandatory regardless of timing or rank statistics.

## Consequence for the research direction

The next step cannot be a contradiction derived solely from these same
two-base Shannon constraints plus the three bridge tests for literal
aggregates: the certificate satisfies all of them. A useful continuation must
supply genuinely additional valid information (the newly violated Zhang--Yeung
rows are one concrete source), a richer compatibility
argument justified analytically, or an actual nonlinear construction. The
current universal interval remains 50/33 <= c(5,7) <= 8/5.
