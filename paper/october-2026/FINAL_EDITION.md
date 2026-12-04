# Final illustrated edition with Section 5 motivation

This edition retains the introductory diagram and clickable author email,
and adds approximately 280 words of explanation in Section 5:

- why one conditional six-participant access rule gives a family bound;
- why unequal nonnegative weights suffice after rotation averaging;
- how the three overlapping blocks combine pairwise privacy with full recovery;
- what the auxiliary and the quantities D, J, r and e contribute;
- how a computer-assisted LP search and exact rational cancellation supply
  the weights, including why reflection does not determine the ratio 25:8.

The theorem statements, numbered equations, bounds and certificate entries
are unchanged. The common-subtuple notation for X, Y and A replaces the
equivalent participant-tuple notation. The final certificate table uses a
separate fragment with adjusted float placement so that it appears after
the appendix heading. Earlier editions and their sources remain unchanged.

Output: `../../../output/pdf/cyclic_secret_sharing_paper_final.pdf` (16 pages).
Editable source: `latex/main_final.tex`. Build from the repository root:

    python paper/versions/2026-10-21-illustrated/build_final.py --offline

Compiler and font requirements are the same as in this directory's README.
The existing 10-page technical supplement still applies. This build does not
replace previous PDFs or the earlier comprehensive source archive.

`final_build_metadata.json` records build dependencies and the output hash.
`final_verification.json` records source comparisons, the newly stated local
coalition checks, reruns of the exact six-participant and family-embedding
checkers, automated PDF checks and the visual review of all 16 pages.
The earlier 63-command verification record is retained; only the two checks
relevant to this expository addition were rerun.
