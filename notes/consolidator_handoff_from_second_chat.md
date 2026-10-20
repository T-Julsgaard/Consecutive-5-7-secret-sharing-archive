# Consolidator prompt: findings from the second cyclic-secret-sharing chat

Copy this document as the consolidation brief. It records this chat's final
results, evidence, limitations and future questions. The present task only
creates this handoff; it does not revise or consolidate the manuscript.

## Your assignment

Consolidate these findings with the project's other research into a coherent,
accurately attributed paper. Audit the statements against their proof files,
remove superseded claims, and preserve the distinction between theorems,
explicit constructions, relaxation witnesses and unsuccessful searches.
Most results below already appear in the current 26-page manuscript; reconcile
them rather than appending duplicate sections. Incorporate other agents'
findings only after checking their evidence and compatibility.

Repository:

    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing

Research branch: `research/unrestricted-optimum-sprint`.
Research/manuscript cutoff for this handoff: `68b0fd1`.
Baseline BEFORE this chat: `a30c5f1`.
Inspect current Git status before editing; other work may have arrived since
the cutoff. Do not overwrite unrelated changes. Commit completed changes
locally with author `T-Julsgaard <T.Julsgaard@proton.me>` and exactly one
`Co-authored-by: Codex <codex@openai.com>` trailer. Do not push or publish.

## Read these first, in this order

1. Final comparison and authorship/scope baseline:
   `C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/notes/progress_comparison.md`
2. Latest two exact cases, common short proof, general construction boundary,
   and focused literature audit:
   `C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/notes/ladder_exact_cases.md`
3. Optimal six-of-nine construction:
   `C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/notes/exact_six_of_nine.md`
4. The two cost-2 exact cases:
   `C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/notes/two_exact_optima.md`
5. Stronger three-extra-participant family:
   `C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/notes/three_gap_family.md`
6. Six-participant obstruction and conditioning transfer:
   `C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/notes/family_lower_bound.md`

The earlier notes are chronological. For example, `three_gap_family.md`
still describes c(5,8) as lying in [7/4,2], and says exact cyclic ratios from
k=5 are undetermined. Those statements were superseded: c(5,8)=c(6,9)=7/4.
The original cost-2 construction for (6,9) remains valid but is superseded
by its cost-7/4 construction. Use the final results below as the current
inventory, and retain earlier attempts only where they explain a limitation.

## What was already known in this project before this chat

The explicit F17 cyclic (5,7) scheme of ratio 8/5, its matching prior linear
lower bound, finite homomorphic optimality at 8/5, and the unrestricted
interval [50/33,8/5] were present at baseline a30c5f1. The conditional
almost-entropic extension machinery behind 50/33 also predates this chat.
Do not credit this chat with first establishing those results.

The interval for unrestricted c(5,7) is STILL [50/33,8/5]. No numerical
improvement or unrestricted optimality theorem for that case was obtained.

## Final inventory of findings from this chat

### 1. An infinite family from a weighted six-participant obstruction

For j>=2 and k>=2j+1,

    c(k,k+j) >= 50/33.

The theorem also holds for average share entropy. In particular,

    c(k,k+2) >= 50/33 > 3/2 = ell(k,k+2),   k>=5.

This extends the circle-versus-line separation to an infinite family.
For j>=4 the 2025 source already gives stronger numerical lower bounds;
the general statement must not be advertised as a numerical improvement
throughout its entire parameter range. The later 37/20 result supersedes
50/33 on the relevant part of the j=3 family.

The reusable obstruction Lambda has participants R={0,...,5} and minimal
authorized sets R minus {i,i+1}, i=0,...,4. It satisfies

    25(H(X0)+H(X5)) + 8(H(X2)+H(X3)) >= 100 H(S).

The certificate combines 30 elemental Shannon inequalities with one
conditional almost-entropic extension inequality. Retaining positions
0,1,j,j+1,2j,2j+1 and revealing the other shares transfers the result.
The outer gap condition k>=2j+1 is essential; the excluded boundary has
extra endpoint authorization. Weighted conditional entropies are averaged
before conditioning is removed; do not interchange a maximum and an
expectation.

Evidence:

    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/family_bounds/six_minor_certificate.json
    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/family_bounds/check_six_minor.py
    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/family_bounds/check_embedding.py

The checks include 1,800 elemental witness rows, corrupted certificates,
9,728 contracted-coalition checks, excluded boundaries and an actual F17
conditional-law control. The all-size theorem follows from the gap proof,
not from finite enumeration.

### 2. Stronger Shannon-only bounds for three extra participants

    c(k,k+3) >= 7/4,      k>=5;
    c(k,k+3) >= 37/20,    k>=7;
    c(9,12) >= 89/48.

