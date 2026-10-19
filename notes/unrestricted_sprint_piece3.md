# Focused piece 3: exact consistency of the tested coupled endpoint

**Result:** the two-orientation endpoint constraints tested here are
jointly consistent as a finite entropy relaxation at 50/33. Explicit
rational certificates now exist with three AND four individually tightened
copies in each family. Independent exact checking accepts both.

This settles the numerical uncertainty left in Sprint 2 for these finite
models. It does not establish an almost-entropic vector, a perfect scheme,
or consistency of all orientations at all horizons. The unrestricted
bounds remain

    50/33 <= c(5,7) <= 8/5.

The stable manuscript branch remains at 8871149. No manuscript edits,
pushes, or publications were made. This piece stops after this checkpoint.

## What exactly is feasible

Keep all original labels (seven shares and the secret), with original
dihedral symmetry only. Use the Sprint 2 bases M0=55 and M3=59 and their
targets a0=64 and a3=4. Within each source family impose permutation
symmetry, own-base copy equations, and functionality on its own base in
every other-family context. Retain every elemental Shannon row in this
count quotient. Do not impose the disproved cross-context copy equations.

Additionally impose the full original endpoint profile, every positive
dual Shannon summand at U0 through U3, and all represented proved scalar,
leakage, and cross-orientation conditions. The fourth-layer certificate
includes J4=0 and mutual conditional independence of the first four
individual sources given B, and also given C. It does NOT impose D4=D.
All applicable saved Zhang–Yeung/Matús cuts are included, conditioned on
every allowable count in the other family.

| Independent exact check | Three copies each | Four copies each |
|---|---:|---:|
| Full entropy coordinates | 4,096 | 6,400 |
| Elemental Shannon orbit rows | 59,656 | 97,544 |
| Recorded conditioned information rows | 72 | 170 |
| Own-base copy equations | 192 | 256 |
| Individual positive dual zeros | 184 | 184 |
| Cross-orientation CI equations | 16 | 20 |
| Failed constraints | 0 | 0 |

The certificates are `research_sprint3/reconstructed_m3.json` and
`research_sprint3/reconstructed_m4.json`. The standalone checker
`research_sprint3/audit/audit_endpoint.py` imports neither the discovery
generator nor an optimizer. It directly evaluates literal entropy-set
expressions using Python's exact Fraction arithmetic. Its generated
reports enumerate each constraint class. It also checks original
perfectness, normalization, nonnegativity, original symmetry, all-context
functionality, the face profile, and the represented scalar formulas.

An additional independently implemented bounded screen checked 600
genuinely cross-family Zhang–Yeung substitutions on each certificate:
one source from each family, two different original atoms, all assignments,
and the specified original conditioners. Neither point violates these
600 rows. This is a finite screen, not all non-Shannon inequalities.

## Why the previous candidates failed

The Sprint 2 saved rational point already satisfies ALL 248 separately
generated endpoint equalities exactly. Omitting those rows explicitly
from the earlier LP therefore does not explain its actual failed check.
They are still valuable for presolve and exact reconstruction.

The independent diagnostic finds 2,711 failed labelled rows elsewhere:
1,106 original/original CMIs, 1,348 original/source CMIs, 181 same-family
source/source CMIs, 70 mixed-family CMIs, five copy equations and one
information cut. The largest violation is approximately 1.85e-12. These
are exact failures of the stored fractions; their smallness does not
permit accepting the file as a certificate.

Floating-point optimization followed by separate bounded-denominator
rationalization did not preserve the coupled linear relations. The
original profile's denominator 33 does not determine auxiliary
denominators. Rounding the old point to that grid changes some entropies
by about 0.01514, so it is not a principled repair. A bounded integer-grid
rounding heuristic also returned no point; no exact nonexistence theorem
is inferred from that solver result.

The successful reconstruction uses a reformulated numerical candidate;
it does not retroactively certify the old saved fractions:

1. Scale all variables to y=33H. Every original and endpoint constant is
   then an integer. Treat source recurrences and proved endpoint equalities
   explicitly as equations.
2. Solve the equivalent finite endpoint LP with a bounded, one-thread
   interior-point run. This still yields approximate coordinates and is
   not a proof.
