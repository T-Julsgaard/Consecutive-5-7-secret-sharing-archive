"""Independent standard-library verifier of a joint source-lift witness.

Regenerates original authorization and dihedral entropy classes, every
elemental Shannon inequality and each declared copy and reduction identity.
Imports no generator, numerical library or project entropy implementation.
"""
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import json,sys,time

def check(path):
    started=time.monotonic();data=json.loads(Path(path).read_text());assert data['exact']
    root=Path(__file__).resolve().parents[2];m=data['stages'];stages=[m] if data['last_only'] else list(range(1,m+1))
    n=8+m+len(stages);full=2**n-1;r=[2**(8+i)for i in range(m)]
    w={stage:2**(8+m+i)for i,stage in enumerate(stages)};aw=sum(w.values())
    authorized=[sum(2**((i+j)%7)for j in range(5))for i in range(7)]
    def auth(p):return any(p&a==a for a in authorized)
    def canon(p):return min(sum(2**((s*i+t)%7)for i in range(7)if p&2**i)for s in(-1,1)for t in range(7))
    classes=sorted({canon(p)for p in range(1,128)});lookup={p:i for i,p in enumerate(classes)}
    def closure(p):
        while True:
            old=p
            if auth(p&127):p|=128
            if p&aw:p|=22
            if p&55==55:p|=aw
            if p==old:
                if data.get('source_permutation_symmetry'):
                    count=sum(bool(p&bit)for bit in r);p=(p&~sum(r))|sum(r[:count])
                return p
    den=data['denominator'];numbers=data['numerators'];assert all(v>=0 for v in numbers)
    offset=17 if data['variable_base'] else 0
    source=json.loads((root/data['base_source']).read_text())
    if data['variable_base']:base=[Fraction(x,den)for x in numbers[:17]]
    else:base=[Fraction(x)for x in source['primal'][:17]]
    known={}
    for p in range(256):
        value=(base[lookup[canon(p&127)]]if p&127 else 0)+int(bool(p&128)and not auth(p&127))
        value*=data['scale']*den;assert value.denominator==1
        key=closure(p)
        if key in known:assert known[key]==int(value)
        known[key]=int(value)
    free=sorted({closure(p)for p in range(full+1)}-known.keys());assert free==data['free_masks']
    assert len(numbers)==len(free)+offset
    values=dict(known);values.update(zip(free,numbers[offset:]));h=[values[closure(p)]for p in range(full+1)]
    def mi(x,y,z=0):return h[x|z]+h[y|z]-h[z]-h[x|y|z]
    inequalities=0
    for i in range(n):assert h[full]>=h[full^2**i];inequalities+=1
    for i,j in combinations(range(n),2):
        rest=full^2**i^2**j;z=rest
        while True:
            assert mi(2**i,2**j,z)>=0,(i,j,z);inequalities+=1
            if z==0:break
            z=(z-1)&rest
    original_count=0;copy_count=0;prev=0;noise=h[119]-h[55]
    for i,ri in enumerate(r,1):
        base=55|prev;q=base
        while True:
            assert h[q|ri]==h[q|64],('copy',i,q);copy_count+=1
            if q==0:break
            q=(q-1)&base
        assert mi(ri,255,base)==0,('independence',i)
        prev|=ri
        if i in w:
            assert h[w[i]|55]==h[55] and h[w[i]|22]==h[w[i]]
            for t in range(256):
                assert h[t|w[i]]==h[t|22|prev]-i*noise,('AK',i,t);original_count+=1
    print(Path(path).name,'PASS',n,'labels',inequalities,'Shannon inequalities',copy_count,'copy marginals',original_count,'AK spectator identities',f'{time.monotonic()-started:.2f}s')

if __name__=='__main__':
    for path in sys.argv[1:]:check(path)