All hold for average entropy as well as the maximum alphabet-log objective
with a uniform secret. They use Shannon inequalities and perfectness,
without the almost-entropic extension premise used for 50/33.

A ten-participant path obstruction Pi has minimal sets R minus
{i,i+1,i+2}, i=0,...,7, and satisfies

     7(H(X0)+H(X9)) + (H(X1)+H(X8)) + 6(H(X2)+H(X7))
    +2(H(X3)+H(X6)) + 4(H(X4)+H(X5)) >= 74 H(S).

The coefficient sum is 40. Conditioning on participants outside ten
consecutive positions transfers this to all n=k+3>=12. Separate cyclic
certificates cover the smaller n=8,9,10,11 cases; the n=12 cyclic certificate
gives the individual refinement 89/48.

Evidence directory and checkers:

    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/family_bounds/shannon_certificates/
    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/family_bounds/check_shannon_family.py
    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/family_bounds/check_three_gap_transfer.py

There are six certificates: cycles n=8,9,10,11,12 with j=3, and the
ten-position path. They contain respectively 24,28,54,81,130,198 positive
Shannon terms, excluding optimization-cap bookkeeping rows. Checks cover
299,842 elemental witness rows and 19,456 transfer coalitions, with mutation
and boundary controls.

### 3. Five attained unrestricted optima

| Original cyclic instance | Exact optimum | Field | Secret dimension | Share dimension | Original randomness dimension |
|---|---:|---:|---:|---:|---:|
| (5,8) | 7/4 | F17 | 4 | 7 | 36 |
| (6,9) | 7/4 | F17 | 4 | 7 | 44 |
| (6,10) | 7/4 | F23 | 4 | 7 | 46 |
| (7,11) | 2 | F17 | 2 | 4 | 31 |
| (8,13) | 2 | F17 | 2 | 4 | 37 |

Every lower bound applies to arbitrary finite perfect schemes and infima.
Every upper bound is attained by explicit linear matrices. The same values
are optimal for average share entropy. The field-coordinate dimensions are
those of the actual ORIGINAL cyclic schemes, not just auxiliary graphs.

The five scheme files are:

    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/constructions/cyclic_5_8_7_4.json
    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/constructions/cyclic_6_9_7_4.json
    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/constructions/cyclic_6_10_7_4.json
    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/constructions/cyclic_7_11_2.json
    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/constructions/cyclic_8_13_2.json

Construction families:

* For (7,11) and (8,13), complete bipartite C4 blocks have sides
  {t,t-2} and {t+j,t+j+1}, n=2j+3. Every vertex occurs four times and
  every edge twice. A two-coordinate outer evaluation code gives ratio 2.
* For (6,9), relabel the dual as C9(1,3). Use the nine K_(2,3) blocks
  {t,t+2}|{t-1,t+1,t+3}, plus two copies of each triangle {t,t+3,t+6},
  t=0,1,2. Each vertex has load seven and every edge coverage four.
* For (5,8) and (6,10), put m=j+1, n=2m. Use paths
  {t}|{t-j,t+j} and two copies of squares
  {t,t+j+m}|{t+j,t+m}, with square representatives t=0,...,m-1.
  Again vertex load is seven and edge coverage four.

These are applications of standard ideal-block decompositions and LINEAR
orthogonal-code duality. They are not new general sharing techniques.

Construction/checking programs:

    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/family_bounds/circulant_c4.py
    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/family_bounds/nine_vertex_cover.py
    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/family_bounds/ladder_cover.py
    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/linalg.py
    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/verify_scheme.py

The last program implements rank elimination separately from the constructor.
Every coalition is checked for zero leakage or full recovery, and the saved
matrices are compared with regenerated ones. The original minima are checked
against consecutive runs. No general unrestricted complexity duality is used.

Cost-2 lower certificates and checker:

    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/family_bounds/diagonal_certificates/cycle_11_j4.json
    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/family_bounds/diagonal_certificates/cycle_13_j5.json
    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/family_bounds/check_diagonal.py

These contain 89 and 242 Shannon terms, excluding one cap row per file,
and 440,346 checked elemental witness rows. Dihedral averaging gives
T-2>=0 directly on the ORIGINAL cyclic entropy profile.

### 4. A common nine-inequality proof with an explicit all-size identity

For every j>=3,

    c(j+2,2j+2) >= 7/4.

After normalizing H(S)=1 and dihedrally averaging, T is average singleton
entropy. Nine ordinary or strengthened submodularity/monotonicity instances
with weights (1,1,2,1,1,1,1,2,4) sum to exactly 4T-7>=0. The complete
parametric sets and explicit rotations/reflections cancelling all other
entropies are in `notes/ladder_exact_cases.md` above. These are nine aggregate
inequalities, not a claim that the expanded elemental support has size nine.

