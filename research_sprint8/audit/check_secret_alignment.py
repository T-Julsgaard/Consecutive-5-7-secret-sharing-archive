"""Exact entropy-blindness control for reuse of the same conditional kernel.

This is a perfect two-out-of-two control, not a cyclic (5,7) scheme.
It proves a limitation of a declared finite entropy signature only.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path
import json


def law(coefficient):
    # S,T,R, original X2, refreshed X2; the unchanged X1 is R.
    return [(s,t,r,(r+s)%3,(r+coefficient*t)%3)
            for s,t,r in product(range(3),repeat=3)]


def project(rows, mask):
    return Counter(tuple(row[i] for i in range(5) if mask >> i & 1) for row in rows)


def entropy_signature(rows):
    # Equal multiset of projected fiber multiplicities implies exactly
    # equal entropy; no logarithms or numerical tolerances are required.
    return [sorted(project(rows,mask).values()) for mask in range(32)]


def main():
    genuine, twisted = law(1),law(2)
    assert entropy_signature(genuine) == entropy_signature(twisted)
    controls = []
    for name,rows in [('genuine',genuine),('twisted',twisted)]:
        # Every secret/individual-share combination has equal mass, and
        # the participant pair determines its associated secret.
        for secret,other in [(0,3),(1,4)]:
            for share in [2,other]:
                assert set(Counter((row[secret],row[share]) for row in rows).values()) == {3}
            decoder = {}
            for row in rows:
                pair = (row[2],row[other])
                assert pair not in decoder or decoder[pair] == row[secret]
                decoder[pair] = row[secret]
        # Directly check T independent of the whole original tuple.
        joint = Counter((row[1],(row[0],row[2],row[3])) for row in rows)
        assert len(joint) == 27 and set(joint.values()) == {1}
        diagonal = [row for row in rows if row[0] == row[1]]
        equal_rows = sum(row[3] == row[4] for row in diagonal)
        if name == 'genuine':
            assert equal_rows == 9
        else:
            assert equal_rows == 3
        controls.append(dict(name=name,diagonal_rows=len(diagonal),
            completion_identity_success=str(Fraction(equal_rows,len(diagonal)))))
    # The genuine conditional kernel requires Y=R+T for each input;
    # the twisted law disagrees at all nonzero target secrets.
    assert sum(row[4] == (row[2]+row[1])%3 for row in twisted) == 9
    # Nevertheless the (T,R,Y) entropy signatures match the original
    # (S,R,X2) signatures in both controls.
    for rows in [genuine,twisted]:
        original = [(r[0],r[2],r[3]) for r in rows]
        refreshed = [(r[1],r[2],r[4]) for r in rows]
        for mask in range(8):
            def counts(table):
                return sorted(Counter(tuple(row[i] for i in range(3) if mask >> i & 1)
                                      for row in table).values())
            assert counts(original) == counts(refreshed)
    result = dict(verified=True,rows_per_law=27,all_subset_entropy_signatures_equal=32,
        marginal_entropy_matching=True,original_and_refreshed_perfect_2_of_2=True,
        fresh_secret_independent_of_original=True,controls=controls,
        scope='Five-label entropy signatures cannot enforce equality of the named conditional kernel; not a barrier for arbitrary extended entropy methods or cyclic schemes.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
