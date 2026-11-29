"""Independent exact audit of the ZY interval and prime-base obstruction.

The coverage enumeration differs from the discovery scanner: enumerate ALL
normalized (E,A,B) triples first and canonicalize the triples globally.
The vector formula is built from generic conditional mutual information and
is also checked on every normalized three-variable assignment (17^3 cases).
"""
from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path
import random
import time
import numpy as np

EXCEPTIONAL=[43,45,53,85,86,90,106]

def rotate(mask,shift,sign=1):
    return sum(1<<((shift+sign*i)%7) for i in range(7) if mask&(1<<i))|(mask&128)

def auth(mask):
    return any(all(mask&(1<<((start+j)%7)) for j in range(5)) for start in range(7))

def endpoint(t,z=None):
    result=[]
    for mask in range(256):
        participant=mask&127;size=participant.bit_count()
        if participant in EXCEPTIONAL:
            value=t if z is None else 6-z[EXCEPTIONAL.index(participant)]
        elif size<=4:value=Q(3*size,2)
        elif size==5:value=Q(15,2) if auth(participant) else Q(7)
        else:value=Q(8)
        result.append(value+int(bool(mask&128) and not auth(participant)))
    return result

def terms(groups):
    a,b,c,d,e=groups
    result=[]
    for multiplier,x,y,z in [(2,a,b,c|e),(1,a,c,b|e),(1,b,c,a|e),(1,a,b,d|e),(1,c,d,e),(-1,a,b,e)]:
        result.extend([(multiplier,x|z),(multiplier,y|z),(-multiplier,x|y|z),(-multiplier,z)])
    return result

def direct(groups,h):return sum(coefficient*h[mask] for coefficient,mask in terms(groups))

def mutual(h,a,b,e):return h[a|e]+h[b|e]-h[a|b|e]-h[e]

def vector_expansion(groups,h):
    a,b,c,d,e=groups
    v=h[a|c|e]+h[b|c|e]-h[a|b|c|e]-h[c|e]
    u=2*v+2*h[a|b|e]+h[a|c|e]+h[b|c|e]-2*h[a|b|c|e]-h[a|e]-h[b|e]
    return u+mutual(h,a,b,d|e)+mutual(h,c,d,e)-mutual(h,a,b,e)

def check_algebra():
    rng=random.Random(72619);h=[rng.randrange(-1000,1001) for _ in range(256)]
    count=0
    for colors in product(range(17),repeat=3):
        masks=[0]*5
        for bit,color in enumerate(colors):
            if color==16:masks[4]|=1<<bit
            else:
                for group in range(4):
                    if color>>group&1:masks[group]|=1<<bit
        assert direct(masks,h)==vector_expansion(masks,h);count+=1
    for _ in range(20000):
        groups=[rng.randrange(256) for _ in range(5)]
        assert direct(groups,h)==vector_expansion(groups,h)
        normalized=[g&~groups[4] for g in groups[:4]]+[groups[4]]
        assert direct(groups,h)==direct(normalized,h)
    return count

def representatives():
    actions=[[rotate(m,t,s) for m in range(256)] for t in range(7) for s in (-1,1)]
    found=set();raw=0
    for e in range(256):
        available=[m for m in range(256) if not m&e]
        for index,a in enumerate(available):
            for b in available[index:]:
                raw+=1
                found.add(min((action[e],min(action[a],action[b]),max(action[a],action[b])) for action in actions))
    assert raw==(5**8+3**8)//2
    assert len(found)==15255
    assert len({e for e,a,b in found})==36
    assert sum(4**(8-e.bit_count()) for e,a,b in found)==276376329
    return sorted(found),raw

def check_point(t,reps):
    rational=endpoint(t);denominator=4 if t==Q(23,4) else 8
    h=np.array([int(value*denominator) for value in rational],dtype=np.int64)
    for a in range(256):
        for b in range(256):
            assert h[a]+h[b]>=h[a|b]+h[a&b]
            if not a&~b:assert h[a]<=h[b]
    count=0;minimum=0
    for e,a,b in reps:
        choices=np.array([m for m in range(256) if not m&e],dtype=np.int64)
        vector=mutual(h,a,b,choices|e)
        left=2*vector+mutual(h,a,choices,b|e)+mutual(h,b,choices,a|e)
        matrix=left[:,None]+vector[None,:]+mutual(h,choices[:,None],choices[None,:],e)-mutual(h,a,b,e)
        low=int(matrix.min());assert low>=0,(t,e,a,b,low)
        minimum=min(minimum,low);count+=len(choices)**2
    assert count==276376329
    return {'t':str(t),'minimum_slack':str(Q(minimum,denominator)),'exact_CD_tests':count,
            'all_Shannon_and_perfectness':True,'all_grouped_common_conditioned_ZY':True}

def check_endpoint_rows():
    base_groups=[43,45,57,64,0];rows=[]
    for shift in range(7):
        groups=[rotate(m,shift) for m in base_groups]
        constant=direct(groups,endpoint(Q(6),[Q(0)]*7));coefficients=[]
        for i in range(7):
            z=[Q(0)]*7;z[i]=1
            coefficients.append(direct(groups,endpoint(Q(6),z))-constant)
        active=[i for i,value in enumerate(coefficients) if value]
        assert constant==Q(-1,2) and len(active)==2
        assert all(coefficients[i]==2 for i in active)
        a,b=sorted(active);assert (a+1)%7==b or (b+1)%7==a
        rows.append({'groups':groups,'constant':str(constant),'z_coefficients':list(map(str,coefficients))})
    assert len({tuple(i for i,c in enumerate(row['z_coefficients']) if Q(c)) for row in rows})==7
    # In a quasi-uniform prime-base endpoint each z_i is 0 or 1/2.
    feasible=0
    for bits in range(128):
        z=[Q(1,2) if bits>>i&1 else Q(0) for i in range(7)]
        shannon=all(z[i]+z[(i+1)%7]<=Q(1,2) for i in range(7))
        zy=all(z[i]+z[(i+1)%7]>=Q(1,4) for i in range(7))
        feasible+=int(shannon and zy)
    assert feasible==0
    return rows

def main():
    start=time.monotonic();small=check_algebra();reps,raw=representatives()
    points=[check_point(t,reps) for t in (Q(23,4),Q(47,8))]
    rows=check_endpoint_rows()
    groups=[43,45,57,64,0]
    assert direct(groups,endpoint(Q(0)))==Q(47,2)
    assert direct(groups,endpoint(Q(1)))-direct(groups,endpoint(Q(0)))==-4
    result={'independent_check_passed':True,'algebra_small_assignments':small,'random_full_group_algebra_tests':20000,
            'normalized_ABE_triples_before_symmetry':raw,'global_ABE_orbits':len(reps),'points':points,
            'exact_symmetric_ZY_interval':['23/4','47/8'],'upper_witness':{'groups':groups,'slack':'47/2-4*t'},
            'unsymmetrized_rotated_rows':rows,'quasiuniform_prime_base_grid_assignments_checked':128,
            'quasiuniform_prime_base_feasible_assignments':0,'elapsed_seconds':round(time.monotonic()-start,3)}
    Path(__file__).with_name('zy_endpoint_independent_check.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()
