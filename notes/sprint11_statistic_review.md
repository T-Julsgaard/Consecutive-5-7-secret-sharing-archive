# Independent review of the sufficient-statistic obstruction

The root's universal inequality is correct. Its eight-term certificate
has been independently rebuilt using signed entropy coefficients indexed
by symbolic frozensets, without importing the root coefficient code.
Every one of the 63 possible nonempty coordinates agrees; the same identity
is verified after adding an arbitrary common conditioner E, in 127 possible
coordinates. The independently obtained coefficients also match the root's
saved JSON, and an altered coefficient is rejected.

The identity expresses

    H(A)-H(S)+H(S|A,T)+I(S;T,W)+I(U;V|A)+H(A|U)
      -I(U;V)+I(U;V|W)

as a sum of the eight nonnegative Shannon terms listed in
`sprint11_sufficient_statistic.md`. This is a universal Shannon inequality,
not a numerically sampled inequality or a finite-support inference.
It remains valid on the almost-entropic closure by continuity.

## Adversarial review of the application

For the old core U=(a,i), T=(c,k), S=a+c, the tuple A of all a coordinates
is a deterministic U-statistic. It has exactly the secret entropy and
decodes S with T. Conditional on A, the i tags in U are independent of V,
including in the full independent product. These are genuine distributional
properties, not consequences inferred merely from a profile's rank analogy.

For ANY admissible W, possibly jointly coupling all blocks, TW privacy and
decoding from A,T imply

    H(S)=H(S|TW) <= H(A|TW) <= H(A)=H(S).

The first inequality uses H(S|A,T)=0 and remains valid when W is coupled
to all blocks or contains extra randomness. Thus I(A;TW)=0. The chain-rule
identity for interaction information, using A=f(U), then proves
I(U;V)-I(U;V|W)<=0. No independent factorization of W or its color classes
has been assumed.

Private-pair completion and privacy give H(UW)=H(VW)=H(UV)=H(full)-H(S),
and UVW recovers the full tuple. Under these additional premises, the
interaction-information inequality becomes

    H(W)+H(U)+H(V)+H(S) <= 2H(UV).

For the 16+1 old core this gives H(W)<=35. In particular every jointly
coupled W attaining the desired 42 bits is excluded. The explicit
completion with 34 W bits establishes existence below the upper bound,
but we have neither attained 35 nor established the sharp completion
optimum in the mixed product.

For pure m=4 products an independent palette argument is even direct:
the product UV graph is connected, its degree equals its secret alphabet
size, and a color fiber must include every neighbor of any included vertex.
The whole U,V palettes are forced, giving H(W)=2a for a blocks. This exact
argument does not extend automatically after a binary block doubles graph
degree relative to secret size; the sufficient-statistic lemma covers that
mixed old core without making this invalid extension.

## Why this does not prove the unrestricted bound

Existence of such a secret-length sufficient decoding statistic has NOT
been proved for arbitrary nonlinear schemes. Indeed the independently
constructed alternative core has distinct U-decoder rows for all eight
values of its m=4 share; any deterministic statistic that decodes S with
T must retain three bits rather than the two-bit secret entropy. The
corresponding product statistic has 49 rather than 33 bits. This defeats
the inference from the three-share numerical profile to a short decoder
statistic. The root universal inequality remains correct, but its budget
need not vanish on every possible core.

The same explicit W formula also completes this alternative elementary
core:

    U=(S-c-i*k mod4,i), V=(S-c-(2+j)*k mod4,j), T=(c,k),
    W=S+(i xor k)+2*(j xor k) mod4.

Here UV knows k because U_first-V_first=(2+j-i)*k with a nonzero coefficient
modulo four. The same conditional bijections as in the old core verify all
private-pair completions and privacy, and UVW decodes S. A separate finite
enumeration in `check_W_completion.py` checks all 32 entropy coordinates and
all local access requirements. Its profile equals the old elementary
completion's profile. This is a local control, not a cyclic construction,
and does not decide arbitrary mixed-product W couplings for the new core.

Reproduce:

    python research_sprint11/completion/check_statistic_identity_review.py
    python research_sprint11/completion/check_W_completion.py

No new universal bound, no global optimum claim, and no human peer-review
claim is made by this independent AI-assisted audit.
