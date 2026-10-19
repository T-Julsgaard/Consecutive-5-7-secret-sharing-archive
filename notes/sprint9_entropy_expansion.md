# Piece 9: genuine cyclic schemes can have dimension-independent entropy mixing

20 October 2026. The main interval remains
`50/33 <= c(5,7) <= 8/5`. This is a control on a proposed proof mechanism,
not a new bound, endpoint realization, or nonlinear construction.

## 1. The qualitative premises are already satisfied at 8/5

The actual F17 construction has source dimension 43, secret dimension 5,
and seven share dimensions 8. Exact independent elimination verifies:

* all 128 coalition privacy/reconstruction equations;
* each of the seven authorized five-tuples has dimension 40, and hence
  its five participant shares are mutually independent;
* each of the fourteen maximal private five-tuples has dimension 38,
  so the full tuple is determined by it and the secret;
* every six-share tuple determines the full tuple;
* the uniform full-support private fibers have one row per secret.

These are ALL the above qualitative properties of the hypothetical
50/33 endpoint. They are not its numerical entropy coordinates: for
example this construction has full entropy `(43/5) H(S)`, whereas the
endpoint requires `(89/11) H(S)`. Its exceptional four-set dimensions
also differ. A proof using the full numerical face could still work.

Nevertheless, full authorized independence and exact reversible private
fibers alone cannot force a macroscopic approximately common label, as
the following stronger information-contraction theorem demonstrates.

## 2. Elementary information tensorization for spanning linear kernels

Let V be a finite-dimensional vector space over a finite field. Let
X be uniform on V, and let L_j be linear observations. Suppose the
kernels H_j=ker(L_j), for j in a finite set J, together span V. For any
auxiliary Z jointly distributed with X, with no deterministic-label
assumption, we have

    I(Z;X) <= sum_(j in J) I(Z;X | L_j X).                (T)

Proof. Select a basis of V from the union of bases of the H_j. Assign
each selected basis vector to one kernel containing it. Group the
assigned basis vectors into subspaces W_j. Then

    V = direct_sum_j W_j,        W_j subset H_j.

Represent uniform X uniquely as `sum_j Y_j`, where the Y_j are
independent and uniform on W_j. Empty groups may be deleted. The
independence of the Y_j and the chain rule give

    I(Z;Y_all)
      = sum_j I(Z;Y_j | Y_<j)
      <= sum_j I(Z;Y_j | Y_-j).

For clarity, the difference between the j-th right term and its left
term is `I(Y_j;Y_>j | Z,Y_<j)`, which is nonnegative; the unconditional
conditional mutual information vanishes by independence. Because
`W_j subset ker(L_j)`, the value L_j X is a deterministic function of
Y_-j. Therefore

    I(Z;Y_j | Y_-j) <= I(Z;Y_all | L_j X).

Indeed the latter is the former plus the nonnegative quantity
`I(Z;Y_-j | L_j X)`. Finally X and Y_all determine each other. This
proves (T). No assumption that the coordinate functions are independent
after conditioning on Z is used.

In particular, for every deterministic label Z=f(X),

    H(Z) <= sum_j H(Z | L_j X) <= |J| max_j H(Z | L_j X).

The theorem is an elementary independent-source information inequality,
not a new general entropy inequality or a historical-priority claim.

## 3. Exact instance with ten private bases

The private observation L_U is the original linear map to the shares
in U. Each ker(L_U) has dimension five. Their total span is dimension
43. A single deterministic gain-greedy selection gives ten bases:

    U = 47,55,59,61,87,94,110,91,93,107,

using the repository convention that U is its participant bit mask.
Their grouped basis dimensions are respectively

    5,5,5,5,5,5,5,4,3,1.

The saved JSON includes all 43 actual basis vectors, their ownership,
and the independent exact rank and kernel checks. No claim that ten is
the smallest possible number is made, and no exhaustive subset search
was undertaken. The sufficient spanning certificate is the relevant fact.

Consequently every deterministic label on this genuine scheme obeys

    H(Z) <= sum_(selected U) H(Z|X_U)
         <= 10 max_(all private U) H(Z|X_U).               (C)

This is stronger than showing that the private-fiber graph is connected:
it excludes a sequence of labels whose conditional-entropy-to-label-
entropy ratio tends to zero.

## 4. The same constant works for arbitrarily many independent blocks

Take any B independent copies of the actual F17 scheme. Use the SAME
selected bases U to observe all B copies of the corresponding participant
coalition. Group each independent noise as `Y_j in W_j^B`. These ten
grouped noises remain independent, and all the inclusions and proof
steps above are unchanged. Thus (T) and (C) have exactly the same
constant ten for every B, every auxiliary, and every deterministic
label on the entire B-block tuple, even one that couples all blocks.

This is not a per-block statement incorrectly summed to give a constant
growing with B. Grouping the B copies before applying tensorization is
what keeps the constant fixed. Secret entropy and all alphabet sizes
can grow without limit while this strong entropy mixing persists.

## 5. Strong data processing for private heat baths

Choose J uniformly among the ten selected bases, independently of (Z,X).
Redraw X' independently of X conditional on its fixed X_U projection,
using the actual uniform scheme law, and reveal both J and X'. For a
fixed U, the Markov relation `Z -- X_U -- X'` holds, and X_U is itself
recoverable from X'. Hence

    I(Z;X' | J=U) = I(Z;X_U).

Subtract (T) from ten times I(Z;X) to obtain

    I(Z;J,X') <= (9/10) I(Z;X).                            (SDPI)

The random output without J is even less informative. If all fourteen
private bases are chosen uniformly instead, (T) for the selected subset
and nonnegativity of the other losses give the factor 13/14. These
contractions remain valid for every B-block scheme with the base choice
shared across all blocks. An iteration gives exponential information
decay under independent successive choices. No large-alphabet constants
or one-bit-cut approximation is involved.

## 6. Consequence for the proposed endpoint bottleneck strategy

The full cyclic access structure, authorized-five independence,
six-share completeness, uniform law, and reversible private fibers are
compatible with strong entropy expansion. The actual 8/5 construction
and all its tensor powers supply exact examples. Thus those qualitative
conditions alone do not force the low-expansion label needed by the
Piece 7 bridge. They cannot justify replacing the missing extraction
argument with an appeal to locality, overlapping independence, or the
number of allowed private updates.

This does NOT show that the forced numerical endpoint face is compatible
with such expansion. It does NOT eliminate an argument that uses the
specific 50/33 dimension ratios, exceptional four-set entropy, or a new
closed information inequality. The entropy mixing constant is also not
an improved lower bound: the genuine example has ratio 8/5 throughout.

The recommendation is to stop attempting a bottleneck deduction from
qualitative properties alone. A viable continuation must identify which
NUMERICAL entropy relation at the 50/33 face prevents a construction
with this kind of information contraction, or produce a different
construction/inequality mechanism. No inference about the infimum is
drawn from the finite-support normal form.

## Reproduction and scope

    python research_sprint9/expansion/check_tensorization.py

The checker imports no construction-side rank routine or previous
discovery implementation. It rebuilds the access structure and computes
all kernels and the grouped spanning basis using modular elimination.
The information theorem above is established analytically; the script
verifies its concrete linear-algebra premises, rather than claiming to
enumerate arbitrary labels or the F17^43 support. The manuscript is
unchanged. This is AI-assisted mathematical verification, not human peer
review, and historical priority has not been established.
