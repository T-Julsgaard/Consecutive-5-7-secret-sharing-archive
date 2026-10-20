# Publication copy with concise AI disclosure

This copy changes only the AI-assistance paragraph. It retains the substantive
description of Codex's role and author responsibility, and removes the separate
AI-review sentence, the peer-review qualification and the internal instruction
about further review before submission. All mathematical content is unchanged.

Output: `../../../output/pdf/cyclic_secret_sharing_paper_publication.pdf`.
Editable source: `latex/main_publication.tex`. Build from the repository root:

    python paper/versions/2026-10-21-illustrated/build_publication.py --offline

The compiler and font requirements match the earlier illustrated edition.
Build metadata and layout/source checks are saved separately in
`publication_build_metadata.json` and `publication_verification.json`.
The existing main PDF and the user's local PDF cleanup are left untouched.
