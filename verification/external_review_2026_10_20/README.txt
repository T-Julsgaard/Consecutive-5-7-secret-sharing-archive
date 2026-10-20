Independent check scripts for "Cyclic secret sharing: linear optimality,
family bounds and exact cases" (Thomas Julsgaard, version of 20 October 2026).

Written on 20 October 2026 from the PDF text alone, without access to the
author's repository or code. Prepared with Claude (Anthropic).

Requirements: Python 3.12 or newer.
verify_lp.py and verify_lp2.py also need NumPy and SciPy:
    python -m pip install numpy scipy

Run each from this folder:
    python verify_85.py        Sections 3-4 scheme, Table 1, orthogonal dual
    python verify_covers.py    Section 13 constructions and their duals
    python verify_entropy.py   Lemma 3 face points, Section 7, Appendices B, C, F
    python verify_lp.py        Shannon LP values (Theorems 9 and 10)
    python verify_lp2.py       Theorem 5 and Table 2

Expected: 0 failures, "matches paper", "HOLDS" and "OK" throughout.