This supplies the short lower proofs for (5,8) and (6,10). For j>=5 the
2025 lower bound is already at least as strong, so do not claim a numerical
improvement there. The all-j proof is the explicit set cancellation, not a
finite parameter scan.

Evidence:

    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/family_bounds/ladder_certificates/
    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/family_bounds/check_ladder_identity.py

The directory contains two short identities and a supplementary full n=10,
j=4 Shannon certificate (55 Shannon terms plus one cap). The n=8 full
certificate is in the earlier j=3 directory. The checker verifies 32,788
elemental witness rows, 28 template parameters, and four corruption controls.

### 5. Exact value levels and line-versus-circle thresholds

Combining the new results with prior c(3,6)=c(4,7)=3/2 gives, for k>=3,

    c(k,k+3) = 3/2,          k=3,4   [prior];
    c(k,k+3) = 7/4,          k=5,6;
    c(k,k+3) >= 37/20>7/4,   k>=7.

Thus c(k,k+3)=7/4 IF AND ONLY IF k=5 or 6, within k>=3. This classifies
that value; it is not an exact formula for the larger cases.

Since the prior line value is ell(k,k+3)=5/3, the circle costs less than
the line at k=3,4 and more for every k>=5. The comparison direction changes
exactly at k=5. The j=2 family likewise costs strictly more on the circle
for every k>=5, by the 50/33 theorem.

### 6. Boundaries, barriers and unsuccessful attempts worth retaining

* The C4 graph cover exists beyond j=5, but it realizes the original
  cyclic (j+3,2j+3) dual only for 2<=j<=5. At j=6, (k,n)=(9,15), the
  missing triple {0,5,10} is authorized in the cyclic dual and independent
  in the covered graph. No all-j cyclic upper bound follows.
* The path-and-square graph cover exists for every j>=2, but its original
  cyclic (j+2,2j+2) interpretation requires j<5. At every j>=5, the triple
  {0,j-1,2j-2} obstructs extrapolation; the first case is (7,12) with
  triple {0,4,8}. These triples are authorized in the DUAL, not in the
  original consecutive access structure.
* The exact ten-position Pi witness proves 37/20 is optimal in that fixed
  Shannon relaxation. It is a method barrier for that minor and those
  inequalities, not a universal barrier to stronger cyclic bounds.
* A coefficient scan and a larger collection of six-participant extension
  contexts did not improve 50/33. Larger path searches at 11 and 12 retained
  positions numerically returned 37/20; no stronger retained exact result
  followed. The initial atom-orbit construction scan reproduced the old
  13/8 bound in a nine-person j=2 case.
* A larger n=15 numerical exploration produced no retained exact
  certificate. No numerical theorem should be quoted from it.
* No approximate-secret-sharing theorem, nonlinear construction improving
  (5,7), or proof of unrestricted 8/5 optimality was obtained.

## Attribution and historical scope

The comparison source is Herranz--Sáez (2025):
https://link.springer.com/article/10.1007/s10623-025-01651-7
Use Lemma 12 for the graph-duality range, Theorems 9 and 10 for reported
bounds, Theorem 6 for line values, and Section 5.1 for the comparison question.

The ladder technique and a pentagonal-prism lower bound are prior:
Csirmaz, *Secret sharing on the infinite ladder*, ePrint 2007/355,
Claim 2.1 and Theorem 2.3:
https://www.renyi.hu/~csirmaz/tatra/ladder.pdf
The (6,10) auxiliary graph is that pentagonal prism. Its graph optimum
must not be claimed as new. This chat supplied direct cyclic proofs,
explicit cyclic matrices and applications of established graph methods.

The indexed abstract of Maimani--Norozi (2013) also reports the 7/4 prism
family. Full-text retrieval timed out, and no proof detail from it was
assumed. Historical searches were bounded, not an exhaustive priority audit.
Describe improvements relative to the checked 2025 bounds without claiming
that every underlying graph fact is new. Preserve the manuscript's substantial
AI-assistance disclosure; separately implemented checks are not independent
human peer review.

## Where the current paper and production evidence live

    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/paper/manuscript.json
    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/paper/manuscript.md
    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/paper/build_paper.py
    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/paper/package_paper.py
    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/paper/README.md
    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/paper/production_checks.json
    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/paper/MANIFEST.json
    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/output/pdf/cyclic_secret_sharing_paper.pdf
    C:/Users/thoma/Documents/Git/Solved/cyclic-secret-sharing/output/pdf/cyclic_secret_sharing_source.zip

