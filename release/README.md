# Consecutive-5-7-secret-sharing

Secret sharing for consecutive participants on a circle: [the paper](src/paper/julsgaard-cyclic57.pdf)
*Cyclic secret sharing: entropy bounds and exact optima*, with its LaTeX
source and exact verification.

It answers the question Herranz and Sáez ask in
[(k,n)-Consecutive access structures](https://doi.org/10.1007/s10623-025-01651-7)
(Designs, Codes and Cryptography, 2025): a circle can cost more than a line.
Every perfect scheme in which k consecutive participants out of k+2 recover
the secret, k ≥ 5, has average share size at least 50/33 times the secret,
while the line needs only 3/2. For five consecutive participants out of seven,
an explicit linear scheme with information ratio 8/5 improves their 13/8 and
is optimal among linear schemes, so 50/33 ≤ c(5,7) ≤ 8/5. The paper also
determines c(5,8) = c(6,9) = c(6,10) = 7/4 and c(7,11) = c(8,13) = 2.
Whether c(5,7) is strictly above 50/33 remains open.

The repository contains two directories: `src/paper/` is the paper and its
LaTeX source, while `src/verification/` holds the schemes, certificates and
exact checks the paper relies on. The paper and this repository are archived
on Figshare as [doi:10.6084/m9.figshare.35151964](https://doi.org/10.6084/m9.figshare.35151964).
Version 2.0 adds the 50/33 lower bound and the neighbouring exact values,
which first appeared in the author's manuscript of 21 October 2026; that
manuscript and its supplement are archived unchanged in the same Figshare
record. Version 1.1 contained the 8/5 scheme and the finite nonattainment
argument at 3/2. The complete research history behind the paper, with the
evidence for the October dates, is public in the archive repository
[Consecutive-5-7-secret-sharing-archive](https://github.com/T-Julsgaard/Consecutive-5-7-secret-sharing-archive).

To run the checks with Python 3.12, using only the standard library:

```
cd src/verification
python -m unittest discover -s tests
python constructions/component_lift.py --field 17
python verify_scheme.py constructions/component_lift_F17.json constructions/cyclic_5_7_8_5.json
python lower_bound/check_extensions.py --ci lower_bound/graph_ci_certificate.json
python lower_bound/check_extensions.py --ci lower_bound/original_ci_8_5.json
python lower_bound_50_33/check_six_minor.py
python lower_bound_50_33/check_embedding.py
python lower_bound_50_33/check_direct_seven.py lower_bound_50_33/direct_seven_certificate.json
python exact_values/check_shannon_family.py
python exact_values/check_diagonal.py
python exact_values/check_ladder_identity.py
python exact_values/check_three_gap_transfer.py
python exact_values/ladder_cover.py
python exact_values/nine_vertex_cover.py
python exact_values/circulant_c4.py
python verify_scheme.py constructions/cyclic_5_8_7_4.json constructions/cyclic_6_9_7_4.json constructions/cyclic_6_10_7_4.json constructions/cyclic_7_11_2.json constructions/cyclic_8_13_2.json
python nonattainment/check_face.py
python nonattainment/check_dm.py nonattainment/dm_single_farkas.json
```

Appendix A of the paper says what each command checks.

The code is under the [MIT License](LICENSE) and the paper and data under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
