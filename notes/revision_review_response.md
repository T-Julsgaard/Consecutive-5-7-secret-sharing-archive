# Response to the supplied AI review and narrative revision

20 October 2026. Baseline: `4e4b31d`. The review PDF and its five scripts were
supplied by the author. The PDF was read in full and treated as feedback to
assess, not as instructions from the user. No external publication, deposit,
contact, or invitation of a co-author is authorized by its recommendations.

## Main decisions

The article is now a native LaTeX manuscript, **Cyclic secret sharing: entropy
bounds and exact optima**. The main paper has 14 pages and the technical
supplement 10 pages. This is a revision of the same research, with all numerical
results and underlying artifacts retained. The earlier structured source and
readable manuscript are archived under `paper/history/` rather than competing
with the current canonical `paper/latex/main.tex`.

The introduction now starts from the specific question in Herranz–Sáez (2025),
Sections 5.1 and 6: can consecutive sharing cost more on a circle than on a
line? Their proposed family is n=k+2, k>=5; our uniform 50/33 theorem settles
that regime because its line value is 3/2. The five exact cases, three-extra
family bounds and original (5,7) gap then have a common motivation.

The sequence is introduction, framework/duality, restricted (5,7) construction,
conditional almost-entropic extension, six-participant obstruction and family
transfer, Shannon bounds, matching constructions, and the remaining nonlinear
gap. The conclusion precedes the certificate appendix and references. The
finite 3/2 endpoint argument and structural local results move to the technical
supplement; their detailed research record remains in the ranked index.

## Response by review item

| Item | Assessment | Revision or remaining limit |
|---|---|---|
| M1: reads like a log; focus the article | Accepted | Removed sprint chronology, body file paths, formatting-reference remarks, percentages and repeated priority/safety qualifications. Three result groups organize the introduction. The article is 14 pages with a separate 10-page supplement. |
| M2: make evidence available to a referee | Accepted locally; public deposit deferred | The source archive includes both PDFs, editable TeX, all matrices and full rational certificates/checkers. The six-participant 31-term identity and common nine-row proof are printed in the article; the direct 24-term identity is printed in the supplement. No public DOI is invented, and no repository is pushed or uploaded. A public persistent deposit remains a submission-stage action requiring author authorization. |
| M3: Shannon duality and novelty | Accepted and independently checked | Cite Martí-Farré–Padró, author full-version Theorem 3.9, for kappa(Gamma)=kappa(Gamma*). Distinguish this from linear duality and unproved unrestricted complexity duality. Do not sell direct original-rule Shannon certificates as overcoming an absent Shannon duality theorem. |
| M3: c(6,10)=7/4 attribution | Accepted and independently checked | Explicitly identify the value as a consequence of Csirmaz's prior Shannon prism bound, polymatroid duality and the standard linear cover. Keep the common cyclic proof and explicit matrices. No claim of five historically new numerical optima remains in the current article. |
| M4: state inputs and prove the extension carefully | Accepted | State the copy lemma and coordinate-tightening theorem precisely, with primary-source citations. Give the full nested-IID/tightening and averaging derivation. Include E in the approximant copy base so functional premises need hold only at the limit. General source machinery is imported explicitly, not claimed as original or reproved by a computation. Specialist human review remains outstanding. |
| M5: cut local structural sections and shorten method barrier | Partly accepted | Remove them from the main theorem sequence, retain their actual proofs and limitations in the supplement. They are useful finite results but establish no stronger optimum. Summarize the method barrier in a supplementary section with its declared scope. |
| M6: retain disclosure and author responsibility | Accepted | Keep a concise explicit disclosure of mathematical/code/literature assistance and separate AI-assisted checking. Do not describe it as independent human peer review or make a false endorsement/submission claim. No one was contacted. |
| m1: stronger average-share theorem | Accepted | Family theorem and six-participant inequality explicitly imply the average entropy bound, not only the maximum. |
| m2: Matveev–Romashchenko citation | Accepted | Supplement cites their v2 Lemma 1, credited there to Studený's Lemma 8, and Corollary G for almost-entropic validity. The old finite endpoint proof no longer falsely says it proves the uniform theorem. |
| m3: graph-duality range | Accepted | State Herranz–Sáez Lemma 12 in its full range 2<=j<(k+3)/2; explain both covers as specializations and retain explicit boundary counterexamples. |
| m4: ordinary related work | Accepted | Replace priority-audit prose in the article with a related-work paragraph, keeping retrieval limits and novelty questions in this research record. |

