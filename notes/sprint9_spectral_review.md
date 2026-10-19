# Independent review of the Piece 9 spectral and padding controls

20 October 2026, Europe/Copenhagen. Reviewed
`sprint9_spectral_controls.md`,
`research_sprint9/spectral/check_private_spectrum.py/.json`, and
`research_sprint9/spectral/check_mds_padding.py/.json`.

**Verdict:** the claimed spectral gap and disconnected comparison are
correct on their stated domains. Neither establishes consistency of the
50/33 endpoint or improves the unrestricted bound. No claim of an
approaching-50/33 family is made.

## Fourier diagonalization and exact certificate

Uniform source sampling and injectivity of the full share map identify
the sharing row with V=F17^43. Conditional resampling given X_U is uniform
translation over the observation kernel K_U. Averaging a character over
K_U is exactly its annihilator indicator. Thus all Fourier characters
are common eigenvectors of all fourteen private heat baths, and the
uniform-mixture eigenvalue is the fraction of annihilated kernels. All
eigenvalues are nonnegative, so the largest nonconstant eigenvalue also
controls absolute L2 contraction on mean-zero functions.

Using the separate modular elimination implementation from
`geometry/check_entropy_expansion.py`, I checked the exported certificate
without importing the spectral builder's linear algebra:

* All fourteen private observations have rank 38; every exported kernel
  has five independent vectors, each annihilated by the corresponding
  observation matrix. They therefore are the complete kernels.
* All fourteen choices of thirteen kernels span rank 43. Consequently a
  nonzero character can annihilate at most twelve kernels.
* The supplied character is nonzero, annihilates exactly the twelve
  claimed kernels, and their joint span has rank 42.

These checks independently certify the exact nonconstant eigenvalue 6/7
and gap 1/7. The rank search need not enumerate every twelve-subset: a
single proper span supplies the matching lower spectral bound, while
the exhaustive thirteen-subset check supplies the upper bound.

For tensor blocks updated with one common chosen private coalition, a
character tuple survives a coalition precisely when EACH block character
survives it. Any nonzero block restricts the surviving coalition set to
at most twelve; placing the extremal character in one block and zero in
the others attains twelve. The same gap follows for every positive block
count. This is not a claim of a dimension-independent bound on total
variation mixing time from an arbitrary initial state. The note correctly
distinguishes this fourteen-update L2 claim from the ten-update arbitrary
auxiliary mutual-information contraction.

## Polynomial padding

Independent degree-four polynomial evaluations at seven distinct F17
points form a rank-five MDS noise system. Each five-participant tuple
determines the five coefficients, and its five added symbols are
independent and uniform. Independence from the original source preserves
privacy and recovery, as the checker verifies for all 128 coalitions.
Authorized five-tuples remain independent full products. A private
five-tuple plus S recovers the original row and all new noise, so private
reversibility remains exact. Six-share injectivity is also retained.

Because every private coalition knows all added coefficients, each
private kernel is precisely K_U x {0}. The old private chain is connected
by its spanning certificate. Thus the new chain has exactly 17^5
components, indexed by the five added coefficients, and each component
is a copy of the old chain. Share dimension nine and secret dimension
five give the stated ratio 9/5. This is deliberately not an improved
construction, and cannot be used as an endpoint counterexample.

## Scope of the quantitative comparison

The endpoint and actual-scheme source quantities in the note must be
distinguished from a universal inequality. Substituting the displayed
endpoint entropies gives D=2/33, J=16/33, r=9/33. Substituting the actual
F17 profile gives D=J=r=2/5. These are consistent comparison data. No
statement such as r<=D or J<=D is proved by testing known constructions,
and the note explicitly declines to assert either.

The genuine 8/5 example refutes forcing a bottleneck from the qualitative
compatibility, reversibility and independence conditions alone. It does
not refute a quantitative theorem restricted to profiles near 50/33.
The padded example shows that those qualitative conditions also permit
nontrivial exact invariants at a larger ratio. Together they delimit the
operator route; they neither prove nor disprove endpoint compatibility.

No new search, manuscript edit or commit was performed in this review.
The certificate check is a separate AI-assisted implementation, not human
specialist peer review or a historical-priority audit.
