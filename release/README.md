# Optimal linear sharing for five consecutive participants

Thomas Julsgaard · ORCID [0009-0002-2074-6320](https://orcid.org/0009-0002-2074-6320)

This folder holds the paper and everything needed to check its results.
[Read the paper](cyclic_secret_sharing_paper.pdf).

Seven participants sit on a circle, and a coalition can recover the secret
exactly when it contains five consecutive participants. The paper gives a
perfect linear scheme over F_17 with a five-symbol secret and eight symbols per
share. This improves the previous upper bound 13/8 to 8/5, which is optimal for
linear schemes. It also proves that no finite perfect scheme reaches ratio 3/2.
The unrestricted optimum remains open in [3/2, 8/5].

The manuscript has not yet undergone independent human peer review.

## Contents

| Path | What it is |
| --- | --- |
| `cyclic_secret_sharing_paper.pdf` | The paper |
| `paper/` | LaTeX source, style file and the three figures (PDF and editable SVG) |
| `graph_round2/component_lift.py` | Deterministic F_17 construction of the dual-graph scheme |
| `graph_round2/component_lift_F17*.json` | The dual-graph scheme and its determinant certificate |
| `make_dual.py`, `linalg.py` | Code-duality transfer to the cyclic access structure |
| `constructions/cyclic_5_7_8_5.json` | The 8/5 scheme for the cyclic structure |
| `verify_scheme.py` | Exact checker for every coalition, independent of the construction code |
| `certificates/eight_fifths_F17_verification.json` | Verification record for both schemes |
| `entropy/` | Certificate and checker for the matching linear lower bound 8/5 |
| `endpoint_round3/`, `higher_entropy_round3/` | Certificates and checkers for the Shannon face at 3/2 and finite nonattainment |
| `tests/` | Unit tests for the checker and the duality code |

Scheme files list each participant's share rows over the prime field, with
secret columns first and randomness columns after them.

## Reproduce the results

Python 3.12 or later is enough; only the standard library is used. From this
folder, run:

```
python -m unittest discover -s tests -v
python graph_round2/component_lift.py --field 17
python verify_scheme.py graph_round2/component_lift_F17.json constructions/cyclic_5_7_8_5.json
python endpoint_round3/check_face.py
python endpoint_round3/check_dm.py higher_entropy_round3/dm_single_farkas.json
python entropy/check_extensions.py --ci entropy/graph_ci_certificate.json
```

Every command prints `PASS` or a result with `"valid": true` and exits with
status 0. The appendix of the paper explains what each check establishes. To
regenerate the cyclic scheme from the dual-graph scheme, run
`python make_dual.py graph_round2/component_lift_F17.json --output constructions/cyclic_5_7_8_5.json`.
It produces the same matrices; only the stored name differs.

To rebuild the PDF with [Tectonic](https://tectonic-typesetting.github.io/):

```
cd paper/revised
tectonic -X compile cyclic_secret_sharing_paper_revised.tex
```

## Licence

The code is released under the [MIT License](LICENSE). The paper, its figures
and the data files are released under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). To cite this work,
see [CITATION.cff](CITATION.cff).
