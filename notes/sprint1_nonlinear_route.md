# First sprint: nonlinear construction route and the fixed-encoder bottleneck

Date: 19 October 2026. Status: exact restricted-method obstruction, not a new
unrestricted lower bound. The interval remains `50/33 <= c(5,7) <= 8/5`.
This is research triage: it eliminates two broad proposed modifications of
our existing construction, including arbitrary block length. No historical
priority is claimed, and it is not proposed as a major new paper theorem.

## Concrete route examined

Could the existing F17 construction be improved by encoding many independent
copies together, then applying nonlinear local compression? Alternatively,
could one reuse its linear encoding equations but choose nonlinear,
nonuniform, or correlated randomness to shrink its support?

Both modifications fail under the explicit hypotheses below. They are
stronger than the earlier F23 single-copy *linear* compression obstruction,
but do not exclude redesigning the source and local encoders simultaneously.

## A. No nonlinear local compression, at any block length

The original encoder has a uniform source `(S,R)` in `F17^5 x F17^38` and
seven eight-dimensional share blocks `X_i = M_i(S,R)`. Fix participant i and
a minimal authorized coalition A containing i. Its forty encoding rows are
independent. The exact certificate supplies reconstruction matrices

    S = C_(i,A) X_i + sum_(j in A\{i}) C_(j,A) X_j.

For each i, stacking the five matrices `C_(i,A)` gives column rank eight.
These are equations over F17, verified from the actual matrices. Thus for
every nonzero difference d in `F17^8`, some A has `C_(i,A)d != 0`.

Take any two distinct share values x and x+d. Full row rank forty means
both tuples `(X_i=x, X_(A\i)=0)` and `(X_i=x+d, X_(A\i)=0)` occur under the
original full-support source. Their reconstructed secrets differ. Hence
any exact local encoding of X_i must give them distinct output values:
otherwise A would see the same encoded shares with two different secrets.
Every pair of local input values is therefore confusable, and a local
encoding must be injective.

For n copies, take any nonzero block difference `(d_1,...,d_n)` and choose
a nonzero coordinate block d_t. Some same original coalition A has
`C_(i,A)d_t != 0`. The block diagonal reconstruction map then distinguishes
the two full secret tuples. Full row rank holds independently in every
copy. Thus the confusability graph on `F17^(8n)` is complete as well:

    |output alphabet of participant i| >= 17^(8n).

This excludes arbitrary deterministic nonlinear block maps `f_i(X_i^n)`
with any finite n, even when all seven maps are chosen jointly. Privacy is
not the obstruction: exact reconstruction alone requires injectivity. It
also excludes local randomized compression with independent private coins
and zero error, since output supports of confusable inputs must be disjoint.
No side communication or change in the original source support is allowed.

An abstract proof is useful for triage: in a linear scheme, any safe merged
pair with difference d would permit a one-dimensional linear quotient by
`span(d)` at that participant. The set of forbidden differences is invariant
under nonzero scalar multiplication. For a linear scheme already attaining
a universal linear lower bound on average share dimension, that quotient
cannot exist. Our direct matrix check avoids relying on this argument or
on an entropy lower-bound certificate.

## B. Raw privacy forces the original uniform randomness

Keep exactly the same secret S, with its full alphabet `F17^5`, and the same
linear raw-share functions. Allow an arbitrary distribution `P(R|S)`. It
need not be uniform, independent of S, or a product across coordinates.
Require all original raw shares, before any compression, to form a perfect
scheme for this same secret.

For each of the fourteen maximal private coalitions U, write

    X_U = B_U S + A_U R.

Exact checks give `rank(A_U)=38` and an explicit `38 x 5` matrix T_U with

    A_U T_U = B_U.

Since A_U is injective, privacy of U is equivalent to independence of S and
`R + T_U S`. Choose one private U0 and put `Y=R+T_U0 S`. Its law is
independent of S. Privacy of every other U says that

    Y + (T_U-T_U0)S

also has a law independent of S. Comparing any two possible secret values
therefore makes the law of Y invariant under translations by the image of
`T_U-T_U0`. All secret differences occur because S has full support.
The exact certificate verifies that these images span all of `F17^38`.
Translation invariance on a finite vector space forces Y to be uniform.
Consequently every `R|S=s` is uniform on all of `F17^38`, recovering the
original source law.

The same argument works for n copies with arbitrary correlations across
the copies: the block diagonal shift images generate `F17^(38n)`. Thus
amortized source reweighting cannot lower the source support or entropy
while preserving the raw shares' perfect privacy.

## What escapes, and what this means for the next construction attempt

These two arguments must not be combined into a stronger unsupported claim.
A source restriction may destroy raw privacy, while subsequent nonlinear
local encodings restore it. The preceding source argument then has a false
premise; the local-compression argument also has a false premise because
the source no longer has full support. Simultaneous source redesign and
nonlinear local encoding remain unexcluded. Changing the secret alphabet
or its interpretation, using nonlocal new encoders, or constructing an
entirely different nonlinear support also remains unexcluded.

The decisive construction question is therefore a new joint support with
its own reconstruction and balancing constraints, rather than compression
of the fixed uniform code. This sprint produced no candidate satisfying all
128 coalitions below 8/5. It supplies no evidence that the unrestricted
optimum equals 8/5, and no improved numeric bound.

## Reproduction and independent verification

Discovery writes explicit reconstruction matrices and secret-shift matrices:

    python research_sprint1/nonlinear/fixed_encoder.py

The separate checker imports no discovery code. It reconstructs the seven
minimal authorized and fourteen maximal private coalitions, checks all 35
matrix reconstruction identities, all local stacked ranks, all 14 shift
identities and injectivity ranks, and the translation span rank:

    python research_sprint1/nonlinear/check_fixed_encoder.py

Output: `verified=true`, `local_complete_graphs=7`,
`reconstruction_equations=35`, `source_equations=14`,
`translation_rank=38`. All arithmetic is exact in the prime field F17.
The existing 128-coalition perfectness verifier remains a separate
prerequisite; this certificate does not replace it.

## C. Nonlinear secret repacking with unchanged raw shares

There is a further direct consequence of any one maximal-private rank in
the certificate. Keep the full original source support and all seven raw
share variables, but choose any new secret `T=f(S,R)` having full support
on its stated alphabet. If T is independent of even one original maximal
private tuple X_U, every value of T must occur in every nonempty X_U fiber.
The private tuple has rank38 on a43-dimensional source, so each fiber has
exactly `17^5` source points. Hence

    |alphabet(T)| <= 17^5.

No uniformity assumption on T is needed for this support-count argument.
The block version is `|alphabet(T)| <= 17^(5n)`. Therefore retaining the raw
eight-dimensional share alphabets while replacing only the interpretation
of the secret by a nonlinear function cannot improve8/5 either. Any claimed
new secret must also be reconstructible, but that extra condition is not
needed for the obstruction.

This does not cover jointly compressing shares and changing the secret:
the compressed private tuples may have larger source fibers. As in A and B,
that simultaneous redesign is a separate mathematical problem.
