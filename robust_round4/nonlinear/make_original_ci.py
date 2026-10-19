"""Regenerate the original cyclic(5,7) common-information 8/5 certificate.

Discovery uses NumPy/SciPy. This extends the prior standard construction-side
LP; acceptance is by the separate standard-library checker check_extensions.
The bound is for tuples admitting CI, not for arbitrary entropy tuples.
"""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / '.deps'))
sys.path.insert(0, str(ROOT / 'entropy'))
from common_information import main


if __name__ == '__main__':
    target = Path(__file__).with_name('original_ci_8_5.json')
    main(23, 54, 'original', target)
    data = json.loads(target.read_text(encoding='utf-8'))
    data['description'] = ('Direct original-access common-information lower bound. '
                           'Valid for homomorphic and abelian schemes; '
                           'not an arbitrary entropy bound.')
    data['common_information_pair'] = [[0, 1, 2, 4], [1, 2, 4, 5]]
    data['class_hypothesis'] = ('The original tuple admits CI for all dihedral '
                                'images of the displayed pair; symmetry '
                                'concatenation then justifies the reduced LP.')
    target.write_text(json.dumps(data, indent=2) + '\n', encoding='utf-8')
