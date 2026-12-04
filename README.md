# Cyclic secret sharing: research archive

This repository is the complete research record behind the paper
*Cyclic secret sharing: entropy bounds and exact optima*
([doi:10.6084/m9.figshare.35151964](https://doi.org/10.6084/m9.figshare.35151964)).
It keeps every search, certificate, note and draft, with the full git history,
as documentation of how and when the results were found. To read or check the
paper, start instead at the public repository
[Consecutive-5-7-secret-sharing](https://github.com/T-Julsgaard/Consecutive-5-7-secret-sharing),
which holds the paper, its certificates and the checks that reproduce them.
Until December 2026 this repository was private and named
`cyclic-secret-sharing-paper`. It was then renamed and made public, and no
history was rewritten.

**Priority record.** The 50/33 lower bound and the neighbouring exact values
first appeared in the manuscript of 21 October 2026 and the supplement of
20 October 2026. Both are in commit `23a32c5` on the branch
`research/unrestricted-optimum-sprint`, which reached GitHub on
20 October 2026 at 22:38 UTC. The evidence is in
[paper/october-2026/provenance/PROVENANCE.md](paper/october-2026/provenance/PROVENANCE.md),
with a saved copy of GitHub's server-side push log and the SHA-256 of each file.

**Layout.** The current paper is [paper/julsgaard-cyclic57.pdf](paper/julsgaard-cyclic57.pdf).
Its [LaTeX source](paper/julsgaard-cyclic57.tex) and figures are in `paper/`.
`python build_release.py` builds the files of the public repository into
[release/](release/README.md) (see [paper/README.md](paper/README.md)). The
superseded first version of the paper is in `output/pdf/` and the
`paper/manuscript.*` files. The October 2026 manuscript and supplement are kept
unchanged in [paper/october-2026/](paper/october-2026/). The full October
research record (sprint notes and exploratory searches) is on the branch
`research/unrestricted-optimum-sprint`. The files the paper needs were copied
from it to `main`, into `family_bounds/`, `constructions/`, `robust_round4/`
and `notes/`. The notes were written during the research, partly with AI
assistance, and each records its status at the time it was written. Where a
note disagrees with the paper, the paper is authoritative.

Thomas Julsgaard · ORCID [0009-0002-2074-6320](https://orcid.org/0009-0002-2074-6320)

There are seven participants 0,...,6 modulo 7. A coalition is authorized iff it
contains five cyclically consecutive participants. Equivalently its minimal
authorized coalitions are the complements of adjacent pairs. The objective
c(5,7) is the infimum of max_i log|share_i|/log|secret| over finite perfect schemes.

The verified current result is 50/33<=c(5,7)<=8/5, and linear complexity is exactly 8/5.
The 50/33 bound holds for every cyclic (k,k+j) with j>=2, k>=2j+1, so
c(k,k+2)>3/2=l(k,k+2) for k>=5 (notes/family_lower_bound.md). The paper also
proves c(5,8)=c(6,9)=c(6,10)=7/4 and c(7,11)=c(8,13)=2. The unrestricted
value of c(5,7) remains open.
The main scheme over F_17 has secret dimension 5, randomness 38, and eight field
elements per participant. REPORT.md leads with the result and its limitations;
SOURCES.md and the track notes contain proofs, prior art and unsuccessful work.
The manuscript has not yet undergone independent human peer review or
journal submission. Earlier research notes record their status at the time
they were written.

## Reproduce the main result

Python 3.12 is sufficient; these commands use only the standard library:

```
python -m unittest discover -s tests -v
python graph_round2/component_lift.py --field 17
python make_dual.py graph_round2/component_lift_F17.json --output constructions/cyclic_5_7_8_5.json
python verify_scheme.py graph_round2/component_lift_F17.json constructions/cyclic_5_7_8_5.json --output certificates/eight_fifths_F17_verification.json
python entropy/check_extensions.py --ci entropy/graph_ci_certificate.json
```

The last command verifies the matching LINEAR lower bound; it is not an
unrestricted entropy lower bound. The main JSON matrices specify every share
row, with secret columns first and randomness columns afterward. Independent
uniform field coordinates are used. The verifier checks every coalition via
rank(M_A)-rank(M_A,randomness), accepting only full recovery or zero leakage.
It imports no construction-side elimination code. The code-dual exporter takes
an explicit input/output; running it with no arguments preserves the old 13/8
baseline reproduction command.

The deterministic F_17 formula and determinant
certificate are in graph_round2/component_lift.py and its adjacent JSON files.
The original F_101 lift is independently regenerated with
`python entropy_round2/quotient_lift.py --make-scheme`.

## Additional exact checks and history

```
python entropy/check_certificate.py
python entropy/check_extensions.py
python endpoint_round3/check_face.py
python endpoint_round3/check_dm.py higher_entropy_round3/dm_single_farkas.json
python entropy/check_ak.py entropy/ak_disjoint_uniform.json
python entropy_round2/check_graph_face.py
python graph/verify_ideal_barrier.py
python graph/optimal_cover_rigidity.py
python baseline_round2/check_joint_compression.py
python copy_extensions/check.py copy_extensions/fixed_point_results.json
python graph/verify_piece_search.py
```

The previous 13/8 matrices and cover generators remain in graph/ and
constructions/cyclic_5_7_13_8.json. NumPy/SciPy are needed only for exploratory
searches and large scans, not the main construction or its exact verification.
Search scopes and commands are documented in notes/entropy.md,
notes/entropy_round2.md, notes/graph.md and notes/higher_entropy.md. The complete
original objective is preserved in OBJECTIVE.md.

The nonattainment check uses the prior Double Markov lemma, not a generic
common-information assumption. Its six exact source terms imply an impossible
sum over seven rotations. This rules out finite attainment and does not
exclude a family approaching 3/2. See notes/endpoint_nonattainment.md.

## Licence

The code is released under the [MIT License](LICENSE). The paper, its figures
and the data files (the JSON matrices, constructions and certificates) are
released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
To cite this work, see [CITATION.cff](CITATION.cff).
