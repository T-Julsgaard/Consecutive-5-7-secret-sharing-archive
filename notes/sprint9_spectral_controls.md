# Piece 9: exact spectral control and a disconnected comparison

20 October 2026. These calculations test the proposed qualitative
mixing-versus-bottleneck mechanism on genuine schemes for the ACTUAL
cyclic (5,7) access structure. They do not change the interval
50/33 <= c(5,7) <= 8/5, and do not realize the lower endpoint.

## 1. Exact private heat-bath spectrum at 8/5

The verified F17 construction takes a uniform source v in V=F17^43,
including five secret coordinates and thirty-eight randomness coordinates.
Its full share map is injective. For each maximal private U, let L_U be
the share map and K_U its kernel, of dimension five. Redrawing the full
row conditional on X_U is exactly

    v -> v+k,    k uniform in K_U.

The new secret may differ from the old one. These are PRIVATE heat baths,
not the authorized-pair resamplings from Piece 7.

For a character chi_l(v)=exp(2*pi*i <l,v>/17), averaging over K_U
multiplies it by 1 if l annihilates K_U, and by 0 otherwise. To prove the
latter case, choose k0 in K_U with chi_l(k0)!=1 and translate the sum by
k0; the sum equals chi_l(k0) times itself, hence is zero. The characters
form an orthogonal basis, so the uniform mixture P of the fourteen updates
has eigenvalue

    lambda(l) = #{U: l annihilates K_U}/14.

No numerical eigenvalue computation or enumeration of 17^43 states is
needed. A nonzero l annihilates a collection of kernels exactly when
their span is a proper subspace of V.

The exact modular certificate checks that every thirteen-kernel collection
spans V. It also provides a nonzero character annihilating twelve kernels,
whose span has rank 42. These facts prove

    largest nonconstant eigenvalue = 12/14 = 6/7,
    spectral gap = 1/7.

Every larger collection contains a thirteen-kernel collection, so none
has a nonconstant invariant. The explicit character realizes the lower
spectral bound. All fourteen together span V, so the chain is connected.

The same gap holds for every positive tensor power when the chosen U is
shared across blocks. A block character tuple is preserved only by the
bases preserving every component character. If at least one component
is nonzero, no more than twelve bases can preserve it. Conversely the
one-block extremal character, with zero characters elsewhere, attains
twelve. This is a dimension-independent proof, not extrapolation from
small tensor tests.

The spectral assertion concerns L2 contraction. It is separate from the
stronger-purpose arbitrary-auxiliary information contraction derived in
`sprint9_entropy_expansion.md`: choosing ten certified bases contracts
mutual information by a factor at most 9/10. Those are different
quantities and different update mixtures. Neither implies a stronger
unrestricted lower bound.

Reproduce with the standard library:

    python research_sprint9/spectral/check_private_spectrum.py

The checker independently implements modular elimination, constructs every
private kernel, checks its equations, verifies the thirteen-base ranks,
and supplies the extremal character. The run takes less than one second;
an explicit 30-second guard bounds any unexpected rank enumeration.

## 2. The same qualitative properties also permit exact nonmixing

The opposite qualitative geometry is possible as well. Independently
append to each participant i one value of a random polynomial

    W(t)=w0+w1*t+...+w4*t^4 over F17,

evaluated at i+1 for i=0,...,6, with all five coefficients independent
uniform and independent of the original scheme. Keep the original
five-dimensional secret. The resulting share dimensions are nine and
the full source dimension is forty-eight, giving ratio 9/5.

Every five evaluation points determine all five polynomial coefficients:
the Vandermonde determinant is a product of nonzero differences in F17.
The added noise therefore has five independent outputs on any five-set.
Consequently:

* authorized five-tuples remain full independent products;
* every private five-tuple together with the secret still determines the
  entire full row;
* every six-share tuple still determines the full row;
* privacy and reconstruction for all 128 coalitions remain perfect.

Yet EVERY maximal private coalition knows W completely. Every private
heat bath preserves all five coefficients, so their common label has
entropy 5 log2(17). There are exactly 17^5 private-chain components, each
isomorphic to the original connected chain. In source coordinates, each
new private kernel is K_U x {0}; their span has dimension 43 rather than
48. Thus the qualitative properties allow both fixed-rate mixing at
8/5 and a nonconstant exact invariant at 9/5.

This padded control is not competitive and is not advertised as a new
construction. It demonstrates why the stated qualitative assumptions
do not determine the chain geometry. It also does not violate the
stability bridge: its excess above 50/33 is positive.

Reproduce all coalition and Vandermonde rank checks:

    python research_sprint9/spectral/check_mds_padding.py

## 3. Exact numerical information that a successful argument must retain

The genuine fast-mixing example is not a witness for the endpoint face.
For example, normalize secret entropy to one:

| Quantity | Forced 50/33 face | Actual 8/5 F17 scheme |
|---|---:|---:|
| singleton entropy | 50/33 | 8/5 |
| exceptional four-set entropy | 192/33 | 31/5 |
| exceptional four-set total correlation | 8/33 | 1/5 |
| full joint entropy | 89/11 | 43/5 |

The established source tuples give another useful diagnostic. Put
E={1,2,4}, B=E+{0}, C=E+{5}, A=E+{6}, M=B union C, and define

    D=I(A;B|C)+I(A;C|B),
    J=I(B;C|E),
    r=I(A;M|E).

The forced face has

    D=2/33, J=16/33, r=9/33,
    J/D=8, r/D=9/2.

Both verified 8/5 constructions (F17 and F101), and the reproduced
13/8 construction, have J/D=r/D=1 after dihedral entropy averaging.
The exact checker computes these values from the actual matrices and
the independently proved face. These are comparison data, not a
universal inequality, evidence of a new optimum, or a classification
of nonlinear schemes.

This identifies a concrete quantitative issue that the qualitative
geometry argument was omitting: conditional correlation is much larger
relative to the double-Markov defect at the forced endpoint. A viable
next argument could investigate a robust, genuinely necessary relation
between these quantities using the full cyclic constraints. No bound
such as r<=D or J<=D is asserted from the known examples. Any proposed
relation needs counterexample tests and a proof valid on the required
closed almost-entropic domain, rather than a finite-only common-function
argument or an illicit use of linear rank.

Reproduce:

    python research_sprint9/spectral/check_numerical_face.py

No claim of historical priority is made for tensorization, Fourier
diagonalization of additive walks, polynomial noise, or these specialized
deductions. The result of this piece is a precise proof-method limitation
and a sharper unresolved target, not a resolution of c(5,7).
