# Manuscript production

## The paper

The [PDF](julsgaard-cyclic57.pdf) is built from the
[editable manuscript](julsgaard-cyclic57.tex), which uses the sibling
style file `research-paper.sty` and the three vector PDFs in `figures/`. Editable
SVG versions of the figures are in the same folder. Build it from this folder:

    tectonic -X compile julsgaard-cyclic57.tex

Alternatively, run `latexmk -pdf -interaction=nonstopmode -halt-on-error julsgaard-cyclic57.tex`.

The verification appendix gives its commands as they run in the public
repository, from `src/verification`. In this working repository the same
checks live in their research folders; `build_release.py` lists which file
goes where.

The section near the end of the manuscript declares substantial AI
assistance, including mathematics and code, and distinguishes separately
implemented checks from independent human review.

## Release

`release/` is the public repository in waiting. It has a minimal root
(`README.md`, `.gitignore`, `LICENSE`, `CITATION.cff`) and `src/` with two
folders: `src/paper/` for the paper, its source and figures, and
`src/verification/` for the scheme, certificates and checks the paper's
appendix runs. Its `.github/` publishes the paper on GitHub Pages at
<https://t-julsgaard.github.io/Consecutive-5-7-secret-sharing/>, a page
that opens the PDF; the sources are `site/index.html` and `site/pages.yml`
here. Research notes, exploratory searches and superseded material stay
here.

After changing the paper or any of those files, refresh the folder from the
repository root and run the appendix checks inside it:

    python build_release.py
    cd release/src/verification
    python -m unittest discover -s tests

To publish, copy the contents of `release/` into a new repository.
`release/README.md` and `release/.gitignore` are written by hand; everything
else in `release/` is copied by the script, so edit the working files rather
than the copies.

## Earlier version

The superseded first version of the paper, a 12-page PDF built with
ReportLab, is kept for the record: `manuscript.md`, `manuscript.json`,
`build_paper.py`, `package_paper.py`, `MANIFEST.json`,
`production_checks.json`, `REVIEW.md` and `../output/pdf/`.
