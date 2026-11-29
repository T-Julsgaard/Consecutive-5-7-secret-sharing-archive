"""Independent exact checker and orbit-coverage audit for overlapping AK cases.

Uses the existing independent standard-library AK verifier, not the LP builder.
The new flat and overlap scope is reconstructed separately here.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,runpy

ROOT=Path(__file__).resolve().parents[1]

def main(path):
    data=json.loads(Path(path).read_text());base=list(map(F,data['base']))
    point=json.loads((ROOT/'entropy/shannon_certificate.json').read_text());reps=point['representatives']
    assert data['base']==point['primal']
    def orbit(s):return min(sum(1<<((t+sign*i)%7) for i in range(7) if s>>i&1) for t in range(7) for sign in(-1,1))
    h=[]
    for mask in range(256):
        p=mask&127;hp=base[reps.index(orbit(p))] if p else F(0)
        missing=[i for i in range(7) if not p>>i&1]
        auth=len(missing)<2 or len(missing)==2 and (missing[0]-missing[1])%7 in(1,6)
        h.append(hp+int(bool(mask&128) and not auth))
    flats=[a for a in range(256) if all(h[a|1<<i]>h[a] for i in range(8) if not a>>i&1)]
    def representative(a,b):
        def move(s,t,r):return sum(1<<((t+r*i)%7) for i in range(7) if s>>i&1)|(s&128)
        return min((move(a,t,r),move(b,t,r)) for t in range(7) for r in(-1,1))
    expected={representative(a,b) for a in flats if a.bit_count()>=2 for b in flats if a&b and h[a]+h[b]>h[a|b]+h[a&b]}
    assert len(expected)==data['candidate_orbits']==1937
    checker=runpy.run_path(str(ROOT/'entropy/check_ak.py'))['check'];observed=set();success=0
    for record in data['records']:
        pair=representative(record['left'],record['right']);assert pair in expected and pair not in observed;observed.add(pair)
        if record['status']==0 and record.get('exact'):
            assert record['primal'][:17]==data['base'];checker(record);success+=1
    if success==1937:assert observed==expected
    print(f'PASS: {success} exact fixed-point overlapping AK extensions; {len(observed)}/1937 distinct scoped orbits recorded; complete={success==1937}.')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('path',nargs='?',default=str(Path(__file__).with_name('overlap_ak_results.json')));main(p.parse_args().path)
