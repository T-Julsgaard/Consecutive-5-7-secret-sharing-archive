# Supplied external review: verification scope

20 October 2026. The author supplied an AI-assisted review PDF and five scripts
credited in their README to Claude (Anthropic). The review says its checks were
developed from the manuscript PDF without the repository. That provenance is
reported as supplied; the work is not independent human peer review.

The scripts were read before execution. They contain computation and stdout
only, with no network requests, shell execution, deletion, or source-writing
operations. The original supplied files were not modified. Local byte-for-byte
copies and hashes are in
`verification/external_review_2026_10_20/`. The external PDF is not redistributed.

All five scripts were rerun. The three standard-library programs reproduced
the two 128-coalition checks for the 8/5 construction, fourteen reconstruction
determinants, six graph constructions and their six cyclic duals, sampled
endpoint feasibility/control values, four exact expansions of the printed
50/33 certificates, and the nine-row identity at j=3,...,10. Every reported
mathematical output matched. The wrapper `run_exact.py` explicitly validates
these outputs because the supplied scripts often print failures while returning
exit code zero.

The two optional NumPy/SciPy scripts also reproduced their numerical results:
eleven Shannon LP values, the common-information LP value 8/5 and its control
3/2, and 34 coordinate optimizations giving the seventeen stated endpoint
ranges. These programs use floating-point HiGHS and rationalize only the scalar
objective. They do not check exact primal/dual certificates or explicitly audit
solver status and residuals. Their agreement is an independent numerical
cross-check, not an exact optimality proof. The project's retained exact
certificates remain separate proof evidence.

The following limitations matter when interpreting the review:

- The reported dropped-triangle and corrupted-weight controls are not present
  in the supplied five-script bundle; this rerun does not reproduce them.
- The entropy script checks three feasible endpoint points and one deliberately
  invalid point. It does not prove the entire endpoint-face classification.
- Its Section 7 computation evaluates two Double Markov premises at one point
  and checks a mask rotation; the review describes the remaining derivation as
  checked by hand.
- Tests at j=3,...,10 do not replace the all-size symbolic cancellation proof.
- The scripts do not establish Shannon complexity 3/2 for every member of the
  (k,k+2) family. They solve only the listed finite instances.
- The external reviewer explicitly did not check Proposition 6 or the later
  Section 14/Appendix G results, and the programs do not prove the source
  extension theorem or historical novelty.

The scoped source bundle includes reproduction instructions and source hashes.
No license, external endorsement, or permission to publish is inferred from
preserving the supplied checks locally.
