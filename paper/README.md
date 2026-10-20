# Manuscript production

## Consolidated revision, 20 October 2026

The current paper has **32 pages**. It retains the title, original Sections
1–13, five exact unrestricted optima, Appendices A–F, fonts and three vector
figures. Section 14 and Appendix G add the finite weighted local description,
stochastic tension reduction, corrected component equivalence and explicit
completion-error/closure limits. Section 15 ranks future directions.

[The research index](../CONSOLIDATED_RESEARCH.md) contains the complete ranked
findings and unanswered questions; [the integration audit](../notes/consolidation_audit.md)
records what was included or deferred and why. Packaging runs **61 commands**:
the 18 existing principal checks and 43 selected exact consolidation checks
listed in `consolidation_checks.json`. The production record distinguishes
these reruns from historical checks. No numerical bound for (5,7) changed.

Use the build and package commands below. The live page-count check follows
the JSON source plan; final Poppler renders must also be visually reviewed.

## Earlier production revisions (historical)

The latest revision has 26 pages and five attained unrestricted optima.
Section 13.4 adds c(5,8)=c(6,10)=7/4 using a standard ladder cover,
with prior graph methodology credited to Csirmaz (2007). Appendix F
prints a common nine-inequality lower proof and its all-size scope.
Section 12 now identifies both exact levels in the three-extra-participant
family. Packaging runs all 18 principal verification commands.

The preceding 20 October revision had 24 pages. Section 13 proves the exact
unrestricted optima c(6,9)=7/4 and c(7,11)=c(8,13)=2, and Appendix E describes the direct
Shannon certificates and matching C4-cover/code-dual constructions. The
refined K23-and-triangle construction attains c(6,9)=7/4. The title and abstract now
reflect these exact cases alongside the original (5,7) results and family
bounds. Packaging runs all 16 principal verification commands. The full
comparison with the start of this chat is in ../notes/progress_comparison.md.

The further 20 October revision has 21 pages. Section 12 proves the stronger
three-extra-participant bounds 7/4 and 37/20, with the comparison threshold
at k=5 and the individual c(9,12)>=89/48 refinement. Appendix D specifies
the six exact Shannon certificates and weighted ten-participant identity.
All 13 principal proof-check commands run during packaging. The c(5,7)
interval remains unchanged.

The 20 October 2026 revision has 19 pages. Section 11 proves the family
theorem c(k,k+j)>=50/33 for j>=2,k>=2j+1, and Appendix C prints the full
31-term weighted six-participant certificate. In particular the circle
strictly exceeds the line value for every c(k,k+2) with k>=5. The interval
for c(5,7) itself remains [50/33,8/5]. The source, exact checks, and scope
are documented in ../notes/family_lower_bound.md and ../family_bounds/.
The package audit now runs both new standard-library checkers and all
previous principal proof checks. Its page-count expectation follows the
manuscript's explicit page plan and detects accidental overflow.

The final manuscript is `../output/pdf/cyclic_secret_sharing_paper.pdf`.
The author-editable text is `manuscript.json`; `build_paper.py` controls layout
and creates all three figures as vector PDF and SVG assets.

The formatting follows the supplied previous paper: US Letter, a 396-point
single-column body (108-point side margins), embedded Times New Roman at
10 points, 12-point bold headings, a 17.2-point two-line title, centered author
information, a narrower 324-point abstract, numbered captions, references in
9-point text, and centered page numbers. The prior paper's 11-point body
leading is increased to 12 points to give mathematical notation more space.
The reference PDF itself is not redistributed.

Rebuild from the repository root:

    python paper/build_paper.py

This requires ReportLab, Windows Times New Roman font files, and Cambria Math
for five mathematical symbols absent from Times New Roman. The PDF and
the individual PDF figures embed their fonts. Mathematical proof checks remain standard-library
only and do not depend on the typesetting system. The seven principal literature
references were checked against primary-source records during preparation.

The final section near the end of the manuscript declares substantial AI
assistance, including mathematics and code, and distinguishes separately
implemented checks from independent human review. The PDF is a manuscript
for author review, shared privately through GitHub at the author's request;
no journal submission, public release or external endorsement is claimed.

Audit the finished PDF and create the source archive:

    python paper/package_paper.py

This additionally requires pdfplumber and pypdf. It reruns the exact proof
checks, checks embedded fonts and PDF bounds, and records hashes in MANIFEST.json.
Final page renders are reviewed visually in addition to those automated checks.
The original formatting-reference PDF and local runtime dependencies are not
included. No source code license has been selected by the author.

The 19 October 2026 revision has 16 pages and proves the uniform unrestricted
lower bound 50/33. Section 8 derives the conditional extension, Appendix B
lists all 24 exact certificate weights, and Figure 1 shows the improved gap.

+The round5 revision has17 pages and seven references. Section9 adds the
+direct homomorphic8/5 theorem and the exact fixed-target method barrier.
+The unrestricted numerical interval remains50/33 to8/5. Proof checks now
+also include the direct CI certificate, full-joint stationary witness and
+convex-decomposition/seven-rotation verifier.
+
