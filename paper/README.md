# Manuscript production

## The paper

The [PDF](../output/pdf/cyclic_secret_sharing_paper_revised.pdf) is built from the
[editable manuscript](revised/cyclic_secret_sharing_paper_revised.tex), which uses the
sibling style file `erdos-paper.sty` and the three vector PDFs in `figures/`.
Editable SVG versions of the figures are in the same folder.

Build with Tectonic from the repository root:

    cd paper/revised
    tectonic -X compile -o ../../output/pdf cyclic_secret_sharing_paper_revised.tex

Alternatively, run `latexmk -pdf -interaction=nonstopmode -halt-on-error cyclic_secret_sharing_paper_revised.tex`
from `paper/revised` to build a local copy. The verification appendix lists
the Python checks for the construction and exact certificates.

The section near the end of the manuscript declares substantial AI
assistance, including mathematics and code, and distinguishes separately
implemented checks from independent human review.

## Release files

Each public release consists of exactly two files, uploaded unchanged to
every repository that hosts it:

1. the paper, `output/pdf/cyclic_secret_sharing_paper_revised.pdf`;
2. a source archive of the repository at the release commit.

Build the source archive from a clean checkout of the release commit:

    git archive --format=zip --prefix=cyclic-secret-sharing/ -o output/release/cyclic_secret_sharing_source.zip HEAD

The archive follows `.gitattributes`, which leaves out the files of the
superseded first version of the paper. That version, a 12-page PDF built
with ReportLab, remains in the repository history.
