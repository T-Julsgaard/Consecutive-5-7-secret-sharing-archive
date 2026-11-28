# Manuscript production

## Revised LaTeX manuscript

The [revised PDF](../output/pdf/cyclic_secret_sharing_paper_revised.pdf)
uses the supplied Erdős template. The [editable manuscript](revised/cyclic_secret_sharing_paper_revised.tex)
uses the sibling `erdos-paper.sty` and the three vector PDFs in `figures/`.

Build with Tectonic from the repository root:

    cd paper/revised
    tectonic -X compile -o ../../output/pdf cyclic_secret_sharing_paper_revised.tex

Alternatively, run `latexmk -pdf -interaction=nonstopmode -halt-on-error cyclic_secret_sharing_paper_revised.tex`
from `paper/revised` to build a local copy. The verification appendix lists
the Python checks for the construction and exact certificates.

## Original illustrated manuscript

The original PDF is `../output/pdf/cyclic_secret_sharing_paper.pdf`.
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
for four mathematical symbols absent from Times New Roman. The PDF and
the individual PDF figures embed their fonts. Mathematical proof checks remain standard-library
only and do not depend on the typesetting system. The three principal literature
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
