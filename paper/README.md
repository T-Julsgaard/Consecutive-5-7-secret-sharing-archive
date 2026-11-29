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

The folder `release/` at the repository root holds the files to publish: the
paper, its LaTeX source and figures, the 8/5 scheme, the certificates and the
checkers that the paper's appendix runs. Research notes, exploratory searches
and superseded material are left out. After changing any of those files,
refresh the folder from the repository root with

    python build_release.py

and run the checks listed in `release/README.md` from inside `release/`.

A source archive of the whole repository can still be built from a clean
checkout of the release commit:

    git archive --format=zip --prefix=cyclic-secret-sharing/ -o output/release/cyclic_secret_sharing_source.zip HEAD

The archive follows `.gitattributes`, which leaves out the files of the
superseded first version of the paper. That version, a 12-page PDF built
with ReportLab, remains in the repository history.
