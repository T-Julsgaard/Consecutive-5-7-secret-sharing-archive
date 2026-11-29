"""Refresh release/, the public repository, from the working files.

release/ has a minimal root (README.md, .gitignore, LICENSE, CITATION.cff)
and src/ with paper/ and verification/, plus .github/ for the GitHub Pages
site that opens the paper (sources in paper/site/). Only what the paper needs to prove
its results is copied; research notes and exploratory searches stay in the
working repository. release/README.md and release/.gitignore are written by
hand and kept; every other file in release/ is replaced or removed.

Run from anywhere: python build_release.py
"""
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TARGET = ROOT / 'release'

# (path in the working repository, path inside release/)
FILES = [
    ('LICENSE', 'LICENSE'),
    ('CITATION.cff', 'CITATION.cff'),
    # Paper
    ('paper/julsgaard-cyclic57.pdf', 'src/paper/julsgaard-cyclic57.pdf'),
    ('paper/julsgaard-cyclic57.tex', 'src/paper/julsgaard-cyclic57.tex'),
    ('paper/research-paper.sty', 'src/paper/research-paper.sty'),
    *[(f'paper/figures/{name}.{ext}', f'src/paper/figures/{name}.{ext}')
      for name in ('access', 'atoms', 'cycle') for ext in ('pdf', 'svg')],
    # GitHub Pages: a page that opens the PDF, and the workflow that publishes it
    ('paper/site/index.html', '.github/pages/index.html'),
    ('paper/site/pages.yml', '.github/workflows/pages.yml'),
    # Exact checker, duality code and their tests
    ('verify_scheme.py', 'src/verification/verify_scheme.py'),
    ('linalg.py', 'src/verification/linalg.py'),
    ('make_dual.py', 'src/verification/make_dual.py'),
    ('tests/test_core.py', 'src/verification/tests/test_core.py'),
    # The 8/5 construction
    ('graph_round2/component_lift.py', 'src/verification/construction/component_lift.py'),
    ('graph_round2/component_lift_F17.json', 'src/verification/construction/component_lift_F17.json'),
    ('graph_round2/component_lift_F17_certificate.json', 'src/verification/construction/component_lift_F17_certificate.json'),
    ('constructions/cyclic_5_7_8_5.json', 'src/verification/construction/cyclic_5_7_8_5.json'),
    ('certificates/eight_fifths_F17_verification.json', 'src/verification/construction/eight_fifths_F17_verification.json'),
    # Matching linear lower bound 8/5
    ('entropy/check_extensions.py', 'src/verification/lower_bound/check_extensions.py'),
    ('entropy/graph_ci_certificate.json', 'src/verification/lower_bound/graph_ci_certificate.json'),
    # Shannon face at 3/2 and finite nonattainment
    ('endpoint_round3/check_face.py', 'src/verification/nonattainment/check_face.py'),
    ('endpoint_round3/face.json', 'src/verification/nonattainment/face.json'),
    ('endpoint_round3/check_dm.py', 'src/verification/nonattainment/check_dm.py'),
    ('higher_entropy_round3/dm_single_farkas.json', 'src/verification/nonattainment/dm_single_farkas.json'),
]

# Paths stored inside copied files that must point at the release layout.
REWRITES = {
    'src/verification/construction/cyclic_5_7_8_5.json': [
        ('"source": "constructions/graph_8_5_F17.json"',
         '"source": "construction/component_lift_F17.json"'),
    ],
}

HAND_WRITTEN = {'README.md', '.gitignore'}


def main():
    TARGET.mkdir(exist_ok=True)
    wanted = {dest for _, dest in FILES} | HAND_WRITTEN
    for path in sorted(TARGET.rglob('*'), reverse=True):
        rel = path.relative_to(TARGET).as_posix()
        if path.is_file() and rel not in wanted:
            path.unlink()
        elif path.is_dir() and not any(path.iterdir()):
            path.rmdir()
    for source, dest in FILES:
        out = TARGET / dest
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / source, out)
    for dest, pairs in REWRITES.items():
        path = TARGET / dest
        text = path.read_text(encoding='utf-8')
        for old, new in pairs:
            assert text.count(old) == 1, f'{dest}: expected one {old!r}'
            text = text.replace(old, new)
        path.write_bytes(text.encode('utf-8'))
    missing = [name for name in HAND_WRITTEN if not (TARGET / name).exists()]
    assert not missing, f'write these by hand first: {missing}'
    print(f'{len(FILES)} files copied to release/')


if __name__ == '__main__':
    main()
