"""Exact singleton-left and modular-pair AK extensions of the fixed point.

Singleton-left: principal extension of amount I(X;Y).
Modular pair: existing intersection supplies the AK information.
"""
from fractions import Fraction as F
from itertools import combinations
from math import lcm
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[1]
source=json.loads((ROOT/'entropy/shannon_certificate.json').read_text());x=list(map(F,source['primal']));reps=source['representatives']
scale=lcm(*(v.denominator for v in x));values=[int(v*scale) for v in x]
h=[]
for mask in range(256):
    p=mask&127
    rep=min(sum(1<<((t+sign*i)%7) for i in range(7) if p>>i&1) for t in range(7) for sign in(-1,1))
    missing=[i for i in range(7) if not p>>i&1]
    auth=len(missing)<2 or len(missing)==2 and (missing[0]-missing[1])%7 in(1,6)
    h.append((values[reps.index(rep)] if p else 0)+scale*int(bool(mask&128) and not auth))
count=0
for left in(1,128): # Other share singletons follow by the point's exact D7 symmetry.
    for right in range(256):
        amount=h[left]+h[right]-h[left|right]
        assert 0<=amount<=h[left]
        g=h+[min(h[a]+amount,h[a|left]) for a in range(256)]
        for i in range(9):assert g[511]>=g[511^(1<<i)]
        for i,j in combinations(range(9),2):
            rest=511^(1<<i)^(1<<j);k=rest
            while True:
                assert g[k|1<<i]+g[k|1<<j]>=g[k]+g[k|1<<i|1<<j]
                if k==0:break
                k=(k-1)&rest
        assert g[256|left]==g[left]
        assert g[256|left]-g[256]==g[left|right]-g[right]
        count+=1
flats=[s for s in range(256) if all(h[s|1<<i]>h[s] for i in range(8) if not s>>i&1)]
modular=0
for left in flats:
    for right in flats:
        intersection=left&right
        if h[left]+h[right]!=h[left|right]+h[intersection]:continue
        subset=left
        while True:
            assert h[subset|intersection]-h[intersection]==h[subset|right]-h[right]
            if subset==0:break
            subset=(subset-1)&left
        modular+=1
data={'singleton_representatives':[1,128],'singleton_principal_extensions_checked':count,
    'flats':len(flats),'ordered_modular_flat_pairs_checked':modular,'scale':scale,'exact':True}
Path(__file__).with_name('trivial_ak_checks.json').write_text(json.dumps(data,indent=2)+'\n')
print(f'PASS: {count} singleton principal extensions and {modular} ordered modular flat-pair extensions, all exact.')
