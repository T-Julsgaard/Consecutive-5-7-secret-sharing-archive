# Consolidation and integration audit

**Subsequent revision:** the supplied AI review led to a 14-page LaTeX article
and a 10-page supplement, corrected Shannon-duality/prism attribution, and a
fuller conditional-extension proof. This file records the earlier 32-page
consolidation. See [the current review response](revision_review_response.md).

20 October 2026. Research baseline: `ddeada1`; existing manuscript baseline:
`68b0fd1`. The checkout was clean before consolidation. The earlier stable
snapshot `8871149` was not restored. Both handoffs and all fifteen sprint
checkpoints were reconciled with the current sources.

## Deliverables and editorial decisions

The current inventory is [CONSOLIDATED_RESEARCH.md](../CONSOLIDATED_RESEARCH.md).
It ranks findings F1–F9 and open questions Q1–Q11, links every sprint, and
separates the original objective from technical routes. Its rankings are an
editorial assessment, not a prediction of which conjecture will succeed.

The manuscript remains the same paper: the title, abstract, construction,
original Sections 1–13, Appendices A–F, vector figures, fonts, author block
and AI-use declaration are retained. The introduction gains a navigation
sentence. New Section 14 and Appendix G contain selected structural results;
the discussion is now Section 15 with ranked future priorities. The explicit
page plan grows from 26 to 32 pages, including one reference page.

| Research item | Decision and paper location | Reason and limits |
|---|---|---|
| Explicit 8/5 construction and prior linear lower bound | Preserve Sections 1–4 | Central original result; lower-bound method is credited to prior work |
| Uniform 50/33 bound | Preserve Sections 8,11 and Appendices B,C | Strongest unrestricted (5,7) bound; source construction and derived conditional refinement remain distinct |
| Finite homomorphic optimum | Preserve Section 9 | Keep uniform finite-group/normal-subgroup class; do not broaden to arbitrary group-labelled nonlinear functions |
| Older 3/2 face/nonattainment | Preserve Sections 5–7, Appendix A | Explains proof mechanism; stronger uniform theorem remains prominent |
| Five exact unrestricted optima | Preserve Section 13, Appendices E,F | Already integrated; do not duplicate or attribute them to the fifteen sprints |
| Family bounds, nine-inequality proof and comparison thresholds | Preserve Sections 11–13, Appendices C–F | Stronger/newer results supersede older intervals; established ladder/prism methodology remains credited |
| Forced original 50/33 profile | Include local consequences in Section 14.1 | Rank-17 whole-face argument, not a selected LP witness; do not assign averaged numerical entropies to each E=e |
| Finite weighted rectangle normal form | Include Proposition 12 and Appendix G.1 | Necessary and sufficient for specified local finite law; not a full cyclic or almost-entropic classification |
| Stochastic tension reduction | Include Section 14.2 and identity in G.3 | Robust necessary condition with explicit defects; prior C^1 functional credited to Banerjee–Griffith |
| Corrected uniform-component equivalence | Include Proposition 13 and Appendix G.2 | Exact transfer retains independence defects D; truth of the proposed nonlinear inequality remains open |
| Completion-error identity and closure gap | Include Appendix G.3 and future priorities | Prevents the most consequential invalid infimum inference; no repair/density theorem is supplied |
| Actual conditioning counterexamples | Include one explicit source in G.2; preserve all three in supplement | Demonstrates why component conditioning cannot silently preserve the independence premises |
| Disproved C^1<=3L and sharp leakage controls | Summarize Section 14.2; retain proofs/checkers | Prevents a false proof using the true reduction; does not refute Delta<=3L |
| Quantitative common-information bridge | State in G.3; full proof supplementary | Reusable closure-valid tool, but missing extraction hypothesis prevents a stronger bound |
| Finite support rigidity and transport normal form | Local premise/count context in Section 14/G.1; details supplementary | Useful endpoint necessities; finite uniformity is not a general entropy uniformization theorem |
| Single/coupled/adaptive/shared-secret relaxation witnesses | Overview F9 and original Section 9 barrier | Finite tested scope; some witnesses fail non-Shannon cuts, none are actual schemes |
| Affine-grid exclusion and fixed-encoder limitations | Overview F9 and supplementary proofs | Narrow construction exclusions would distract from main theorems |
| Qualitative mixing/bottleneck controls | Overview F9, supplementary | Actual-scheme counterexamples show need for numerical endpoint data; not universal nonexistence |
| Nonlinear three-share cores and source-specific W obstructions | Overview F9, supplementary | Arbitrary coupled tensors of those sources excluded, not every source with same profile |
| Scalar agreement/ANOVA and residual-only barriers | Overview F9, supplementary | Exact limitations of declared relaxations, not distribution or full PSD feasibility |
| Anchored/parity decoders, 72-row core, fiber classification and cyclic development | Overview F9, supplementary | Reproducible actual-law exclusions with finite/mechanism-specific scope; no improved global construction |
| Numerical timeouts, failed rationalizations and unretained n=15 run | Retain historical artifacts; no manuscript theorem | No exact feasibility/infeasibility claim from numerical status |
| New research questions | Rank Q1–Q11 in overview, selective priorities in Section 15.1 | Fundamental questions precede technical routes; necessary missing implications stated |

