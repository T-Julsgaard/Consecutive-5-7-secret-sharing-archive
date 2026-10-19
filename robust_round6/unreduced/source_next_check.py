"""Independent exact check of the12-label full-block source extension."""
from pathlib import Path
from fractions import Fraction
from itertools import combinations
import json

def main():
    root=Path(__file__).resolve().parents[2];path=Path(__file__).with_name('source_next_block.json');data=json.loads(path.read_text());assert data['exact']
    minimal=[127^(1<<i)^(1<<((i+1)%7))for i in range(7)]
    def authorized(p):return any(p&a==a for a in minimal)
    def orbit(p):return min(sum(1<<((s*i+t)%7)for i in range(7)if p>>i&1)for s in(-1,1)for t in range(7))
    representatives=sorted({orbit(p)for p in range(1,128)});base=list(map(Fraction,json.loads((root/data['base_source']).read_text())['primal'][:17]))
    def closure(p):
        while True:
            old=p
            if authorized(p&127):p|=128
            pp=(p&55)|(64 if p&256 else 0)|(8 if p&512 else 0)
            if authorized(pp):p|=1024
            if p&2048:p|=22
            if p&55==55:p|=2048
            if old==p:return p
    denominator=data['denominator'];known={}
    for p in range(256):
        val=33*denominator*((base[representatives.index(orbit(p&127))]if p&127 else 0)+int(bool(p&128)and not authorized(p&127)))
        assert val.denominator==1;known[closure(p)]=int(val)
    free=sorted({closure(p)for p in range(4096)}-known.keys());assert free==data['free_masks']
    assert len(free)==len(data['numerators'])and all(v>=0 for v in data['numerators'])
    values=dict(known);values.update(zip(free,data['numerators']));h=[values[closure(p)]for p in range(4096)]
    def mi(a,b,z=0):return h[a|z]+h[b|z]-h[z]-h[a|b|z]
    count=0
    for i in range(12):assert h[4095]>=h[4095^(1<<i)];count+=1
    for i,j in combinations(range(12),2):
        rest=4095^(1<<i)^(1<<j);z=rest
        while True:
            assert mi(1<<i,1<<j,z)>=0,(i,j,z);count+=1
            if not z:break
            z=(z-1)&rest
    for subset in range(8):
        o=sum(1<<j for k,j in enumerate((6,3,7))if subset>>k&1);c=sum(1<<j for k,j in enumerate((8,9,10))if subset>>k&1)
        for q in range(256):
            if q&55==q:assert h[q|o]==h[q|c]
    assert mi(1792,255,55)==0
    for p in range(2048):
        q=p&55
        for a,b in((8,512),(64,256),(128,1024)):
            if p&a:q|=b
            if p&b:q|=a
        assert h[p]==h[q],('source_exchange',p)
    noise=h[119]-h[55]
    for t in range(256):assert h[t|2048]==h[t|22|256]-noise,('AK',t)
    print('PASS:',count,'Shannon inequalities,256 block-copy marginals,2048 source-exchange identities,256 AK identities')

if __name__=='__main__':main()
