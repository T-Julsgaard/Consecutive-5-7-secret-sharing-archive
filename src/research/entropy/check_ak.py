"""Independent standard-library exact AK extension feasibility checker."""
from fractions import Fraction as F
from itertools import combinations
from math import lcm
from pathlib import Path
import argparse,json

REPS=[1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127]
ORBITS={s:min(sum(1<<((shift+sign*i)%7) for i in range(7) if s>>i&1) for shift in range(7) for sign in (-1,1)) for s in range(1,128)}

def check(data):
    left,right=data['left'],data['right'];x=list(map(F,data['primal']));free=data['free_auxiliary_sets']
    scale=lcm(*(v.denominator for v in x));values=[int(v*scale) for v in x]
    def base(mask):
        s=mask&127;h=values[REPS.index(ORBITS[s])] if s else 0
        missing=[i for i in range(7) if not s>>i&1]
        authorized=len(missing)<2 or len(missing)==2 and (missing[0]-missing[1])%7 in (1,6)
        return h+scale*int(bool(mask&128) and not authorized)
    h=[base(s) for s in range(256)]
    for s in range(256):
        if s&left==left:h.append(h[s])
        elif s|left==left:h.append(h[left]+h[s|right]-h[left|right])
        else:h.append(values[17+free.index(s)])
    assert all(v>=0 for v in h) and h[0]==0 and h[128]==scale
    for i in range(9):assert h[511]>=h[511^(1<<i)]
    for i,j in combinations(range(9),2):
        rest=511^(1<<i)^(1<<j);k=rest
        while True:
            assert h[k|1<<i]+h[k|1<<j]>=h[k]+h[k|1<<i|1<<j],(left,right,i,j,k)
            if k==0:break
            k=(k-1)&rest
    assert h[256|left]==h[left]
    subset=left
    while True:
        assert h[subset|256]-h[256]==h[subset|right]-h[right]
        if subset==0:break
        subset=(subset-1)&left
    assert values[0]*2==scale*3

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('path',nargs='?',default=str(Path(__file__).with_name('ak_disjoint_scan.json')));args=p.parse_args()
    data=json.loads(Path(args.path).read_text());records=data.get('records',[data])
    for entry in records:
        check(entry)
        if 'common_base_point' in data:assert entry['primal'][:17]==data['common_base_point']
    if data.get('scope','').startswith('disjoint'):
        def representative(a,b):
            def move(s,shift,sign):return sum(1<<((shift+sign*i)%7) for i in range(7) if s>>i&1)|(s&128)
            return min((move(a,t,r),move(b,t,r)) for t in range(7) for r in (-1,1))
        expected={representative(a,b) for a in range(1,256) if a.bit_count()>=2 for b in range(1,256) if not a&b}
        observed={representative(d['left'],d['right']) for d in records}
        assert len(expected)==data['total_pairs']==435 and len(observed)==len(records) and observed<=expected
        if len(records)==435:assert observed==expected
    print(f'PASS: {len(records)} exact Shannon-feasible AK extensions at3/2, all AK subset equalities checked.')
