"""Exact conditioned atomic ZY screen on the new individual-copy profile.

Uses copy permutation orbits, covering every four DISTINCT atomic labels
and every literal common conditioner without enumerating 2^(8+m) sets.
This is a fixed-witness screen, not a universal bound or realizability test.
"""
from pathlib import Path
from itertools import combinations,permutations
from fractions import Fraction as F
from math import lcm
import sys,json,time
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'.deps'))
import numpy as np

def main():
    start=time.monotonic();data=json.loads(Path(__file__).with_name('exchangeable_8.json').read_text());m=data['copies'];x=list(map(F,data['primal']));free={tuple(t):x[17+i]for i,t in enumerate(data['free'])}
    def auth(t):return any(all(t>>((s+i)%7)&1 for i in range(5))for s in range(7))
    def orb(t):return min(sum(1<<((s*i+r)%7)for i in range(7)if t>>i&1)for s in(-1,1)for r in range(7))
    reps=[1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127]
    def h(t,k):
        if auth(t&127):t|=128
        if k and t&55!=55:return free[t,k]
        p=t&127;return(x[reps.index(orb(p))]if p else F(0))+int(bool(t&128)and not auth(p))
    scale=lcm(*(v.denominator for v in x));H=np.array([[int(h(t,k)*scale)for k in range(m+1)]for t in range(256)],dtype=np.int64)
    def atomic(i):return(1<<i,0)if i<8 else(0,1<<(i-8))
    def union(*args):return(np.bitwise_or.reduce([a for a,b in args]),np.bitwise_or.reduce([b for a,b in args]))
    tested=0;cuts=[];minimum=0
    for copies in range(5):
        for original in combinations(range(8),4-copies):
            atoms=list(original)+list(range(8,8+copies));other=255^sum(1<<i for i in original);ts=[];t=other
            while True:
                ts.append(t)
                if not t:break
                t=(t-1)&other
            zz=np.array([t for t in ts for k in range(m-copies+1)],dtype=np.int64);kk=np.array([k for t in ts for k in range(m-copies+1)],dtype=np.int64)
            def value(group):
                a,b=group;return H[zz|int(a),kk+int(b).bit_count()]
            def mi(a,b,c=(0,0)):
                return value(union(a,c))+value(union(b,c))-value(c)-value(union(a,b,c))
            for pp,qq,rr,ss in permutations(atoms):
                if pp>qq:continue
                p,q,r,s=map(atomic,(pp,qq,rr,ss));v=2*mi(p,q,r)+mi(p,q,s)+mi(r,s)-mi(p,q)+mi(p,r,q)+mi(q,r,p)
                tested+=len(v);minimum=min(minimum,int(v.min()))
                for i in np.flatnonzero(v<0):
                    cuts.append(dict(atoms=[pp,qq,rr,ss],conditioner_original=int(zz[i]),conditioner_copies=int(kk[i]),slack=str(F(int(v[i]),scale))))
    out=dict(description=__doc__,source='research_sprint1/exchangeable_8.json',copies=m,tested_orbits=tested,minimum=str(F(minimum,scale)),cuts=cuts,seconds=time.monotonic()-start)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print('Exchangeable atomic ZY',tested,'orbitinstances; cuts',len(cuts),'minimum',out['minimum'],'seconds',round(out['seconds'],2),flush=True)
    if cuts:print(cuts[:12],flush=True)

if __name__=='__main__':main()