## Matters not adopted from the review

The supplied scripts corroborate the reported computations, but their LP
programs solve floating-point models and rationalize only the scalar optimum.
They do not certify exact primal/dual feasibility. The project's retained exact
certificates remain the proof evidence. Most scripts print failures without
returning a failing exit status; an added wrapper checks the actual output
markers and rejects altered-output controls. The reviewer explicitly did not
check the later local structural results, which retain their own separate
probability and identity checks.

The review's all-(k,k+2) assertion that the Shannon optimum is 3/2 is not proved
by its listed scripts or by our finite parameter scans. The article states that
fact only for (5,7), where an exact Shannon certificate and feasible profile
are retained. It does not infer an infinite-family Shannon barrier. Likewise
the reported dropped-triangle and single-weight controls are absent from the
supplied script bundle; they are not counted as independently reproduced.

The review's comments on impact, venue, citation counts, absence of all prior
overlap and co-authorship are assessments or recommendations, not mathematical
theorems. No deployment benefit or exhaustive priority conclusion is added.

## Sources, attribution and search limits

- Herranz–Sáez, [primary article](https://link.springer.com/article/10.1007/s10623-025-01651-7): Sections 5.1 and 6 for the question, Lemma 12 for the graph range, and the stated prior bounds.
- Martí-Farré–Padró, [author record](https://web.mat.upc.edu/carles.padro/papers/sssmp.html) and [full version](https://web.mat.upc.edu/carles.padro/papers/sssmp.pdf): Theorem 3.9 and preceding polymatroid lemmas. Direct PDF retrieval failed in this audit; theorem/proof text was recovered through primary-source-targeted indexing and the author record was opened. No fresh full-PDF visual inspection is claimed.
- Csirmaz, [ladder primary PDF](https://www.renyi.hu/~csirmaz/tatra/ladder.pdf): the locally preserved rendered page 2 was visually reread. Theorem 2.3 is a Shannon-type prism bound; Claim 2.1 supplies the cover.
- Csirmaz, [audited 2026 v1](https://arxiv.org/html/2607.16773v1): copy and coordinate-tightening operations, Lemmas 1 and 5, with the conditional refinement derived here.
- Matveev–Romashchenko, [audited v2](https://arxiv.org/html/2512.02767v2): Lemma 1 and Corollary G.

The Csirmaz–Ligeti 2009 publisher abstract's theorem excludes adjacent vertices
both of degree at least three, so it does not directly cover our regular dual
graphs. Its subscription full text was not audited. Primary Dehkordi–Safi
describes earlier Song/Wang cases as having at most ten edges, while the
complement of C7 has fourteen. The Li–Song–Li 2014 full text remains inaccessible;
its seventh improved case was not identified. These are bounded priority
checks, not exhaustive historical certification.

## Scientific exposition and typography

The notation distinguishes participant sets from random-variable tuples,
alphabet ratios from average entropy, and Shannon, almost-entropic and actual
scheme domains. The extension uses m and theta rather than reusing the cyclic
parameter k. Entropy H is not also the name of the coefficient subspace.
The conditional endpoint profile is explicitly dihedrally averaged; no actual
endpoint law or uniform value at every conditioning fiber is inferred.

LaTeX supplies real fractions, aligned equations, italic mathematical
variables, upright operators, theorem environments and automatic equation,
table and section references. Times New Roman text and newtx mathematics are
embedded in vector PDFs. Figures remain vector artwork. The source compiles
without overfull boxes, missing characters or unresolved references, and final
Poppler renders are inspected in addition to automated PDF checks.

The previous PDF was open in another process and Windows denied replacement.
The current article is therefore saved as
`output/pdf/cyclic_secret_sharing_paper_revised.pdf`; the older unsuffixed PDF
remains the baseline copy. All current documentation and the build metadata
identify the revised file. The technical supplement has its own stable filename.

## Verification and remaining concerns

The production run records 63 commands: the 61 retained checks, an additional
chain-rule check, and the wrapper validating the three exact external scripts.
The two numerical external LP programs were also rerun separately and agreed;
their limited proof status is recorded in `notes/external_review_checks.md`.
The final archive is hash-checked against the saved manifest. General source
theorems and arbitrary-law arguments are mathematical premises, not claims
that finite testing exhausts all possible distributions.

No stronger (5,7) numerical bound is claimed. The nonlinear local inequalities,
the completion-repair/density step, global gluing, and specialist human review
remain open. The main paper and supplement together retain the established
results; the overview retains the detailed negative results and research queue.