## Reconciliation of superseded claims

- The fifteen sprints' 'paper unchanged' and 'matches stable 8871149' describe
  their historical checkpoints, not today's manuscript. No rollback occurred.
- The original cost-2 (6,9) construction remains valid; it is superseded by the
  cost-7/4 construction. Likewise old [7/4,2] for (5,8) is now exact 7/4.
- Early coupled/refresh rationalizations failed exact checks; later specified
  systems have exact feasible witnesses. Witness rejection by a non-Shannon
  inequality is not whole-face rejection.
- The broad 50/33 family bound and all-j ladder lower proof do not improve
  prior numerical bounds in every parameter range. The overview says so.
- Extra triple counterexamples concern authorization in the cyclic **dual**.
  Graph covers remain valid graphs after they stop realizing the cyclic rule.

## Primary-source and attribution audit

Sources reopened during consolidation, 20 October 2026:

| Primary source | Scope checked and consequence |
|---|---|
| [Herranz–Sáez (2025)](https://link.springer.com/article/10.1007/s10623-025-01651-7) | Definitions and Theorems 9,10; linear graph transfer and reported comparison bounds; no general nonlinear duality inferred |
| [Csirmaz (2026), audited v1](https://arxiv.org/html/2607.16773v1) | Spectator-preserving almost-entropic reduction, Lemma 6 and surrounding construction; manuscript's conditional refinement remains a derived result |
| [Banerjee–Griffith (2015)](https://arxiv.org/pdf/1509.03706) | Section II-D, equation (11): stochastic minimum tension sum and finite auxiliary cardinality; credit for C^1 remains prior |
| [Kaced–Romashchenko (2013)](https://arxiv.org/pdf/1207.5742) | Section V-A, Theorem 5: some conditional inequalities fail on almost-entropic points; precedent for checking closure, not disproof of this project's density question |
| [Stinson (1992)](https://www.terpconnect.umd.edu/~abarg/626/Stinson%20Secret%20Sharing%2092.pdf) | Four-participant classification and structure #12; ordinary optimum does not settle extra local independence/completion constraints |
| [Csirmaz's ladder paper](https://www.renyi.hu/~csirmaz/tatra/ladder.pdf) | Author-hosted primary PDF retrieved; text extraction is garbled and web screenshot failed in this session. Prior visual audit in notes/ladder_exact_cases.md remains the basis for precise Claim 2.1/Theorem 2.3 attribution; no fresh visual recheck claimed |

This is a focused scope/attribution check, not an exhaustive priority search.
No new historical first or independent human review is claimed. The existing
SOURCES.md records the broader historical primary-source audits and caveats.

## Verification of this revision

Rebuild with `python paper/build_paper.py`, then run
`python paper/package_paper.py`. The latter runs the existing 18 principal
commands and the 43 exact checks in
[paper/consolidation_checks.json](../paper/consolidation_checks.json), spanning
every sprint and including separately implemented probability, symbolic and
finite-field checks for the newly included structural statements.

The production record contains the actual command logs and results. These are
selected verification commands, not a claim that every historical discovery
search or every checker in the repository was rerun. General mathematical
theorems are supported by the written proofs; finite controls verify their
premises and identities rather than enumerating every possible law.

PDF verification checks the explicit page count, body bounds, embedded fonts,
missing characters, references, old and new theorem markers, source hashes
and archive integrity. Poppler contact sheets cover all 32 pages; new pages
19–20 and 27–32 additionally receive full-resolution visual inspection.
No clipping, overlap or unreadable mathematical symbols remain after review.
The unchanged original proof/figure text is also compared to baseline to guard
against accidental loss. Exact command logs and final artifact hashes are in
[production_checks.json](../paper/production_checks.json) and
[MANIFEST.json](../paper/MANIFEST.json).

Git attributes now classify PDF and ZIP outputs as binary, preventing text
line-ending conversion and spurious whitespace diagnostics on generated media.
Four regenerated historical checker reports change only elapsed-time fields;
their mathematical results are unchanged. The source package includes those
latest verification reports and the consolidated documentation.

## Unresolved proof concerns

The main mathematical question and Q/L3 are still open. The component theorem
does not supply the missing approximate-completion bridge, the tension bound
has no contradictory privacy-sensitive upper estimate, and the stability
bridge has no macroscopic-label extraction theorem. A new local nonlinear law
would still need seven-participant compatibility. General extension machinery
is an attributed premise of the 50/33 argument, not replaced by finite testing.
All verification, including separate implementations, is AI-assisted.

All requested work is local. No push, publication, submission or contact with
other people is authorized or performed by this revision.
