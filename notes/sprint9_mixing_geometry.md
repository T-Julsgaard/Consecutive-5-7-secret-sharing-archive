# Piece 9: qualitative cyclic structure permits strong entropy expansion

20 October 2026, Europe/Copenhagen. This is a barrier to one proposed
bottleneck argument, not a stronger lower bound or a new construction.
The unrestricted interval remains `50/33 <= c(5,7) <= 8/5`.

## 1. The exact question being tested

Piece 8 asks whether global cyclic decoding compatibility, independence of
each authorized five-tuple, and reversible private fibers force a large
approximately common label. Such a label could contradict the Piece 7
stability bridge at a hypothetical endpoint. A useful label would need
entropy proportional to the secret entropy, with much smaller conditional
entropy given EVERY maximal private coalition; a one-bit bottleneck alone
does not suffice along growing-secret sequences.

There is a decisive limitation if only those QUALITATIVE hypotheses are
used: the already verified F17 construction at 8/5 satisfies every one of
them, and admits strong entropy expansion. Its every deterministic label
obeys

    H(Z) <= 10 max_U H(Z | X_U).                         (1)

The SAME constant holds for every tensor power of that construction. This
rules out extracting a label with conditional-to-total entropy ratio
tending to zero from those qualitative hypotheses alone, including labels
whose entropy grows proportionally to the tensor-block secret entropy.
It is substantially stronger expansion than the scalar necessary endpoint
condition `H(Z) <= (620/11) max_U H(Z|X_U)` from the earlier bridge.

**Scope:** the construction does not have the endpoint's numerical entropy
profile or ratio 50/33. Therefore (1) does NOT establish consistency of the
full endpoint, and does NOT rule out deriving a bottleneck using its exact
numerical constraints or their quantitative stability versions. It also
does not imply that the ENTIRE weighted Piece 7 inequality would hold with
its actual positive excess delta artificially set to zero. The comparison
here is specifically to the scalar approximate-common-label corollary.

## 2. General kernel-decomposition entropy theorem

Let V be a finite-dimensional vector space over a finite field. Sample Y
uniformly in V and give participant i the linear observation A_i Y. Assume
the combined share map A is injective, so labels of the full tuple can be
identified with functions of Y. For each selected coalition U put

    K_U = ker(A_U).

If `sum_U K_U = V`, there is a direct-sum decomposition

    V = L_1 (+) ... (+) L_r,      L_j contained in K_(U_j),

where the U_j are distinct selected coalitions and r is at most their
number. To construct it, start with the zero subspace; successively take a
vector-space complement of the current span inside each next K_U. Retain
only nonzero increments. Every increment lies in its corresponding K_U,
and the spanning assumption makes the final sum all of V.

Write Y=Y_1+...+Y_r using this direct sum. The coordinates Y_j are mutually
independent, uniform on L_j. Since A_(U_j) annihilates L_j, X_(U_j) is a
function of all source coordinates EXCEPT Y_j. Thus, for every Z=f(Y),

    H(Z | Y_(-j)) <= H(Z | X_(U_j)).                    (2)

For any independent source coordinates, entropy tensorization gives

    H(Z) <= sum_j H(Z | Y_(-j)).                       (3)

Here is a self-contained proof: the chain rule writes H(Z), since Z is
deterministic, as `sum_j I(Z;Y_j | Y_<j)`. Independence gives

    I(Z;Y_j | Y_(-j)) - I(Z;Y_j | Y_<j)
        = I(Y_j;Y_>j | Z,Y_<j) >= 0.

The left term `I(Z;Y_j | Y_(-j))` equals `H(Z|Y_(-j))`, again because Z is
deterministic. Summing proves (3). Combining (2) and (3) yields

    H(Z) <= sum_j H(Z|X_(U_j)) <= r max_U H(Z|X_U).      (4)

This proof uses only basic entropy identities and linear-algebra
decomposition. It is not a novel-information-inequality priority claim.
It applies to arbitrary deterministic labels Z, not merely linear labels,
coordinate aggregates, or binary cuts.

### Independent adversarial review of the stronger mutual-information form

The separate entropy track proposed extending (4) to arbitrary jointly
distributed auxiliaries Z. The extension is valid; no deterministic-label
assumption should be carried into its proof. Independence of the source
blocks still gives

    I(Z;Y) <= sum_j I(Z;Y_j|Y_(-j))
            = sum_j I(Z;Y|Y_(-j)).

Because X_(U_j) is a function of Y_(-j), the chain rule gives

    I(Z;Y|X_(U_j)) = I(Z;Y_(-j)|X_(U_j))
                       + I(Z;Y|Y_(-j))
                   >= I(Z;Y|Y_(-j)).

Full-row injectivity therefore proves the stronger statement

    I(Z;X) <= sum_j I(Z;X|X_(U_j)).                    (5)

