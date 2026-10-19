"""Exact decomposition and all-rotations auxiliary barrier; standard library only.

Recomputes actual F17 matrix ranks without any construction/discovery imports,
checks the old/new entropy profiles and U=E degeneracy, and verifies every
15-variable elemental Shannon inequality for seven simultaneous literal
rotated auxiliaries. This is a polymatroid witness, never a scheme claim.
"""
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
import json

ROOT=Path(__file__).resolve().parents[2]
REPS=[1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127]

def tr(mask,t,sign=1):return sum(1<<((t+sign*i)%7)for i in range(7)if mask>>i&1)
def canon(mask):return min(tr(mask,t,s)for t in range(7)for s in(-1,1))
def auth(mask):return any(all(mask>>((i+j)%7)&1 for j in range(5))for i in range(7))
def rank(matrix,p):
    a=[[x%p for x in row]for row in matrix];r=0
    if not a:return 0
    for col in range(len(a[0])):
        pivot=next((j for j in range(r,len(a))if a[j][col]),None)
        if pivot is None:continue
        a[r],a[pivot]=a[pivot],a[r];z=pow(a[r][col],-1,p)
        a[r]=[(z*x)%p for x in a[r]]
        for j in range(len(a)):
            if j!=r and a[j][col]:
                z=a[j][col];a[j]=[(x-z*y)%p for x,y in zip(a[j],a[r])]
        r+=1
        if r==len(a):break
    return r

def main():
    scheme=json.loads((ROOT/'constructions/cyclic_5_7_8_5.json').read_text())
    data=json.loads((ROOT/'robust_round4/entropy/sharpened_k_4.json').read_text())
    values=list(map(Q,data['primal']));target=dict(zip(REPS,values[:17]));target[0]=Q(0)
    ranks={mask:Q(rank([row for i,b in enumerate(scheme['shares'])if mask>>i&1 for row in b],scheme['field']),scheme['secret_dim'])for mask in range(128)}
    linear={m:sum(ranks[tr(m,t,s)]for t in range(7)for s in(-1,1))/14 for m in REPS}
    def old(m):
        p=m&127;n=p.bit_count()
        h=Q(23,4)if canon(p)==43 else Q(3*n,2)if n<=4 else Q(15,2)if n==5 and auth(p)else Q(7)if n==5 else Q(8)
        return h+int(bool(m&128)and not auth(p))
    def new(m):
        p=m&127;return target[canon(p)]+int(bool(m&128)and not auth(p))
    def lin(m):
        p=m&127;return (linear[canon(p)]if p else Q(0))+int(bool(m&128)and not auth(p))
    for m in range(256):assert new(m)==Q(28,33)*old(m)+Q(5,33)*lin(m)
    # Reconstruct the actual stored nine-variable witness independently.
    def close(m):
        while True:
            oldm=m
            if auth(m&127):m|=128
            if m&256:m|=22
            if m&55==55:m|=256
            if m==oldm:return m
    stored={close(m):new(m)for m in range(256)}
    stored.update({m:values[17+j]for j,m in enumerate(data['free_auxiliary_sets'])})
    for m in range(512):assert stored[close(m)]==new((m&255)|22 if m&256 else m)
    # Seven simultaneous auxiliaries, each the literal corresponding E.
    es=[tr(22,t)for t in range(7)]
    h=[]
    for m in range(1<<15):
        base=m&255
        for t,e in enumerate(es):
            if m>>(8+t)&1:base|=e
        v=new(base)*33;assert v.denominator==1;h.append(int(v))
    full=(1<<15)-1;tests=0
    for i in range(15):assert h[full]>=h[full^(1<<i)]
    for i,j in combinations(range(15),2):
        rest=full^(1<<i)^(1<<j);c=rest
        while True:
            assert h[c|1<<i]+h[c|1<<j]>=h[c]+h[c|1<<i|1<<j];tests+=1
            if c==0:break
            c=(c-1)&rest
    def mi(a,b,c=0):return Q(h[a|c]+h[b|c]-h[a|b|c]-h[c],33)
    rows=[]
    for t in range(7):
        e,b,c,a=[tr(m,t)for m in(22,23,54,86)];u=1<<(8+t)
        r=mi(a,b|c,u);d=mi(a,b,c)+mi(a,c,b);j=mi(b,c,e)
        leak=Q(h[b|u]-h[b]+h[c|u]-h[c],33)
        assert leak==0 and r==Q(3,11)and d==Q(2,33)and j==Q(16,33)
        assert r+leak==Q(5,2)*d+j/4
        rows.append({'shift':t,'r':str(r),'D':str(d),'J_E':str(j),'e':str(leak)})
    out={'description':__doc__,'decomposition_weights':['28/33','5/33'],
         'original_entropy_coordinates_checked':256,'auxiliary_equivalence_coordinates_checked':512,
         'linear_scheme_orbit_entropies':{str(m):str(v)for m,v in linear.items()},
         'joint_auxiliaries':7,'joint_variables':15,'joint_elemental_CMI_checks':tests,
         'sharp_extension_rows':rows,'scope':'Polymatroid and method barrier only; no almost-entropic realization asserted.'}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS exact convex decomposition, U=E, all seven simultaneous extension bounds,',tests,'joint elemental CMIs.')

if __name__=='__main__':main()
