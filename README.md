# Cyclic-consecutive secret sharing: c(5,7)

Participants are the residues 0,...,6 modulo 7. A set is authorized exactly when
it contains five cyclically consecutive participants. Equivalently the minimal
authorized masks are the complements of adjacent pairs. The objective is the
infimum, over finite perfect schemes, of max_i log|share alphabet_i|/log|secret alphabet|.

Research started 2026-10-19, Europe/Copenhagen. See REPORT.md for the current
verified status, SOURCES.md for prior art, and RESEARCH_LOG.md for attempts.
No remote publication is authorized.

## Reproduction

Run from this directory with Python 3.12 (core checks require only the standard
library; entropy search uses NumPy). Commands below use `python` as an alias for
the interpreter. On this host the available interpreter is
`C:\Users\thoma\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe`.

```
python -m unittest discover -s tests -v
python graph/multipartite.py
python graph/generate_baseline.py
python make_dual.py
python verify_scheme.py graph/baseline_graph_13_8.json constructions/cyclic_5_7_13_8.json --output certificates/baseline_verification.json
python entropy/shannon.py
python entropy/check_certificate.py
python entropy/check_extensions.py
python entropy/check_extensions.py --ci entropy/graph_ci_certificate.json
python entropy/check_ak.py entropy/ak_disjoint_uniform.json
python graph/verify_ideal_barrier.py
python graph/verify_piece_search.py
python graph/baseline_rigidity.py
python copy_extensions/check.py copy_extensions/fixed_point_results.json
```

The construction generator and verifier use independent implementations of
finite-field linear algebra. The checker tests every coalition, including the
empty set. Small exhaustive distribution tests and intentionally invalid
schemes test the checker. All matrices use columns `(S_0,...,S_{d-1},R_0,...,R_{r-1})`.
The coordinates of S and R are mutually independent and uniform in the stated
prime field. JSON records every participant matrix and the authorized masks.

For each coalition A the checker computes
`rank(M_A) - rank(M_A,randomness)`: it must equal d for authorized sets and 0
for unauthorized sets. Partial leakage is rejected.

## Distinctions

The unrestricted finite-alphabet optimum is c(5,7). Linear complexity, Shannon
relaxations, and restricted decomposition optima are different quantities.
In particular linear duality does not justify transferring unrestricted lower
bounds between an access structure and its dual. Feasible polymatroids are
not asserted to be entropic or realizable schemes.

All certificate checks above require only the standard library. Re-running the
large four-variable integer scan requires NumPy:
`python entropy/conditioned_overlap_scan.py`. Copy-search generation also needs
SciPy in `.deps`: `python -m pip install --target .deps numpy scipy`, then
`python copy_extensions/search.py --seconds 180 --certify --fix-t 23/4 --output copy_extensions/fixed_point_results.json`.
The saved witnesses verify without an LP solver. Additional experiment commands
are in notes/entropy.md and notes/graph.md; the full objective is OBJECTIVE.md.


Check the final equality certificate with `python graph/optimal_cover_rigidity.py`.

The resumed baseline compression theorem is checked with
`python baseline_round2/check_joint_compression.py`; its proof is
notes/baseline_round2.md.