Apply a private heat bath j, using fresh randomness independent of Z once
the retained tuple X_(U_j) is fixed, and call its output X'. The retained
tuple is both a function of X' and exactly the old retained tuple.
Conditional independence consequently gives the EQUALITY

    I(Z;X') = I(Z;X_(U_j)).

Choose J independently and uniformly among the ten selected coalitions and
reveal J together with the new row. Averaging that equality and applying
(5) proves

    I(Z;J,X') <= (9/10) I(Z;X).                       (6)

This is a genuine strong contraction statement, valid for any input
auxiliary attached to the fixed stationary uniform sharing law. Its
block version uses one common chosen J for all copies, resampling the
entire corresponding private fiber. Regrouping source blocks proves (5)
anew with ten blocks, and hence proves (6) with the same 9/10 constant.
No automatic tensorization assertion about arbitrary strong-contraction
coefficients, differing per-copy update indices, or hidden indices is
needed. This chain-rule audit was performed separately from the entropy
track's derivation.

## 3. Exact application to the genuine cyclic construction

The script `research_sprint9/geometry/check_entropy_expansion.py` reads
`constructions/cyclic_5_7_8_5.json`. It imports no construction-side linear
algebra or LP builder. Its separate exact modular elimination establishes:

* The uniform source dimension is 43 over F17, with five secret symbols,
  38 random symbols, and eight symbols in each participant's share.
* The combined share map has rank 43, so the full row determines the source.
* All fourteen maximal private coalitions have observation rank 38, exactly
  five-dimensional kernels, and the SAME rank after removing secret
  coefficients. Hence every such coalition is private, and its tuple plus
  the secret determines the full row.
* All seven authorized five-tuples have rank 40, their full alphabet
  dimension. Consequently every authorized five-tuple has independent
  uniform participant coordinates.
* Every six-participant observation has rank 43 and determines the full row.
* The sum of the fourteen private kernels has rank 43. A greedy exact
  complement decomposition gives ten nonzero independent blocks, proving
  (1). The exported JSON includes every block vector and its coalition.

No optimization of the constant ten is needed for this methodological
conclusion, and no claim that ten is best is made. Checking a smaller
constant would not resolve the endpoint and is outside this piece.

As a small independent arithmetic check of (3), the script enumerates all
256 Boolean functions on three independent fair bits. For a function with
n=8 inputs, output counts c_z, and total number M of mixed two-point fibers
over the three coordinate directions, the claimed inequality is equivalent
to the integer comparison

    n^n <= 2^(2M) product_z c_z^(c_z).

Every function passes. This exhaustive control does not replace the proof;
it makes a reversed conditioning or tensorization sign detectable.

## 4. Why the bound is uniform across growing secrets

Take L independent copies of the construction, with the combined secret
having entropy `5L log(17)`. Group the L copies of each direct-sum block
into one vector Y_j^(L). These are still TEN independent source variables.
The observation of coalition U_j annihilates the entire corresponding
block in every copy. Applying precisely the same proof gives

    H(Z) <= 10 max_U H(Z | X_U^(L))

for every function of the complete L-copy sharing row, with no dependence
on L, the label alphabet, or the secret size. Thus the example addresses
macroscopic labels and not only the absence of a fixed finite common part.
It has entropy ratio 8/5 for every L, not an approaching-50/33 sequence.

## 5. What remains available and what is no longer justified

Full authorized independence, reversible private fibers, injectivity of
six-share observations, genuine shared decoders, exact privacy, and global
compatibility are simultaneously compatible with strong entropy expansion.
None of those premises alone or in this conjunction forces the bottleneck
needed by the scalar bridge. A new argument must use something absent from
this example: the endpoint's quantitative entropy profile (in particular
its smaller four/five-set and total entropies), or an additional general
information inequality that directly trades those quantities.

This directs the next analytic question toward an ENTROPY BUDGET for global
completion geometry rather than another qualitative commutation or
connectedness assertion. An alternative is a truly nonlinear compatible
construction; (1) does not constrain nonlinear endpoint data generally.
There is no endpoint impossibility, infimum improvement, or nonlinear
counterexample below 8/5 in this note.

For clarity, the quantities that differ can be displayed explicitly after
normalizing by secret entropy:

| Quantity | Hypothetical endpoint | Genuine F17 expansion control |
|---|---:|---:|
| Singleton entropy | 50/33 | 8/5 |
| Exceptional four-set entropy | 192/33 | 31/5 |
| Four-set deficit from four singleton entropies | 8/33 | 1/5 |
| Maximal private five-set entropy | 234/33 | 38/5 |
| Full entropy | 267/33 | 43/5 |

In particular, this does not refute a proposed extraction estimate with
error proportional to the endpoint excess delta: the example has
`delta/H(S)=14/165>0`. A sufficiently large error coefficient could absorb
that excess. What is ruled out is forcing vanishing conditional-to-total
label entropy from the qualitative premises alone.

Reproduce the exact certificate with the Python standard library:

    python research_sprint9/geometry/check_entropy_expansion.py

No manuscript, shared summary, commit, remote publication, or paid compute
is changed by this independent subtask. Mathematical independence here is
an AI-assisted separate implementation, not human specialist review.
