# Supplied external AI review checks

These five scripts and `README.txt` were supplied by the author with the
20 October 2026 external review. The supplied README credits their preparation
to Claude (Anthropic), from the then-current manuscript PDF without access to
the research repository. We preserve that provenance as supplied; it does not
constitute independent human peer review or an exhaustive priority audit.

The six supplied files are copied byte-for-byte. `source_hashes.json` records
their SHA-256 hashes. The external review PDF is not included. No license,
permission to publish, or external endorsement is inferred by preserving this
local verification bundle. Section and equation numbers in the scripts refer
to the reviewed manuscript version and may differ from the revised paper.

## Exact checks

From the repository root:

```text
python verification/external_review_2026_10_20/run_exact.py
```

To save stdout/stderr logs and a machine-readable result record:

```text
python verification/external_review_2026_10_20/run_exact.py --output tmp/external_review_exact
```

The standard-library wrapper verifies the supplied source hashes, runs only
`verify_85.py`, `verify_covers.py` and `verify_entropy.py`, and explicitly checks
their mathematical success markers. This additional step matters because the
unmodified supplied programs often print failures without returning a nonzero
exit status. The wrapper exits nonzero if a command fails, a source hash differs,
or a required result marker is missing. The output option names a directory;
without it, the wrapper writes no files.

The exact arithmetic covers the stated finite-field constructions, fourteen
determinants, sufficient minimal-authorized/maximal-unauthorized coalition
checks, sampled endpoint points, printed rational certificate identities and
the nine-inequality identity for the finite test range `j=3,...,10`.

These checks do not prove the full endpoint-face classification, the all-size
nine-inequality theorem, the general almost-entropic extension lemma, the
method barrier, or the later finite local structural results. Their proofs and
the project's existing exact certificates remain separate evidence. The
review's reported dropped-triangle and corrupted-weight controls are absent
from this supplied script bundle and are not claimed as reproduced here.

## Optional numerical LP cross-checks

`verify_lp.py` and `verify_lp2.py` additionally require NumPy and SciPy. Run them
directly only in an environment with those dependencies already available:

```text
python verification/external_review_2026_10_20/verify_lp.py
python verification/external_review_2026_10_20/verify_lp2.py
```

They solve floating-point HiGHS models and rationalize only the scalar optimum
using `Fraction(...).limit_denominator(...)`. They do not produce or verify
exact rational primal/dual certificates, explicitly audit solver residuals,
or assert every reported comparison. Consequently their agreement is a
numerical reproduction, not an exact optimality proof. They are deliberately
excluded from `run_exact.py` and from its pass count.
