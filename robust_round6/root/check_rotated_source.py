"""Independent exact audit of seven first-stage source AK auxiliaries.

Standard library only. Reconstructs all entropy coordinates, functional
dependencies, original perfectness and cyclic averaging from the saved point;
checks every fifteen-variable elemental inequality and source subset identity.
"""
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
from math import lcm
import json
ROOT=Path(__file__).resolve().parents[2]
REPS=[1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127]

def main():
    data=json.loads(Path(__file__).with_name('rotated_source_7.json').read_text());assert data['status']==0 and data['exact']
    original=json.loads((ROOT/'robust_round4/entropy/sharpened_k_4.json').read_text())['primal'][:17]
    assert data['primal'][:17]==original
    x=list(map(Q,data['primal']));free=dict(data['free']);pairs=data['pairs'];assert len(pairs)==7
    def tr(s,t):return sum(1<<((i+t)%7)for i in range(7)if s>>i&1)
    assert pairs==[[tr(55,t),tr(86,t)]for t in range(7)]
    def auth(s):return any(all(s>>(i+j)%7&1 for j in range(5))for i in range(7))
    def rot(mask):
        return tr(mask&127,1)|(mask&128)|(tr((mask>>8)&127,1)<<8)
    def close(mask):
        while True:
            old=mask
            if auth(mask&127):mask|=128
            for j,(a,b)in enumerate(pairs):
                if mask&a==a:mask|=1<<(8+j)
            if mask==old:break
        return min(mask,*[rotated(mask,t)for t in range(1,7)])
    def rotated(mask,t):
        for _ in range(t):mask=rot(mask)
        return mask
    def canon(p):return min(sum(1<<((sign*i+t)%7)for i in range(7)if p>>i&1)for sign in(-1,1)for t in range(7))
    known={}
    for m in range(256):
        p=m&127;value=(x[REPS.index(canon(p))]if p else Q(0))+int(bool(m&128)and not auth(p))
        key=close(m)
        if key in known:assert known[key]==value
        known[key]=value
    den=lcm(*(v.denominator for v in x));h=[]
    for m in range(1<<15):
        key=close(m);v=known[key]if key in known else x[free[key]]
        h.append(int(v*den));assert h[-1]==v*den
    full=(1<<15)-1;count=0
    for i in range(15):assert h[full]>=h[full^(1<<i)]
    for i,j in combinations(range(15),2):
        rest=full^(1<<i)^(1<<j);c=rest
        while True:
            assert h[c|1<<i]+h[c|1<<j]>=h[c]+h[c|1<<i|1<<j];count+=1
            if c==0:break
            c=(c-1)&rest
    identities=0
    for j,(a,b)in enumerate(pairs):
        u=1<<(8+j);assert h[a|u]==h[a];t=a
        while True:
            assert h[t|u]-h[u]==h[t|b]-h[b];identities+=1
            if t==0:break
            t=(t-1)&a
    out=dict(status='passed',ratio=str(x[0]),variables=15,elemental_CMI_checks=count,AK_subset_identities=identities,auxiliaries=7)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print(out)

if __name__=='__main__':main()
