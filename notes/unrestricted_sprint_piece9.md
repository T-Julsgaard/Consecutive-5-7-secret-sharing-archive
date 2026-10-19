# Focused piece 9: a rigorous limit of the qualitative bottleneck route

20 October 2026, Europe/Copenhagen. **No stronger bound or better nonlinear
construction was established.** The unrestricted problem remains

    50/33 <= c(5,7) <= 8/5.

This piece tested the recommended global mixing-versus-bottleneck direction.
Its main outcome is a genuine-scheme obstruction to deriving a bottleneck
from the qualitative cyclic conditions alone. A successful continuation must
use the forced endpoint's numerical entropy relations; the geometric
conditions that motivated the route are insufficient by themselves.

The manuscript, PDFs and stable branch at 8871149 remain unchanged. No new
LP, large search, paid compute, remote compute or publication was used.

## 1. A real cyclic scheme satisfies the qualitative premises and mixes

The verified F17 construction at 8/5 already has all of the following:

* the actual cyclic privacy and reconstruction rules, on all 128 coalitions;
* every minimal authorized five-share tuple is a full independent product;
* every maximal private five-tuple plus the secret determines the full row;
* every six-share tuple determines the full row;
* a uniform full support and globally compatible genuine decoder functions.

These are the qualitative conditions used in the proposed bottleneck
argument. They are not the full NUMERICAL endpoint face. The construction
has source dimension 43, secret dimension 5, share dimension 8, authorized
five-set rank 40, private five-set rank 38, and six/full rank 43.

We prove, for ten explicitly certified private bases U and ANY auxiliary Z,

    I(Z;X) <= sum_U I(Z;X | X_U).                       (T)

Consequently, every deterministic label on the full share row satisfies

    H(Z) <= 10 max_U H(Z | X_U).                        (C)

The SAME bound holds for every positive tensor power, including arbitrary
labels coupling all blocks. It is not merely a test on linear labels,
literal entropy-coordinate aggregates, or binary cuts. It rules out
deriving vanishing conditional-to-label entropy from these qualitative
premises alone, even with macroscopic labels and growing secrets.

The proof selects a direct-sum decomposition of the uniform source into
independent blocks, each lying in a selected private kernel. That private
observation ignores its assigned block. Independent-source information
tensorization and the chain rule give (T). The certified ten group
dimensions are 5,5,5,5,5,5,5,4,3,1, totaling 43. Grouping all tensor copies
of each source block BEFORE applying the proof keeps the constant ten.

The derivation and a completely separate modular implementation are in
`sprint9_entropy_expansion.md` and `sprint9_mixing_geometry.md`. The latter
also independently audits the general auxiliary-information argument and
checks all 256 Boolean functions on three independent bits as a sign control.
No claim that ten is optimal is needed or made.

## 2. Information contraction, not just absence of exact components

