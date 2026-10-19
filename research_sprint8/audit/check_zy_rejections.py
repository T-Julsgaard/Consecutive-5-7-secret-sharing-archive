"""Independently verify saved conditional Zhang--Yeung rejections.

No search, row-expansion routine, model builder, or optimizer is imported.
Only the saved negative substitutions are checked. A negative continuous valid
inequality excludes this specific point from the almost-entropic cone.
"""
from fractions import Fraction
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def verify_row(h, n, row):
    atoms = row['atoms']
    assert len(atoms) == 4 and len(set(atoms)) == 4
    assert all(type(i) is int and 0 <= i < n for i in atoms)
    z = row['conditioner']
    assert type(z) is int and 0 <= z < 1 << n
    a,b,c,d = [1 << i for i in atoms]
    assert not z & (a|b|c|d)

    def conditional_information(x, y, given=0):
        base = given|z
        return h[x|base]+h[y|base]-h[base]-h[x|y|base]

    pieces = [2*conditional_information(a,b,c),
              conditional_information(a,b,d),
              conditional_information(c,d),
              -conditional_information(a,b),
              conditional_information(a,c,b),
              conditional_information(b,c,a)]
    value = sum(pieces, Fraction(0))
    assert value == Fraction(row['slack']), (atoms,z,str(value),row['slack'])
    assert value < 0
    return value,pieces


def main():
    challenge = json.loads((HERE/'two_bases_zy_challenge.json').read_text())
    point = json.loads((ROOT/Path(challenge['source'])).read_text())
    assert point['exact'] is True
    n = point['atomic_variables']
    h = [Fraction(v)/point['scale'] for v in point['profile_scaled']]
    assert len(h) == 1 << n and h[0] == 0
    results = [verify_row(h,n,row) for row in challenge['violations_saved']]
    minimum,pieces = verify_row(h,n,challenge['minimum'])
    assert min(v for v,p in results) == minimum
    corrupted = dict(challenge['minimum'],slack='0')
    try:
        verify_row(h,n,corrupted)
    except AssertionError:
        mutation_rejected = True
    else:
        raise AssertionError('Accepted corrupted saved slack')
    out = dict(verified=True,saved_negative_rows_verified=len(results),
               recorded_minimum_substitution_verified=True,
               minimum_among_saved_rows=str(minimum),
               recorded_minimum_term_values=[str(v) for v in pieces],
               mutated_slack_rejected=mutation_rejected,
               candidate_is_not_almost_entropic=True,
               whole_face_infeasibility_established=False,
               search_complete=challenge['complete'],
               search_rows_reported_not_rerun=challenge['ordered_atomic_rows_modulo_ab_symmetry'],
               scope='Independent verification of saved substitutions only; excludes this point, not the fixed endpoint face or all two-base completions.')
    (HERE/'check_zy_rejections.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__ == '__main__':
    main()
