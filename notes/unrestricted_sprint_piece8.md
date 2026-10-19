# Focused piece 8: resolving the shared-secret test and its global geometry

20 October 2026, Europe/Copenhagen. **The unrestricted optimum remains open.**

    50/33 <= c(5,7) <= 8/5.

No better construction, stronger universal bound, finite endpoint exclusion
or exclusion of approaching schemes was proved. The main concrete outcome
is a complete exact resolution of the previously unresolved two-base
Shannon test. The analytical outcome identifies the right global
completion structure and what the stability inequality would require of it.

The manuscript, PDFs and stable branch at 8871149 remain preserved. This
piece adds research notes, exact certificates and separate verifiers only.

## 1. The two-base Shannon relaxation is exactly feasible

The model from Piece 7 uses the original eight labels, an independent
fresh secret T, and completed missing pairs {0,2} and {0,3}. Both pairs
use the same T. It retains all original and refreshed entropy marginals,
fresh-secret independence, valid endpoint functional dependencies, and
all thirteen-variable elemental Shannon inequalities.

Using the SAVED numerical point, without another optimizer run or a larger
model, coherent integer elimination reconstructed an exact rational point.
The 18,743 selected nearly active equations have exact rank 5,178, equal
to the number of free coordinates. They are consistent, and their unique
solution satisfies all 112,592 distinct compressed inequalities exactly.
The bounded elimination took about 5.5 seconds. Its largest coordinate
denominator is 9006169418590066828061708.

A separate full-profile checker, which imports neither the builder nor
its functional closure, verifies:

* all 159,744 elemental conditional mutual informations and 13 terminal
  conditional entropy inequalities;
* 256 original marginals, 512 refreshed marginals and 256 fresh-secret
  independence equations;
* 256 all-context functional-completion equalities, and the two-block
  conditional independence given the original tuple and T;
* rejection of an intentionally corrupted secret marginal.

The three Piece 7 conditional stability inequalities also pass every one
of the point's 8,192 literal aggregate auxiliaries exactly. This establishes
that this specified Shannon system, even with those literal bridge tests,
cannot exclude 50/33. It does not cover every auxiliary or valid information
inequality.

The earlier coordinatewise rational reconstruction violated 4,301
compressed rows. One violated four-coordinate cancellation becomes exactly
zero in the corrected point. Individual denominator caps were breaking
coupled equations; numerical near-feasibility was neither a proof of
feasibility nor evidence of model inconsistency. The full diagnosis and
reproduction commands are in `sprint8_exact_refresh.md`.

## 2. The exact feasible point is nevertheless NOT almost entropic

It is essential to test the point beyond the axioms used to produce it.
A bounded, exact Zhang--Yeung challenge found negative rows. One particularly
simple instance, for atoms [0,11,5,6] and conditioner mask 20, has slack
exactly -2/33. The row is

    2 I(A;B|C,Z) + I(A;B|D,Z) + I(C;D|Z)
      - I(A;B|Z) + I(A;C|B,Z) + I(B;C|A,Z) >= 0.

