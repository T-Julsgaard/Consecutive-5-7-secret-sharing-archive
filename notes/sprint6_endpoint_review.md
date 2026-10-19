# Sprint 6: adversarial endpoint-structure review

Independent analytical review of `sprint6_trade_structure.md`,
`sprint2_face_theory.md`, and `universal_gap.md`. This checks the proposed
finite-distribution consequence of the established entropy face. It does
not independently re-prove the auxiliary extension theorem underlying
50/33, assert priority, or supply a new construction.

## Verdict and exact assumptions

The uniform-support conclusion is valid for a finite perfect scheme with
**a uniform secret**, attaining maximum share-entropy ratio 50/33, provided
the previously proved endpoint-face and universal-bound premises hold.
The same conclusion therefore applies to exact alphabet-ratio attainment.
No symmetry of the original probability distribution is needed.

The uniform-secret hypothesis matters. In a binary two-out-of-two one-time
pad let S have probabilities p and 1-p, let R be independent and uniform,
and use shares R and R xor S. Privacy and reversible private fibers hold,
and the full positive-support fiber graph is connected. Its row weights
are p/2 and (1-p)/2. Thus the general fiber lemma without uniform S would
be false. This does not refute the stated uniform-secret endpoint theorem.

## Detailed unsymmetrized argument

Write a=50/33 and b=267/33. Concatenate independent copies over the 14
dihedral participant permutations. Normalized singleton entropy becomes
the original average, and normalized full entropy remains the original
full entropy. Applying the universal bound gives

    sum_i H(X_i) >= 7 a H(S).

If every singleton ratio is at most a, each must equal a and equality holds
in this sum. The symmetrized endpoint's unique original profile forces
H(X)=b H(S). Its private-set determinism is

    H(X | S,X_U)=0

for every maximal private U of the original scheme: the symmetrized
quantity is an average of nonnegative original conditional entropies and
has value zero. This deduction must be made before the finite support
argument; an unsymmetrized entropy vector itself need not have all the
orbit-coordinate values of the symmetrized vector.

Given this determinism and uniform S, each positive private U fiber has
one equally weighted row of every secret. Its rows belong to one support
component. Hence Z, the component label, is a deterministic function of
each maximal private U, and S is independent of Z. Conditional on any
positive component, all original privacy and recovery conditions hold:
privacy follows by conditioning the independence of S and (X_U,Z) for
an enclosing maximal private U. Uniformity of S is retained.

Apply the sum bound within every component and average. It gives

    sum_i H(X_i|Z) >= 7 a H(S) = sum_i H(X_i).

Conditioning cannot increase each H(X_i), so each difference is zero and
every component attains equality in the sum. A component may initially
have unequal singleton entropies; that is harmless. Its dihedral
concatenation has singleton ratio exactly a, so the unique symmetric
endpoint profile forces H(X|Z=z)=b H(S). The original joint entropy is
also b H(S); because Z is a function of X, H(Z)=0. There is therefore only
one positive component. The full share tuple and every maximal private
projection are uniform.

This also avoids an invalid inference that componentwise *maximum*
share entropy was bounded by a. Only the component sum equality and its
dihedral symmetrization are needed.

## Arithmetic under alphabet-ratio attainment

Let the secret alphabet have m elements and each positive share alphabet
have q_i elements. If the maximum log-alphabet ratio equals a, then

    H(X_i) <= log(q_i) <= a log(m).

The sum bound forces equality for each i. Thus all singleton laws are
uniform, all q_i=m^(50/33), and the uniform private and joint support
sizes are respectively D=m^(234/33) and N=m^(267/33). Prime valuations
and gcd(50,33)=1 force

    m=t^33, q_i=t^50, D=t^234, N=t^267

for an integer t. Unused nominal alphabet symbols must be removed, or
the statement must explicitly refer to positive support alphabets.
For entropy-ratio attainment alone, singleton uniformity is unproved;
only joint/private uniformity gives the weaker m=t^11 restriction.

## Exact and approximate scope

These are necessary conditions for exact finite attainment, not an
endpoint contradiction or an improved bound on the infimum. Finite
supports may grow, and exact component graphs need not have stable
behavior under small conditional-entropy errors. No Fano argument or
fixed-alphabet continuity theorem supplies the required uniform estimate.

One valid limited quantitative statement is available if exact reversible
private fibers are retained while the maximum ratio is at most a+epsilon.
The same component conditioning argument gives

    sum_i I(X_i;Z) <= 7 epsilon H(S).

This is a bound on singleton/component information only. It does not
bound H(Z), prove approximate uniformity of the full law, or apply when
the reversible-fiber premise is merely approximate. A further uniform
joint-entropy estimate would be needed for stronger conclusions.

## Remaining mathematical bottleneck

A global contradiction for the finite colored-matchings support would be
interesting but would still only exclude finite endpoint attainment.
Closing the infimum requires a robust universal inequality or a mechanism
excluding all approaching sequences. The new support characterization
provides a concrete compatibility target and establishes neither one.
