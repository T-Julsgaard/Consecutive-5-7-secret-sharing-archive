# Optimal linear sharing for five consecutive participants

Seven participants sit on a circle, and a coalition can recover the secret
exactly when it contains five consecutive participants. The
[paper](src/paper/cyclic_secret_sharing_paper.pdf) gives a perfect linear scheme
with ratio 8/5, improving the previous upper bound 13/8. The ratio 8/5 is
optimal for linear schemes, and no finite perfect scheme reaches 3/2. The
unrestricted optimum remains open in [3/2, 8/5].

The repository has three folders:
`src/paper/` holds the paper, its LaTeX source and figures;
`src/verification/` holds the scheme, the certificates and the checks the
paper relies on; and `src/research/` is the full research workspace, including
searches that did not succeed.

To run the checks with Python 3.12 (standard library only):

```
cd src/verification
python -m unittest discover -s tests
python construction/component_lift.py --field 17
python verify_scheme.py construction/component_lift_F17.json construction/cyclic_5_7_8_5.json
python nonattainment/check_face.py
python nonattainment/check_dm.py nonattainment/dm_single_farkas.json
python lower_bound/check_extensions.py --ci lower_bound/graph_ci_certificate.json
```

Code: [MIT License](LICENSE). Paper, figures and data:
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The paper has not
yet been peer reviewed. To cite it, see [CITATION.cff](CITATION.cff).
