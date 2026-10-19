"""Independent standard-library exact verifier for saved U-copy witnesses.

Does not import search/model/SciPy modules. Reconstructs original and copied
entropy tables, checks all elemental inequalities and all copy identities.
"""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import argparse,json

def main(path):
    root=Path(__file__).resolve().parents[2]
    record=json.loads(Path(path).read_text());scale=record['scale']
    point=json.loads(Path(record.get('witness',str(root/'robust_round4/entropy/sharpened_k_4.json'))).read_text())
    p=list(map(F,point['primal']));stage=record.get('stage',0)
    if stage:
        width=point['local_auxiliary_coordinates'];assert 1<=stage<=point['stages']
        p=p[:17]+p[17+(stage-1)*width:17+stage*width]
    reps=[1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127]
    def authorized(m):return any(m&sum(1<<((i+j)%7)for j in range(5))==sum(1<<((i+j)%7)for j in range(5))for i in range(7))
    def close(m):
        for _ in range(4):
            if authorized(m&127):m|=128
            if m&256:m|=22
            if m&55==55:m|=256
        return m
    def canon(m):return min(sum(1<<((j*s+t)%7)for j in range(7)if m>>j&1)for s in(-1,1)for t in range(7))
    known={}
    for m in range(256):
        share=m&127
        v=(p[reps.index(canon(share))]if share else F(0))+int(bool(m&128)and not authorized(share))
        if close(m)in known:assert known[close(m)]==v
        known[close(m)]=v
    for j,m in enumerate(point['free_auxiliary_sets']):known[m]=p[17+j]
    base=[known[close(m)]*scale for m in range(512)]
    assert all(v.denominator==1 for v in base)
    base=list(map(int,base));closed=sorted(set(close(m)for m in range(512)))
    assert closed==record['closed_masks'];idx={m:i for i,m in enumerate(closed)}
    lookup=[idx[close(m)]for m in range(512)]
    checked=0;seen=set()
    for case in record['records']:
        assert case['status']==0 and case['exact']
        groups=case.get('groups',[case.get('C')]);k=case['K'];q=len(groups);n=9+q;full=(1<<n)-1
        union=k
        for g in groups:
            assert g and not(g&union)
            union|=g
        denom=case['denominator'];nums=case['numerators'];assert len(nums)==((1<<q)-1)*len(closed)
        assert all(isinstance(v,int)and v>=0 for v in nums)
        entropy=[]
        for m in range(full+1):
            copied=m>>9
            entropy.append(nums[(copied-1)*len(closed)+lookup[m&511]]if copied else base[m]*denom)
        for i in range(n):assert entropy[full]>=entropy[full^(1<<i)]
        for i,j in combinations(range(n),2):
            a=1<<i;b=1<<j;rest=full^a^b;z=rest
            while True:
                assert entropy[z|a]+entropy[z|b]>=entropy[z]+entropy[z|a|b],(case,i,j,z)
                if z==0:break
                z=(z-1)&rest
        for subset in range(1,1<<q):
            copied=subset<<9;original=0
            for i,g in enumerate(groups):
                if subset>>i&1:original|=g
            z=k
            while True:
                assert entropy[copied|z]==entropy[original|z]
                if z==0:break
                z=(z-1)&k
        assert entropy[full]+entropy[k]==entropy[511]+entropy[union]
        if case.get('ak_lift_stage1'):
            assert groups==[64]and k==55 and stage==1
            noise=entropy[64|55]-entropy[55]
            for original in range(256):
                assert entropy[original|22|512]==entropy[original|256]+noise
        key=(tuple(groups),k);assert key not in seen;seen.add(key);checked+=1
    if checked==1784:
        expected={((256,),k)for k in range(256)}
        for i in range(8):
            expected|={((1<<i,),256|k)for k in range(256)if not k>>i&1}
            expected|={((256|1<<i,),k)for k in range(256)if not k>>i&1 and 1<=k.bit_count()<=3}
        assert seen==expected
    if checked==1024 and q==2:
        assert seen=={((256,1<<i),k)for i in range(8)for k in range(256)if not k>>i&1}
    print('PASS',checked,'exact',n,'variable copy extensions, including every elemental inequality and complete copy constraints.')

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('path');main(parser.parse_args().path)
