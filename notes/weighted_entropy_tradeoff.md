# A weighted entropy constraint for asymmetric schemes

For every perfect scheme for cyclic(5,7), without assuming symmetry,
linearity, or a group representation,

    2 H(X_i)+H(X_(i+2))+H(X_(i+4)) >= 6 H(S).       (1)

Indices are modulo seven. The exact certificate has 53 nonnegative rational
weights on elementary Shannon inequalities. After substituting only privacy
and recovery, their sum is exactly the left side minus the right side.
There are no dropped variable coefficients or numerical tolerances.

Two separately implemented standard-library checks reconstruct this identity:

```
python robust_round6/root/check_weighted_shannon.py
python robust_round6/unreduced/review_weighted_shannon.py
```

The second implementation checks all seven rotated identities and defines
the authorized coalitions independently. The first leaves H(S) symbolic.
The raw unsymmetrized LP dual is preserved in
`robust_round6/root/alphabet__shannon_k4_6_9_8_9_8_9_9.json`.

Let M=max_j H(X_j). Equation (1) implies H(X_i)+M>=3H(S) for every i.
Consequently

    min_i H(X_i)+max_i H(X_i) >= 3 H(S).             (2)

For finite alphabets, write s for the number of secret values, q_i for the
actual share alphabet sizes, and q=max_i q_i. A perfect sharing channel may
be run with a uniform secret; entropy is then bounded by alphabet logarithms.
Thus (1) implies

    q_i^2 q_(i+2) q_(i+4) >= s^6,
    q_i q >= s^3,   for every i.                    (3)

In particular, if s=4 and all q_i<=9, every q_i must be at least eight:
7*9=63<64. This finite-alphabet restriction applies to arbitrary perfect
schemes; it does not rule out a nongroup construction with sizes eight/nine.
For full S4 powers it leaves precisely subgroup indices eight/nine, whose
special structure yields the further obstruction in
`notes/normal_S4_obstruction_round6.md`.

The symmetric specialization of (1) gives only the established 3/2 bound.
This is a newly recorded asymmetric certificate and its corollaries, not an
improvement of the unrestricted interval 50/33 to 8/5. Ordinary Shannon
machinery and the published 3/2 result are prior work. Historical priority
of this particular weighted formulation has not been established.
