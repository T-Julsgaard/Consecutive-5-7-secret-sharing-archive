# Separate illustrated edition, 21 October 2026

This edition restores the introductory access-rule/dual-graph/bounds diagram
and adds a proof-strategy paragraph explaining why the Shannon relaxation
at 3/2 needs an almost-entropic extension to obtain the uniform 50/33 bound.
The paragraph distinguishes finite endpoint nonattainment from a lower
bound on the unrestricted infimum. The mathematical results are unchanged.

Output: `../../../output/pdf/cyclic_secret_sharing_paper_illustrated.pdf`.
Editable source: `latex/main.tex`. This directory contains a separate copy
of the TeX project and vector figures. The existing article, supplement,
canonical sources, build scripts and source archive are preserved.

Run from the repository root:

    python paper/versions/2026-10-21-illustrated/build.py --offline

The compiler and font requirements match the existing edition. Pass
`--tectonic /path/to/tectonic` when the compiler is not on PATH or in the
local cache. Omit `--offline` if the standard TeX resources are not cached.
Only this edition's PDF and build metadata are written by this command.

The copied supplementary source is retained for completeness; the existing
10-page supplement remains applicable. The separate verification record
documents source comparison, PDF checks and visual review. The previously
recorded 63 research checks apply to the unchanged mathematical content;
they are not claimed as rerun for this expository addition.