Edit the structured JSON source; the Markdown and PDF are generated.
Current Sections 11-13.4 and Appendices C-F contain this chat's additions.
The 26-page PDF has eight references. All 18 packaged proof-check commands
passed, fonts were embedded, bounds checked and rendered pages reviewed.
The source archive's manifest and stored artifact bytes were verified.
This handoff document was created after that archive snapshot; refresh the
archive when producing the consolidated revision.

From the repository root, the publication proof checks introduced here are:

    python family_bounds/check_six_minor.py
    python family_bounds/check_embedding.py
    python family_bounds/check_shannon_family.py
    python family_bounds/check_three_gap_transfer.py
    python family_bounds/check_diagonal.py
    python family_bounds/circulant_c4.py
    python family_bounds/nine_vertex_cover.py
    python family_bounds/check_ladder_identity.py
    python family_bounds/ladder_cover.py

These use the standard library. NumPy/SciPy are needed only for optional
discovery/regeneration; use the saved exact certificates for publication
verification. `family_bounds/generate_shannon_family.py` is bounded discovery
code, not the independent proof checker.

After manuscript changes:

    python paper/build_paper.py
    python paper/package_paper.py

Packaging reruns all 18 principal checks, including the nine listed above.
Use the PDF skill and visually inspect the new render, especially dense math
and tables. Keep the Cambria Math fallback and compact inline script spacing;
the subset symbol required a specific fallback fix. If the structure changes,
update production assertions/page expectations and review records honestly.

Bundled Python used successfully on this host:

    C:/Users/thoma/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe

## Relevant commits, in chronological order

* `37baca3` Extend the 50/33 lower bound to infinite cyclic families
* `15e726c` Add the cyclic family theorem and full certificate to the paper
* `10345de` Prove stronger Shannon bounds for the three-extra-participant family
* `4afaa9b` Expand the paper with stronger three-extra-participant bounds
* `7adb6a1` Determine two unrestricted cyclic optima with matching constructions
* `11a4e7b` Determine the unrestricted cyclic six-of-nine optimum at 7/4
* `d720c32` Expand the paper with three exact unrestricted cyclic optima
* `0da79f5` Determine two more cyclic optima with a common nine-inequality proof
* `68b0fd1` Present five cyclic optima and the common short ladder proof

No commits were pushed during this chat's work.

## Research questions to keep separate from established findings

These are suggestions for future work, not instructions to launch new
research while consolidating and not claims that any proposed answer holds.

1. **The original unrestricted gap.** Is c(5,7)=8/5? Can a closure-valid
   entropy argument raise 50/33, or can an actual nonlinear scheme beat 8/5?
   What new ingredient escapes the already checked method barriers?
2. **The next three-extra-participant cases.** What are c(7,10), c(8,11)
   and c(9,12)? Are 37/20 and 89/48 attainable, or can stronger valid lower
   bounds be proved? Search for constructions and lower improvements without
   treating a relaxation witness as a scheme.
3. **All-size behavior.** Can one obtain matching bounds or an asymptotic
   description of c(k,k+3)? The exact levels through k=6 and the later lower
   bounds do not determine monotonicity, a limit, or the larger exact values.
4. **Beyond graph duals.** Can hypergraph blocks accommodate the additional
   authorized dual triples in (7,12) or (9,15)? Can a correct replacement
   extend the useful construction method beyond its current range?
5. **Stronger reusable obstructions.** Can a different minor or an auxiliary
   entropy extension improve the 50/33 or 37/20 families? The fixed ten-person
   Shannon optimum says a stronger argument must change some ingredient.
6. **Shorter structural proofs.** Can the 37/20, 89/48 and cost-2 lower
   certificates be compressed into readable parametric arguments comparable
   to the nine-inequality identity? Can the 198-term path inequality be
   derived from a small number of interpretable lemmas?
7. **Other line-versus-circle regimes.** What happens for j>=4? Which
   parameter ranges favor the line or the circle, and can their boundaries
   be characterized beyond the completed j=2 and j=3 regimes?
8. **Construction economy and verification.** Can the five optimal schemes
   use smaller fields, less randomness, or smaller secret dimensions without
   worsening the ratio? Can the exact identities and conditioning transfers
   be formalized in a proof assistant, and can a specialist audit the
   almost-entropic extension assumptions and historical attribution?

## Expected consolidation deliverables

Produce one coherent manuscript and source package, a verified results table
with exact scopes and attribution, and a short list of remaining open problems.
Resolve contradictions using the final proofs above and the other agents'
audited evidence. Preserve negative results at their precise scope, avoid
duplicating chronological discovery history in the main argument, rerun the
appropriate checks, and report local commit hashes. Do not claim that this
handoff or the current manuscript has received independent human peer review.
