"""Regression checks on an existing exact scheme and deliberate failures."""
import json
from pathlib import Path

from check_affine_switch import rank, verify


def run():
    assert rank([[1, 2], [2, 4]], 5) == 1
    assert rank([[1, 2], [2, 0]], 5) == 2
    # Unequal directions can have disjoint affine images. In F2^4 these
    # are graphs of I and the shear, translated off their sum direction.
    b0 = [[1, 0, 1, 0], [0, 1, 0, 1]]
    b1 = [[1, 0, 1, 0], [0, 1, 1, 1]]
    assert rank(b0+b1, 2) == 3
    assert rank(b0+b1+[[0, 0, 0, 1]], 2) == 4
    root = Path(__file__).resolve().parents[2]
    known = json.loads((root/'constructions/cyclic_5_7_8_5.json').read_text())
    share_rows = [row for block in known['shares'] for row in block]
    sd = known['secret_dim']
    supports = []
    # Restrict to four different existing secret vectors and retain all
    # uniform original randomness. This is a valid, deliberately inefficient
    # four-valued-secret scheme, not a proposed construction below 8/5.
    for s in range(4):
        supports.append({'offset': [(s*row[0]) % 17 for row in share_rows],
                         'basis': [[row[j] for row in share_rows]
                                   for j in range(sd, sd+known['random_dim'])]})
    data = {'field': 17, 'share_dims': [8]*7, 'supports': supports}
    valid = verify(data)
    assert valid['verified'] and valid['coalitions_checked'] == 128
    assert valid['share_sizes_if_private'] == [17**8]*7
    data['supports'][1]['offset'] = data['supports'][0]['offset'][:]
    invalid = verify(data)
    assert not invalid['verified']
    assert all(x['requirement'] == 'disjoint' for x in invalid['first_failures'])
    print(json.dumps({'verified': True, 'valid_known_scheme': valid,
                      'deliberate_collision_rejected': invalid['failed_pair_checks']}, indent=2))


if __name__ == '__main__':
    run()
