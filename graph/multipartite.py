"""Exact fractional complete-multipartite cover LP for complement(C7).

No numerical optimization dependencies. Enumerate all subgraph part systems, reduce
by rotations, and solve the two-edge-orbit covering LP with exact fractions.
"""
from fractions import Fraction as F
from itertools import combinations
import json
from pathlib import Path

N = 7
EDGES = [(u,v) for u in range(N) for v in range(u+1,N)
         if (v-u)%N not in (1,N-1)]

def partitions(seq):
    if not seq:
        yield ()
    else:
        x, *tail = seq
        for p in partitions(tail):
            yield ((x,),) + p
            for i in range(len(p)):
                yield p[:i] + (tuple(sorted((x,) + p[i])),) + p[i+1:]

def canon(parts):
    return tuple(sorted(tuple(sorted(p)) for p in parts))

def rotate(parts,k):
    return canon(tuple(tuple((x+k)%N for x in p) for p in parts))

def subgraphs():
    found = {}
    for mask in range(1<<N):
        verts = [v for v in range(N) if mask>>v&1]
        for parts in partitions(verts):
            if len(parts)<2:
                continue
            edges = [(u,v) for a,b in combinations(parts,2) for u in a for v in b]
            if any((u-v)%N in (1,N-1) for u,v in edges):
                continue
            cp = min(rotate(parts,k) for k in range(N))
            if cp not in found:
                counts=[sum(min((u-v)%N,(v-u)%N)==dist for u,v in edges) for dist in (2,3)]
                found[cp] = dict(parts=cp, edge_counts=counts, vertices=len(verts))
    return list(found.values())

def optimize():
    gs=subgraphs()
    # A weight here is the total number of rotated copies of a representative;
    # a cyclic average covers edges of distance d with a_d/7 times this weight.
    # Scale weights by 7: constraints sum a_d*w >= 1, cost sum v*w.
    best = None
    for i,g in enumerate(gs):
        a,b=g['edge_counts']
        if a and b:
            w=max(F(1,a),F(1,b))
            cand=(g['vertices']*w,[(i,w)])
            if best is None or cand[0]<best[0]: best=cand
        for j in range(i):
            h=gs[j]; c,d=h['edge_counts']
            det=a*d-b*c
            if not det: continue
            x,y=F(d-c,det),F(a-b,det)
            if min(x,y)<0: continue
            cand=(g['vertices']*x+h['vertices']*y,[(i,x),(j,y)])
            if best is None or cand[0]<best[0]: best=cand
    val,support=best
    # Exact two-dimensional dual vertex enumeration: maximize y2+y3,
    # a*y2+b*y3 <= vertices for every representative.
    dual=[]
    constraints=[(0,1,0),(1,0,0)]+[(g['edge_counts'][0],g['edge_counts'][1],g['vertices']) for g in gs]
    for i,(a,b,c) in enumerate(constraints):
        for d,e,f in constraints[:i]:
            det=a*e-b*d
            if not det:continue
            x,y=F(c*e-b*f,det),F(a*f-c*d,det)
            if min(x,y)>=0 and all(g['edge_counts'][0]*x+g['edge_counts'][1]*y<=g['vertices'] for g in gs):
                dual.append((x+y,x,y))
    dv,x,y=max(dual)
    assert val==dv
    result={'graph':'complement(C7)', 'rotational_representatives':len(gs),
            'optimum':str(val), 'dual_edge_orbit_weights':[str(x),str(y)],
            'support':[dict(gs[i], weight_per_rotated_copy=str(w)) for i,w in support if w],
            'all_subgraph_profiles':sorted(set((g['vertices'],*g['edge_counts']) for g in gs))}
    print(json.dumps(result,indent=2))
    Path(__file__).with_name('multipartite_certificate.json').write_text(json.dumps(result,indent=2)+'\n')
    return result

if __name__=='__main__': optimize()