For one selected private U, redraw X' from the conditional law of X given
X_U. The retained tuple is recoverable from X', and X' is independent of Z
given that tuple, so

    I(Z;X') = I(Z;X_U).

Choose U uniformly among the ten bases, independently, and reveal the
chosen index J. Averaging and applying (T) proves

    I(Z;J,X') <= (9/10) I(Z;X).

This is valid for arbitrary Z attached to the stationary uniform law,
and for all tensor powers even when the SAME U is applied across all
blocks. Choosing uniformly among all fourteen private bases gives the
weaker but sufficient factor 13/14. Successive independent updates give
exponential decay of auxiliary information.

This is NOT an assertion that worst-case total-variation mixing time is
bounded independently of support size. It is a specific uniform
information-contraction statement. It is stronger than the connectivity
condition that was previously known.

An independent exact Fourier calculation supplies a complementary result
for the uniform fourteen-base mixture. Private updates are additive walks
on F17^43. A character is preserved by exactly those private kernels it
annihilates. Every thirteen-kernel collection spans the source, whereas a
twelve-kernel collection has rank 42 and an explicit nonzero annihilator.
Therefore the largest nonconstant eigenvalue is 6/7 and the spectral gap
is exactly 1/7. The same gap holds for every tensor power with shared base
choice. This spectral claim and the information bound concern different
quantities and update mixtures; their constants must not be conflated.

## 3. The same qualitative conditions also allow exact nonmixing

Append independent degree-four polynomial noise over F17, giving each
participant one evaluation at a distinct nonzero point. Every five-set
determines the five coefficients by a Vandermonde inverse. Authorized-five
independence, private reversibility, six-share completeness and perfect
cyclic access all remain valid. The ratio becomes 9/5, so this is only a
proof-method control and not a competitive construction.

Every private coalition now knows the polynomial completely. Private
updates preserve those five independent coefficients, and the chain has
exactly 17^5 components. Thus the qualitative conditions permit both
uniform information contraction at 8/5 and exact invariants at 9/5.
They do not determine the global update geometry.

The polynomial control and exact spectral proof are in
`sprint9_spectral_controls.md`, with an independent review in
`sprint9_spectral_review.md`. All new concrete checks use exact modular
arithmetic on the actual scheme matrices. No enormous state space is
enumerated, and all local runs take less than a second each.

## 4. What this does and does not rule out

The expanding construction is NOT close to 50/33 in normalized entropy:
its average excess is

    delta/H(S) = 8/5 - 50/33 = 14/165 > 0.

Therefore it does not refute a theorem whose error depends quantitatively
on that excess, nor show the full endpoint face is entropic or realizable.
It excludes an argument that omits the numerical entropy conditions and
tries to extract a vanishing-leakage macroscopic label from the qualitative
conditions alone. The new theorem is a method limitation, not a lower bound
for arbitrary schemes or an extension of linear optimality to nonlinear ones.

The actual and endpoint profiles differ in exactly the sort of numerical
relation an improved argument must retain. For the established source
tuples E22, A86, B23, C54, M55, put

    D=I(A;B|C)+I(A;C|B), J=I(B;C|E), r=I(A;M|E).

| Diagnostic, normalized H(S)=1 | Forced endpoint | Actual F17 optimum |
|---|---:|---:|
| exceptional four-set total correlation | 8/33 | 1/5 |
| D | 2/33 | 2/5 |
| J | 16/33 | 2/5 |
| r | 9/33 | 2/5 |
| J/D | 8 | 1 |
| r/D | 9/2 | 1 |

Both the independent F101 construction and the earlier 13/8 construction
also have J/D=r/D=1 after dihedral averaging. These are exactly checked
comparison data. They do not prove any universal inequality such as r<=D
or J<=D, and cannot establish an unrestricted optimum by themselves.

## 5. Research decision

The qualitative bottleneck approach has reached a demonstrated limitation.
Further arguments from locality, authorized independence or private
reversibility alone should stop. The current bridge is still valid, and
the full numerical endpoint could still force a bottleneck or contradict
a different closed information inequality; neither claim is proved.

The next useful lower-bound direction is a QUANTITATIVE constraint on the
large conditional correlations relative to the small double-Markov defect
at the forced face, using all cyclic participants. Any candidate must be
tested against actual constructions and probability controls, and proved
on the required closed almost-entropic domain or with alphabet-independent
error terms. Merely applying a linear rank inequality would not suffice.
This narrows the missing mathematical statement without assuming it true.

In parallel, genuine nonlinear designs remain allowed and could evade
linear tensorization. The present examples neither suggest nor exclude
such a construction below 8/5. If no justified quantitative mechanism
emerges, a new construction idea is preferable to repeating generic
mixing calculations or enlarging already feasible copy relaxations.

This bounded piece stops at a local checkpoint. The manuscript is preserved,
the heartbeat remains paused between user-directed pieces, and nothing is
pushed or published. The problem is not marked solved.

## Reproduction

```
python research_sprint9/expansion/check_tensorization.py
python research_sprint9/geometry/check_entropy_expansion.py
python research_sprint9/spectral/check_private_spectrum.py
python research_sprint9/spectral/check_mds_padding.py
python research_sprint9/spectral/check_numerical_face.py
```

The entropy tensorization theorem is proved analytically for arbitrary
labels and auxiliaries. Scripts verify the exact finite-field premises
and small controls, not all possible functions on 17^43 rows. Standard
tensorization and finite-group Fourier analysis are prior methods; no
historical novelty claim is made for them. Independent checks here are
separate AI-assisted implementations and reviews, not human peer review.
