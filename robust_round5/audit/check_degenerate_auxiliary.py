"""Independent exact verification that the sharp witness U is merely E22."""
from fractions import Fraction as F
from pathlib import Path
import json

root=Path(__file__).resolve().parents[2]
point=json.loads((root/'robust_round4/entropy/sharpened_k_4.json').read_text())
values=list(map(F,point['primal']))
reps=[1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127]
def authorized(m):
    return any(all(m>>(s+j)%7&1 for j in range(5))for s in range(7))
def orbit(m):
    return min(sum(1<<((s*j+t)%7)for j in range(7)if m>>j&1)for s in(-1,1)for t in range(7))
def close(m):
    previous=-1
    while previous!=m:
        previous=m
        if authorized(m&127):m|=128
        if m&256:m|=22
        if m&55==55:m|=256
    return m
known={}
for m in range(256):
    p=m&127
    value=(values[reps.index(orbit(p))]if p else F(0))+int(bool(m&128)and not authorized(p))
    if close(m)in known:assert known[close(m)]==value
    known[close(m)]=value
for i,m in enumerate(point['free_auxiliary_sets']):known[m]=values[17+i]
entropy=[known[close(m)]for m in range(512)]
for m in range(512):
    replacement=(m&255)|22 if m&256 else m
    assert entropy[m]==entropy[replacement],(m,replacement,entropy[m],entropy[replacement])
assert entropy[256]==entropy[22]==F(50,11)
print('PASS all512 coordinates: U is entropy-equivalent to E22; H(U)=H(E)=50/11.')
