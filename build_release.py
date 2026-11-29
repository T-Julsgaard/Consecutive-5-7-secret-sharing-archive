"""Copy the files needed to publish the paper into release/.

The release keeps the repository layout, so the commands in the paper's
appendix run unchanged from inside release/. Research notes, exploratory
searches and superseded material stay in the repository only.
Run from anywhere: python build_release.py
"""
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TARGET = ROOT / 'release'

# (source in the repository, path inside release/)
FILES = [
    ('output/pdf/cyclic_secret_sharing_paper_revised.pdf', 'cyclic_secret_sharing_paper.pdf'),
    ('LICENSE', 'LICENSE'),
    ('CITATION.cff', 'CITATION.cff'),
    # Paper source
    ('paper/revised/cyclic_secret_sharing_paper_revised.tex', 'paper/revised/cyclic_secret_sharing_paper_revised.tex'),
    ('paper/revised/erdos-paper.sty', 'paper/revised/erdos-paper.sty'),
    *[(f'paper/figures/{name}.{ext}', f'paper/figures/{name}.{ext}')
      for name in ('access', 'atoms', 'cycle') for ext in ('pdf', 'svg')],
    # Construction and its exact verification
    ('verify_scheme.py', 'verify_scheme.py'),
    ('linalg.py', 'linalg.py'),
    ('make_dual.py', 'make_dual.py'),
    ('tests/test_core.py', 'tests/test_core.py'),
    ('graph_round2/component_lift.py', 'graph_round2/component_lift.py'),
    ('graph_round2/component_lift_F17.json', 'graph_round2/component_lift_F17.json'),
    ('graph_round2/component_lift_F17_certificate.json', 'graph_round2/component_lift_F17_certificate.json'),
    ('constructions/cyclic_5_7_8_5.json', 'constructions/cyclic_5_7_8_5.json'),
    ('certificates/eight_fifths_F17_verification.json', 'certificates/eight_fifths_F17_verification.json'),
    # Linear lower bound 8/5
    ('entropy/check_extensions.py', 'entropy/check_extensions.py'),
    ('entropy/graph_ci_certificate.json', 'entropy/graph_ci_certificate.json'),
    # Endpoint face and finite nonattainment
    ('endpoint_round3/check_face.py', 'endpoint_round3/check_face.py'),
    ('endpoint_round3/face.json', 'endpoint_round3/face.json'),
    ('endpoint_round3/check_dm.py', 'endpoint_round3/check_dm.py'),
    ('higher_entropy_round3/dm_single_farkas.json', 'higher_entropy_round3/dm_single_farkas.json'),
]

# Kept in release/ but written by hand rather than copied.
OWN_FILES = {'README.md'}


def main():
    TARGET.mkdir(exist_ok=True)
    wanted = {dest for _, dest in FILES} | OWN_FILES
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
    print(f'{len(FILES)} files copied to {TARGET.name}/')


if __name__ == '__main__':
    main()
