# Consecutive-5-7-secret-sharing

Optimal linear secret sharing for five consecutive participants of seven on
a circle: a scheme with information ratio 8/5, improving Herranz and Sáez's
13/8, and [a proof](src/paper/julsgaard-cyclic57.pdf) that no linear scheme
does better, with exact verification.

It addresses the open problem at the end of Herranz and Sáez,
[(k,n)-Consecutive access structures](https://doi.org/10.1007/s10623-025-01651-7)
(Designs, Codes and Cryptography, 2025), who left this case between 3/2 and
13/8. Besides the matching linear bound, the paper proves that no finite
scheme reaches 3/2. Whether the infimum over all schemes is strictly above
3/2 remains open.

The repository contains two directories: `src/paper/` is the paper and its
LaTeX source, while `src/verification/` holds the scheme and the exact checks
the paper relies on. The paper and this repository at v1.1 are archived on
Figshare as [doi:10.6084/m9.figshare.35151964](https://doi.org/10.6084/m9.figshare.35151964).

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
