# Optimal linear sharing for five consecutive participants

This repository contains a [paper](src/paper/cyclic_secret_sharing_paper.pdf)
on secret sharing among seven participants on a circle, where any five
consecutive participants can recover the secret. It gives a linear scheme with
ratio 8/5, improving the previous bound 13/8, shows that 8/5 is optimal for
linear schemes, and proves that no finite scheme reaches 3/2.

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
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The paper has not
yet been peer reviewed.
