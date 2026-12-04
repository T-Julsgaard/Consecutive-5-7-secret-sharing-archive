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
    # The 8/5 construction and the schemes for the neighbouring exact values
    ('graph_round2/component_lift.py', 'src/verification/constructions/component_lift.py'),
    ('graph_round2/component_lift_F17.json', 'src/verification/constructions/component_lift_F17.json'),
    ('graph_round2/component_lift_F17_certificate.json', 'src/verification/constructions/component_lift_F17_certificate.json'),
    ('constructions/cyclic_5_7_8_5.json', 'src/verification/constructions/cyclic_5_7_8_5.json'),
    ('certificates/eight_fifths_F17_verification.json', 'src/verification/constructions/eight_fifths_F17_verification.json'),
    *[(f'constructions/{name}.json', f'src/verification/constructions/{name}.json')
      for name in ('cyclic_5_8_7_4', 'cyclic_6_9_7_4', 'cyclic_6_10_7_4',
                   'cyclic_6_9_2', 'cyclic_7_11_2', 'cyclic_8_13_2')],
    # Linear lower bound 8/5 and the homomorphic bound
    ('entropy/check_extensions.py', 'src/verification/lower_bound/check_extensions.py'),
    ('entropy/graph_ci_certificate.json', 'src/verification/lower_bound/graph_ci_certificate.json'),
    ('robust_round4/nonlinear/original_ci_8_5.json', 'src/verification/lower_bound/original_ci_8_5.json'),
    # Unrestricted lower bound 50/33: six-participant identity, cyclic
    # embedding, and the direct seven-participant certificate
    ('family_bounds/check_six_minor.py', 'src/verification/lower_bound_50_33/check_six_minor.py'),
    ('family_bounds/six_minor_certificate.json', 'src/verification/lower_bound_50_33/six_minor_certificate.json'),
    ('family_bounds/check_embedding.py', 'src/verification/lower_bound_50_33/check_embedding.py'),
    ('robust_round4/entropy/check_finite_k.py', 'src/verification/lower_bound_50_33/check_direct_seven.py'),
    ('robust_round4/entropy/sharpened_k_4.json', 'src/verification/lower_bound_50_33/direct_seven_certificate.json'),
    # Neighbouring Shannon bounds and exact values
    *[(f'family_bounds/{name}.py', f'src/verification/exact_values/{name}.py')
      for name in ('check_shannon_family', 'check_diagonal', 'check_ladder_identity',
                   'check_three_gap_transfer', 'ladder_cover', 'nine_vertex_cover',
                   'circulant_c4')],
    *[(f'family_bounds/shannon_certificates/{name}.json',
       f'src/verification/exact_values/shannon_certificates/{name}.json')
      for name in ('shannon_cycle_8_j3', 'shannon_cycle_9_j3', 'shannon_cycle_10_j3',
                   'shannon_cycle_11_j3', 'shannon_cycle_12_j3', 'shannon_path_10_j3')],
    *[(f'family_bounds/diagonal_certificates/{name}.json',
       f'src/verification/exact_values/diagonal_certificates/{name}.json')
      for name in ('cycle_11_j4', 'cycle_13_j5')],
    *[(f'family_bounds/ladder_certificates/{name}.json',
       f'src/verification/exact_values/ladder_certificates/{name}.json')
      for name in ('shannon_cycle_10_j4', 'short_cycle_10_j4', 'short_cycle_8_j3')],
    # Shannon face at 3/2 and finite nonattainment
    ('endpoint_round3/check_face.py', 'src/verification/nonattainment/check_face.py'),
    ('endpoint_round3/face.json', 'src/verification/nonattainment/face.json'),
    ('endpoint_round3/check_dm.py', 'src/verification/nonattainment/check_dm.py'),
    ('higher_entropy_round3/dm_single_farkas.json', 'src/verification/nonattainment/dm_single_farkas.json'),
]

# Paths stored inside copied files that must point at the release layout.
REWRITES = {
    'src/verification/constructions/cyclic_5_7_8_5.json': [
        ('"source": "constructions/graph_8_5_F17.json"',
         '"source": "constructions/component_lift_F17.json"'),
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
