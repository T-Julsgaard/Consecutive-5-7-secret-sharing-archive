"""Positive control: actual symmetrized F17 scheme and linear sources.

The row-space primitives come from the previous independent finite-field
audit, not the model generator. A tightened linear conditional copy is
the intersection of the target and base row spaces. All selected copies
therefore coincide in this positive control; no such coincidence is
assumed by the relaxation or its checker.
"""
from fractions import Fraction as Q
from importlib.util import spec_from_file_location, module_from_spec
from itertools import product
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]


def load(name, path):
    spec = spec_from_file_location(name, path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    rank_audit = load('rank_audit', ROOT/'research_sprint2/audit/check_cross_context.py')
    checker = load('adaptive_checker', Path(__file__).with_name('check_adaptive_profile.py'))
    scheme = json.loads((ROOT/'constructions/cyclic_5_7_8_5.json').read_text())
    p = scheme['field']
    width = scheme['secret_dim']+scheme['random_dim']
    secret = [[int(i == j) for j in range(width)] for i in range(scheme['secret_dim'])]
    copies = [2,2]
    rotations = [0,3]
    coordinates = {(t,k,l):0 for t in range(256) for k,l in product(range(3),repeat=2)}
    gain = []
    for sign,shift in product((-1,1),range(7)):
        def rows(t):
            result = secret.copy() if t&128 else []
            for i in range(7):
                if t>>i&1:
                    result += scheme['shares'][(sign*i+shift)%7]
            return result
        def rotate(t,s):
            return sum(1<<((i+s)%7) for i in range(7) if t>>i&1)
        m0,a0 = 55,64
        m1,a1 = rotate(55,3),rotate(64,3)
        v = rank_audit.intersection(rows(a0),rows(m0),p,width)
        w = rank_audit.intersection(rows(a1),rows(m1)+v,p,width)
        old_w = rank_audit.intersection(rows(a1),rows(m1),p,width)
        gain.append(len(w)-len(old_w))
        cache = {}
        for t,k,l in coordinates:
            key = t,int(k>0),int(l>0)
            if key not in cache:
                cache[key] = len(rank_audit.echelon(rows(t)+(v if k else [])+(w if l else []),p,width)[0])
            coordinates[t,k,l] += cache[key]
    divisor = 14*scheme['secret_dim']
    data = dict(adaptive=True,rotations=rotations,copies=copies,
                source='Fourteen dihedral copies of the verified F17 encoder',
                profile=[[t,k,l,str(Q(value,divisor))] for (t,k,l),value in coordinates.items()])
    path = Path(__file__).with_name('f17_adaptive_positive_control.json')
    path.write_text(json.dumps(data,indent=2)+'\n')
    checker.main(path)
    assert coordinates[1,0,0] == divisor*Q(8,5)
    # A deliberately invalid source entropy must be rejected exactly.
    data['profile'][1][-1] = '-1'
    bad = Path(__file__).with_name('invalid_temporary_control.json')
    bad.write_text(json.dumps(data)+'\n')
    try:
        try:
            checker.main(bad)
        except AssertionError:
            pass
        else:
            raise AssertionError('Independent checker accepted a negative entropy')
    finally:
        bad.unlink()
    print(json.dumps(dict(positive_control=True,negative_control=True,
                         second_source_dimension_gain=gain),indent=2))


if __name__ == '__main__':
    main()
