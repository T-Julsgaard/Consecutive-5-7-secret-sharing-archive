# Provenance of the October 2026 manuscript

Recorded 4 December 2026. This file records the evidence that the 50/33
lower bound and the neighbouring exact values existed by 20 October 2026,
22:38 UTC (21 October, 00:38 Danish time).

## GitHub's server-side push log

`github-activity-2026-12-04.json` is the unedited response of
`gh api repos/T-Julsgaard/cyclic-secret-sharing-paper/activity`, saved on
4 December 2026. The repository had that name until 4 December 2026, when it
was renamed `Consecutive-5-7-secret-sharing-archive` and made public; the
rename changed no commits or timestamps. Its timestamps are set by GitHub when a push arrives, not by
the author's computer. The relevant entries:

| GitHub time (UTC) | Event | Ref | Commit |
|---|---|---|---|
| 2026-10-19 14:06:09 | branch created | main | c4a0a03 |
| 2026-10-20 22:38:25 | branch created | research/unrestricted-optimum-sprint | 23a32c5 |
| 2026-10-29 18:20:00 | push | research/unrestricted-optimum-sprint | 6b2e31a |
| 2026-11-07 12:23:12 | push | research/unrestricted-optimum-sprint | e7d4f17 |

GitHub keeps this log only for a limited time, which is why it is saved here.
While GitHub keeps it, it can also be viewed at
https://github.com/T-Julsgaard/Consecutive-5-7-secret-sharing-archive/activity
and the October commit itself at
https://github.com/T-Julsgaard/Consecutive-5-7-secret-sharing-archive/commit/23a32c5

## The files in commit 23a32c5

Commit 23a32c5 ("Explain the six-participant obstruction in a final
illustrated edition") has tree `bb14c34894a9210c8e310a825cf1930af73ff265`.
A git commit hash fixes the exact bytes of every file in it, so the files
below provably existed on GitHub's servers at the time above.

| File in commit 23a32c5 | Printed date | SHA-256 |
|---|---|---|
| output/pdf/cyclic_secret_sharing_paper_final.pdf | 21 October 2026 | 27b81a1013543032de261134b63438863b8445f9d78c1d48b53a1da5b1e7aa77 |
| output/pdf/cyclic_secret_sharing_paper_illustrated.pdf | 21 October 2026 | 463013b5ada0f78f3ca56c489bf6af27afe40b722ea6e713af50a0d6fd6392da |
| output/pdf/cyclic_secret_sharing_paper_illustrated_email.pdf | 21 October 2026 | 5109586187630cb57996f9b9237b0fba7aebd3b44070be3165f5ea927958617c |
| output/pdf/cyclic_secret_sharing_paper_revised.pdf | 20 October 2026 | fd6bcda3b909be7f15f25090b9c86c20fc00b86747eba1e53f85aced82c13531 |
| output/pdf/cyclic_secret_sharing_supplement.pdf | 20 October 2026 | f7888510c6122ffa8ffe08fa8ed51f46c59608af1a56e5cbd7a41f71c736da23 |

All four manuscript editions contain Theorem 3.1 (the 8/5 scheme), Theorem
5.2 (the family bound 50/33) and Corollary 5.3. The supplement contains §S6.

## The archived copies

The two PDFs in `paper/october-2026/` are byte-for-byte copies of files in
commit 23a32c5:

- `julsgaard-cyclic-manuscript-2026-10-21.pdf` is the final edition,
  `output/pdf/cyclic_secret_sharing_paper_final.pdf` (SHA-256 27b81a10…
  above, 16 pages).
- `julsgaard-cyclic-supplement-2026-10-20.pdf` is
  `output/pdf/cyclic_secret_sharing_supplement.pdf` (SHA-256 f7888510…).

`latex/` and `figures/` are the final edition's sources, copied unchanged
from `paper/versions/2026-10-21-illustrated/` in the same commit; the
manuscript's entry point is `latex/main_final.tex` and the supplement's is
`latex/supplement.tex`. `FINAL_EDITION.md` and `final_build_metadata.json`
are that edition's own build notes from October.

A later "publication" edition (SHA-256
7a5d6420f1e6b2446199391be8be1d444fdf0d656ae50f35dcdc53ddba14ec46) was added
in commit 6b2e31a and is only provably on GitHub from 29 October 2026, so it
is not the copy archived here.
