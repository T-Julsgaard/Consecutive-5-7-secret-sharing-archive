"""Certify complete one-step AK compliance of the original3/2 witness.

Combines independently checked old disjoint, new overlapping, principal
singleton, and modular-intersection extensions. Flat reduction is Theorem4.1
of Bamiloshin--Farras(2025), doi:10.1007/s10801-025-01462-y.
"""
from contextlib import redirect_stdout
from fractions import Fraction as F
from pathlib import Path
import io,json,runpy
from check_overlap_ak import main as check_overlaps

ROOT=Path(__file__).resolve().parents[1];HERE=Path(__file__).parent

def main():
    with redirect_stdout(io.StringIO()):check_overlaps(HERE/'overlap_ak_results.json')
    new=json.loads((HERE/'overlap_ak_results.json').read_text());assert len(new['records'])==1937
    old=json.loads((ROOT/'entropy/ak_disjoint_uniform.json').read_text());assert len(old['records'])==435
    checker=runpy.run_path(str(ROOT/'entropy/check_ak.py'))['check']
    base=list(map(F,new['base']));assert old['common_base_point']==new['base']
    for record in old['records']:
        assert record['primal'][:17]==new['base'];checker(record)
    with redirect_stdout(io.StringIO()):runpy.run_path(str(HERE/'check_trivial_ak.py'))
    point=json.loads((ROOT/'entropy/shannon_certificate.json').read_text());reps=point['representatives']
    def move(s,t,r):return sum(1<<((t+r*i)%7) for i in range(7) if s>>i&1)|(s&128)
    def rep(a,b):return min((move(a,t,r),move(b,t,r)) for t in range(7) for r in(-1,1))
    old_pairs={rep(r['left'],r['right']) for r in old['records']}
    new_pairs={rep(r['left'],r['right']) for r in new['records']}
    h=[]
    for mask in range(256):
        p=mask&127;canonical=min(move(p,t,r) for t in range(7) for r in(-1,1))
        missing=[i for i in range(7) if not p>>i&1]
        authorized=len(missing)<2 or len(missing)==2 and (missing[0]-missing[1])%7 in(1,6)
        h.append((base[reps.index(canonical)] if p else F(0))+int(bool(mask&128) and not authorized))
    flats=[s for s in range(256) if all(h[s|1<<i]>h[s] for i in range(8) if not s>>i&1)]
    counts={'modular':0,'singleton_left_nonmodular':0,'disjoint_nonmodular':0,'overlapping_nonmodular':0}
    for a in flats:
        for b in flats:
            if h[a]+h[b]==h[a|b]+h[a&b]:counts['modular']+=1
            elif a.bit_count()==1:counts['singleton_left_nonmodular']+=1
            elif not a&b:
                assert rep(a,b) in old_pairs;counts['disjoint_nonmodular']+=1
            else:
                assert rep(a,b) in new_pairs;counts['overlapping_nonmodular']+=1
    assert sum(counts.values())==len(flats)**2==48400
    summary={'description':'Exact full one-step AK compliance of the fixed3/2 polymatroid via all flat pairs',
        'flat_reduction_source':'Bamiloshin--Farras2025 Theorem4.1,doi:10.1007/s10801-025-01462-y',
        'flats':len(flats),'ordered_flat_pairs':len(flats)**2,'classification':counts,
        'old_disjoint_orbits':435,'new_overlapping_orbits':1937,'base':new['base'],'exact':True}
    (HERE/'one_step_ak_certificate.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(f'PASS: every one of{len(flats)**2}ordered flat pairs has an exact AK extension; counts={counts}.')
    print('By flat reduction, the3/2 witness satisfies the full one-step AK property. This does not imply almost-entropicness or iterated AK compliance.')

if __name__=='__main__':main()