3. Select nearly active rows heuristically. Perform sparse Gaussian
   elimination with exact rational arithmetic on those integer equations.
   The selected three-copy face has rank 3,530 in 3,530 discovery variables;
   the four-copy face has rank 5,633 in 5,633 variables. Both determine
   unique rational candidates.
4. Recheck EVERY original inequality and equation exactly, including
   unselected rows. Then verify the full exported profiles using the
   independent literal-label implementation.

The active-set tolerance is not a mathematical premise. An inconsistent
or wrongly selected active set could fail; the final exact feasibility
check is the proof. Likewise, neither the numerical solver status nor
the reported active rank is needed to trust the supplied primal point.

The auxiliary fractions can be large. Every three-copy coordinate has
denominator dividing

    15411619256414832824333735109574008,

and every four-copy coordinate has denominator dividing

    673031038815028543323606415690697785701820353088762777231512192.

These are denominators of these certificates, not lower bounds on any
realizing alphabet and not a necessity for all possible witnesses.

## What this proves, and the demonstrated limitation

There is no contradiction in the specified two-family Shannon/copy/face
system, even with a fourth source layer and the recorded information
cuts. Any argument using only those finitely many relations must accept
these explicit points; it cannot exclude the endpoint. Repeatedly tuning
the same numerical LP would not strengthen this mathematical conclusion.

This does not establish that either vector is almost entropic. In
particular, no probability distribution, nonlinear scheme, or alphabet
at ratio 50/33 has been constructed. The certificates need not be mutually
compatible restrictions of one infinite extension. More orientations,
more sources, new cross-family information inequalities, or different
valid adaptive extensions could still exclude an endpoint extension.
No general limitation on all coupled-entropy methods is asserted.

Nor have we proved endpoint nonattainment. If nonattainment of finite
schemes were established alone, it would still allow an infimum of 50/33.
To improve the universal bound one must exclude approaching sequences.

There is a useful rigorous compactness criterion for a future negative
result. Normalize H(S)=1 and symmetrize any hypothetical sequence with
ratios tending to 50/33. Its normalized share entropy h tends to 50/33.
For any fixed finite tightened extension, every auxiliary is a function
of original shares, hence EVERY extension coordinate is between 0 and

    H(all shares) <= 7h.

A convergent subsequence exists. All source equations, Shannon rows and
fixed unconditional information inequalities pass to its limit. The
proved nonnegative loss identity forces the endpoint face equalities
there. Thus exact infeasibility of a genuinely necessary CLOSED finite
endpoint system would exclude approaching schemes as well, giving a
qualitative strict infimum gap. An explicit improved numerical constant
would preferably be obtained from a rational separating certificate and
the quantitative loss bounds. Here the tested systems are feasible, so
this criterion supplies no improvement.

## Recommendation and reproducibility

Pivot the next bounded piece toward the nonlinear affine-support target
from Sprint 2. The reason is the demonstrated limitation of this finite
endpoint relaxation, not evidence that the nonlinear target exists.
Use its exact projection-equality/disjointness verifier and design a
bounded search around those simultaneous constraints. Retain the entropy
route if a new information inequality, additional orientation relation,
or justified adaptive construction supplies mathematical strength absent
from the verified models. Do not simply rerun these models or repeat the
already exhausted single-base Shannon extension.

Independent checks require only the Python standard library:

```
python research_sprint3/audit/audit_endpoint.py research_sprint3/reconstructed_m3.json --require-feasible
python research_sprint3/audit/audit_endpoint.py research_sprint3/reconstructed_m4.json --require-feasible
python research_sprint3/audit/test_endpoint_audit.py
python research_sprint3/theory/endpoint_rows.py --profile research_sprint2/coupled_0_3_m3_face_simple_highs-ipm.json
```

Discovery uses the pre-existing local SciPy installation, one numerical
thread and explicit caps. The exact elimination also has a time cap:

```
python research_sprint3/endpoint.py --copies 3 --time-limit 45
python research_sprint3/reconstruct.py --copies 3 --seconds 60
python research_sprint3/endpoint.py --copies 4 --time-limit 45
python research_sprint3/reconstruct.py --copies 4 --seconds 60
```

Three-copy exact reconstruction took about 10 seconds total; four-copy
reconstruction about 58 seconds. Numerical discovery is exploratory;
the saved rational points and independent checks are the enduring evidence.
Separate audits and exact implementations are AI-assisted and do not
substitute for human specialist review. No historical priority is claimed.