It is the standard unconditional Zhang--Yeung inequality applied after
conditioning, not a conjectural information inequality or a linear-rank
premise. The formula was checked against Dougherty--Freiling--Zeger,
*Non-Shannon Information Inequalities in Four Random Variables*,
arXiv 1104.3602v1, Theorem 3, printed page 4:
[primary paper](https://arxiv.org/pdf/1104.3602).

Because this is a continuous linear inequality valid on all entropic and
almost-entropic profiles, the saved point is definitely not almost entropic
and cannot be an actual scheme. A separate checker recomputes all twenty
saved violations and the most negative tested example. The 20-second
challenge was PARTIAL: it tested 4,211,200 atomic/conditioner rows, not every
possible substitution. One violation alone is enough to reject the point.

This does NOT reject the entire endpoint face, nor prove that adding these
cuts makes it infeasible. No reoptimization or larger search is launched
in this piece. The exact feasibility certificate remains a valid certificate
for its stated Shannon relaxation. This distinction avoids interpreting a
proved method limitation as an upper-bound construction.

## 3. Global completion maps have a permutation normal form

At a hypothetical finite uniform-secret endpoint, every maximal private
base U and target secret t uniquely specify a full row F_U^t(x), keeping
the original U projection. Each map restricts to a bijection between any
two secret slices. Its correct function-level identities are

    F_U^t F_U^r = F_U^t,
    F_U^t F_V^t = F_V^t.

Composition is right to left. These maps generally do NOT commute.

Choose a reference secret and private base to identify every secret slice
with a common noise set Q. Each base then supplies secret-indexed
permutations g_(U,s) of Q. The participant coordinate functions must obey

    (f_i(s,q))_(i in U) = r_U(g_(U,s)(q)),

with r_U injective, simultaneously for all fourteen private bases. The SAME
coordinate f_i must agree in every base containing participant i.
Together with explicit authorized reconstruction these equations have a
converse: they give a perfect reversible-private-fiber scheme under uniform
sampling. Endpoint cardinalities and full authorized independence remain
additional essential conditions. Arbitrary permutations alone do not solve
the design problem or imply homomorphic encoders.

Closed secret-transport loops act by permutations on Q. Their orbits are
EXACTLY the private-fiber components from Piece 6. Hence an invariant label
of all those loops is just the old common-component label; it is not a new
source of nontrivial common information. A finite endpoint requires this
action to be transitive. Distinct-secret, distinct-base two-step loops must
also be derangements, because the union of two private bases contains at
least six participants and every endpoint six-tuple determines the full row.

Exact genuine two-out-of-two and two-out-of-three controls verify the
normal form and disprove blanket commutation or path independence. A binary
secret with shares (R,R+S) on a large cyclic noise set has transitive loops
yet admits a balanced label with conditional entropy 2/n at one private
base and zero at the other. Thus transitivity alone says nothing sufficient
about approximate invariants. These are controls for other access structures,
not cyclic (5,7) endpoint witnesses.

Full derivations and their limits: `sprint8_global_completion.md`.

## 4. The stability bridge becomes an entropy-expansion requirement

For a maximal private U, redraw X' from the conditional law of X given X_U.
This is a private heat-bath update and may change the secret. It is distinct
from Piece 7's authorized-pair updates. For any deterministic label Z=f(X),

    H(f(X')|X) = H(Z|X_U).

Thus the already proved bridge controls labels nearly preserved by every
private update. At an exact endpoint it requires a global expansion property:
no substantial label can be nearly unchanged under all such updates.

For a cut A with mass p, let

    Q_U = P(X in A, X' outside A).

The binary label has H(1_A|X_U)<=h2(2Q_U). Therefore, when
h2(p)-57 delta>0, at least one private U satisfies

    Q_U >= (1/2) h2^(-1)((11/620)(h2(p)-57 delta)),

where delta=average_i H(X_i)-(50/33)H(S). At an exact endpoint every cut
whose probability is between 1/4 and 3/4 has some Q_U>1/4096. The uniform
mixture of fourteen updates consequently has such directed cut flow
greater than 1/57344. The constants are conservative, with an elementary
exact check in the note and script.

This is a consequence and geometric interpretation of the existing bridge,
not a new independent inequality or an improved lower bound. It is stronger
than connectedness. However delta here is in ABSOLUTE bits. Normalized excess
delta/H(S)->0 with growing secrets does not force delta->0. One-bit cuts
therefore do not settle the infimum. A useful contradiction needs a
macroscopic label, with entropy comparable to H(S), or a genuinely closed
normalized argument. No bottleneck of that size is proved to exist.

## 5. A separate audit of what entropy matching forgets

The actual refresh construction uses equality of the original conditional
LAW, but its entropy relaxation retains only equality of entropy marginals.
These must not be interchanged in a composition proof.

An exact F3 control takes independent S,T,R and original shares (R,R+S).
The genuine completion is Y=R+T; a twisted one is Y'=R+2T. The full tuples
(S,T,R,R+S,Y) and (S,T,R,R+S,Y') have identical entropies on all 32 subsets,
as checked by exact projection-fiber multiplicities on 27 rows. Yet on
T=S, the original-kernel identity holds surely for Y and only with
probability 1/3 for Y'. The named laws differ.

No inequality on those five-label entropy signatures can distinguish the
two controls. This is a finite-signature blind spot, not a proof that
additional entropy auxiliaries or almost-entropic methods cannot work.
It does not invalidate the necessary refresh constraints. It prevents
silently substituting function-level consistency for entropy equality.
Details: `sprint8_secret_alignment.md`.

## 6. Assessment and next direction

The two-base question is resolved at the Shannon level: it is feasible,
including the tested stability constraints. That particular rational witness
is now independently disproved as almost entropic. The global composition
argument did not force the positive common information needed for a gap.
We instead obtained an exact permutation formulation and an expansion
requirement that identifies what a successful contradiction must violate.

The next analytical target should be whether the FULL cyclic coordinate
compatibility and authorized independence force a macroscopic low-expansion
label for private updates. If they do, the bridge supplies a quantitative
contradiction. If they do not, an explicit compatible nonlinear permutation
design would be more informative than further local exclusions. The exact
permutation description applies at a finite endpoint; any extension away
from it needs its own proof. It is not an assumption on all below-8/5
construction candidates.

The existing two-base point also supplies specific valid cuts for any
future analytically motivated strengthening. Adding them or increasing
the number of bases without a reason is not automatically productive.
Neither side of the main optimum question is favored by the current
evidence. No manuscript theorem is changed.

This bounded piece stops at its local checkpoint. No remote compute,
new numerical LP, manuscript edit, push or publication was used. The
heartbeat remains paused between user-directed pieces. Exact elimination
and the witness challenge used bounded local CPU and the standard library.

## Reproduction

```
python research_sprint8/exact/reconstruct_refresh.py --seconds 45 --output research_sprint8/exact/two_bases_exact.json
python research_sprint7/refresh/check_refresh_profile.py research_sprint8/exact/two_bases_exact.json
python research_sprint8/exact/diagnose_rounding.py
python research_sprint7/bridge/screen_conditioned_bridge.py research_sprint8/exact/two_bases_exact.json --output research_sprint8/exact/two_bases_bridge_screen.json
python research_sprint8/audit/check_zy_rejections.py
python research_sprint8/global/check_transport.py
python research_sprint8/audit/check_secret_alignment.py
```

The optional 20-second fixed-point challenge can be rerun with
`research_sprint8/audit/challenge_refresh.py`; its completion count depends
on the machine. The saved exact negative rows, rather than a timing claim,
are the reproducible rejection evidence. All separate implementations and
reviews are AI assisted, not independent human peer review. Historical
priority of the structural deductions is unestablished.
