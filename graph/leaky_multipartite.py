"""Exact cyclic (lambda,omega)-cover search using multipartite ideal pieces.

Pieces may authorize forbidden adjacent pairs; ramp outer coding subtracts
their coverage from the covered authorized pairs. Includes singleton OR pieces.
"""
from fractions import Fraction as F
from itertools import combinations
import json
from pathlib import Path
from multipartite import partitions, rotate

def representatives():
    found={}
    for mask in range(1<<7):
        verts=[v for v in range(7) if mask>>v&1]
        for parts in partitions(verts):
            if len(parts)<2:continue
            cp=min(rotate(parts,k) for k in range(7))
            if cp in found:continue
            edges=[(u,v) for a,b in combinations(cp,2) for u in a for v in b]
            counts=[sum(min((u-v)%7,(v-u)%7)==d for u,v in edges) for d in (1,2,3)]
            found[cp]={'kind':'multipartite','parts':cp,'cost':len(verts),'counts':counts}
    # OR singleton pieces are ideal and can coexist with other components only
    # at positive cost; enumerate all subsets, including singleton secret copies.
    for mask in range(1,1<<7):
        verts=[v for v in range(7) if mask>>v&1]
        canon=min(sum(1<<((v+k)%7) for v in verts) for k in range(7))
        key=('singletons',canon)
        if key in found:continue
        counts=[sum(u in verts or v in verts for u in range(7) for v in range(u+1,7) if min(v-u,7-v+u)==d) for d in (1,2,3)]
        found[key]={'kind':'singletons','vertices':verts,'cost':len(verts),'counts':counts}
    return list(found.values())

def optimize():
    gs=representatives(); best=None
    for i,g in enumerate(gs):
        z,a,b=g['counts']; a-=z;b-=z
        if a>0 and b>0:
            x=max(F(1,a),F(1,b)); cand=(x*g['cost'],[(i,x)])
            if best is None or cand[0]<best[0]: best=cand
        for j,h in enumerate(gs[:i]):
            t,c,d=h['counts'];c-=t;d-=t
            det=a*d-b*c
            if not det:continue
            x,y=F(d-c,det),F(a-b,det)
            if min(x,y)<0:continue
            cand=(x*g['cost']+y*h['cost'],[(i,x),(j,y)])
            if best is None or cand[0]<best[0]:best=cand
    result={'optimum':str(best[0]),'representatives':len(gs),
            'support':[dict(gs[i],weight=str(x)) for i,x in best[1] if x]}
    # Reuse the known multipartite dual, now check the expanded dictionary.
    x,y=F(3,4),F(7,8)
    assert all(x*(g['counts'][1]-g['counts'][0])+y*(g['counts'][2]-g['counts'][0])<=g['cost'] for g in gs)
    assert best[0]==x+y
    result['dual']=[str(x),str(y)]
    print(json.dumps(result,indent=2))
    Path(__file__).with_name('leaky_multipartite_certificate.json').write_text(json.dumps(result,indent=2)+'\n')

if __name__=='__main__':optimize()
