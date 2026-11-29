# Consecutive-5-7-secret-sharing

This repository contains a [paper](src/paper/cyclic_secret_sharing_paper.pdf)
and exact verification for an optimal 8/5 linear secret-sharing scheme in
which any five consecutive participants of seven on a circle recover the
secret.

It addresses the open problem at the end of Herranz and Sáez,
[(k,n)-Consecutive access structures](https://doi.org/10.1007/s10623-025-01651-7)
(Designs, Codes and Cryptography, 2025). For this case they reached an upper
bound of 13/8 but could not prove a lower bound above 3/2. The paper lowers
the upper bound to 8/5, shows that no linear scheme does better, and proves
that no finite scheme reaches 3/2. Whether the optimum is strictly above 3/2
for all schemes remains open.

The repository contains three directories: `src/paper/` is the paper and its
LaTeX source, `src/verification/` holds the scheme and the exact checks the
paper relies on, and `src/research/` is the original research workspace,
including the searches that did not succeed.

To run the checks with Python 3.12:

```
cd src/verification
python -m unittest discover -s tests
python construction/component_lift.py --field 17
python verify_scheme.py construction/component_lift_F17.json construction/cyclic_5_7_8_5.json
python nonattainment/check_face.py
python nonattainment/check_dm.py nonattainment/dm_single_farkas.json
python lower_bound/check_extensions.py --ci lower_bound/graph_ci_certificate.json
```

The code is under the [MIT License](LICENSE) and the paper and data under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
