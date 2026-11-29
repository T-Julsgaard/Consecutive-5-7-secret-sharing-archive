"""Explore weighted cyclic covers from explicit Gharahi--Khazaei pieces.

Source: Optimal Linear Secret Sharing Schemes for Graph Access Structures on
Six Participants, https://eprint.iacr.org/2017/1232.pdf, Figs 2,3; Table 5; Fig 6.
Rank arithmetic is implemented independently here to recover pair leak profiles.
"""
import ast
import itertools
import json
from fractions import Fraction as F
from pathlib import Path
from leaky_multipartite import representatives

def rank(rows,p=101):
    a=[list(x) for x in rows]
    if not a:return 0
    r=0
    for c in range(len(a[0])):
        k=next((k for k in range(r,len(a)) if a[k][c]%p),None)
        if k is None:continue
        a[r],a[k]=a[k],a[r]
        inv=pow(a[r][c]%p,-1,p); a[r]=[x*inv%p for x in a[r]]
        for k in range(len(a)):
            if k!=r:
                t=a[k][c]%p;a[k]=[(x-t*y)%p for x,y in zip(a[k],a[r])]
        r+=1
        if r==len(a):break
    return r

def expression(text,d,r):
    names=[f's{i+1}' for i in range(d)]+[f'r{i+1}' for i in range(r)]
    def parse(node):
        if isinstance(node,ast.Name):return [int(x==node.id) for x in names]
        if isinstance(node,ast.BinOp) and isinstance(node.op,(ast.Add,ast.Sub)):
            a,b=parse(node.left),parse(node.right); sign=1 if isinstance(node.op,ast.Add) else -1
            return [x+sign*y for x,y in zip(a,b)]
        if isinstance(node,ast.BinOp) and isinstance(node.op,ast.Mult) and isinstance(node.left,ast.Constant):
            return [node.left.value*x for x in parse(node.right)]
        raise ValueError(ast.dump(node))
    return parse(ast.parse(text,mode='eval').body)

SCHEMES=[
    ('fig2',1,2,[['r1+s1'],['r1'],['r1-s1','r2+s1'],['r2'],['r2+s1'],['r1','r2']]),
    ('fig3',1,2,[['r1+s1','r2+s1'],['r1'],['r1+s1'],['r1','r2'],['r2+s1'],['r2']]),
    ('table5_I',2,4,[['r1+2*s1+s2','r2-r3','r4'],['r1','r3+s1','r2+r4-s1'],
                       ['r3','r1+r2+r4+2*s1+s2'],['r2+s1','r3+s1'],['r2','r4'],['r1+s1','r2+s1','r4+s2']]),
    ('table5_II',2,4,[['r1+2*s1+s2','r2-r3','r4'],['r2-s1','r3-s2','r4+s2'],['r2','r4'],
                        ['r2+s1','r3+s1'],['r3','r1+r2+r4+2*s1+s2'],['r1','r3+s1','r2+r4']]),
    ('table5_III',2,4,[['r1+2*s1+s2','r2-r3','r4'],['r1','r3+s1','r2+r4'],
                         ['r3','r1+r2+r4+2*s1+s2'],['r2-s1','r3+s1'],['r2','r4'],['r2+s1+s2','r3','r4+s2']]),
    ('fig6',2,5,[['r1+s1','r2','r4'],['r1+r3','r2+r3+s1','r4+s2'],['r2+s2','r1+s2','r5'],
                   ['r1+r2+s1','r3','r5+s2'],['r2','r3+s1','r5+s1'],['r2+s2','r3','r4+s1+s2']]),
]

def piece_profiles():
    result=[]; summary=[]
    for name,d,r,expressions in SCHEMES:
        shares=[[expression(x,d,r) for x in part] for part in expressions]
        assert all(rank(a)==rank([row[d:] for row in a]) for a in shares)
        leaks={}
        for u,v in itertools.combinations(range(6),2):
            rows=shares[u]+shares[v];leaks[u,v]=rank(rows)-rank([x[d:] for x in rows])
        # Fix vertex0 at0; cyclic rotations exhaust the remaining embeddings.
        profiles={}
        for tail in itertools.permutations(range(1,7),5):
            positions=(0,)+tail
            counts=[0,0,0]
            for (u,v),value in leaks.items():
                delta=abs(positions[u]-positions[v]);dist=min(delta,7-delta)
                counts[dist-1]+=value
            key=tuple(counts)
            profiles.setdefault(key,positions)
        cost=sum(rank(a) for a in shares)
        summary.append({'name':name,'secret_dim':d,'random_dim':r,'cost':cost,'pair_leaks':{f'{u}{v}':x for (u,v),x in leaks.items()},'profiles':len(profiles)})
        for counts,positions in profiles.items():
            result.append({'kind':'known-linear-piece','name':name,'cost':cost,'counts':counts,'embedding':positions})
    return result,summary

def optimize():
    ideal=representatives();pieces,summary=piece_profiles(); gs=ideal+pieces
    # Discard duplicate (a2-a1,a3-a1,cost) profiles.
    reduced={}
    for g in gs:
        z,a,b=g['counts'];key=(a-z,b-z,g['cost'])
        reduced.setdefault(key,g)
    gs=list(reduced.values());best=None
    for i,g in enumerate(gs):
        z,a,b=g['counts'];a-=z;b-=z
        if min(a,b)>0:
            x=max(F(1,a),F(1,b));cand=(x*g['cost'],[(i,x)])
            if best is None or cand[0]<best[0]:best=cand
        for j,h in enumerate(gs[:i]):
            t,c,d=h['counts'];c-=t;d-=t;det=a*d-b*c
            if not det:continue
            x,y=F(d-c,det),F(a-b,det)
            if min(x,y)<0:continue
            cand=(x*g['cost']+y*h['cost'],[(i,x),(j,y)])
            if best is None or cand[0]<best[0]:best=cand
    violations=[]
    for g in pieces:
        z,a,b=g['counts'];value=F(3,4)*(a-z)+F(7,8)*(b-z)-g['cost']
        if value>0: violations.append(dict(g,dual_violation=str(value)))
    result={'field_for_rank':101,'optimum':str(best[0]),'distinct_profiles':len(gs),
            'support':[dict(gs[i],weight=str(x)) for i,x in best[1] if x],
            'source_schemes':summary,'baseline_dual_violations':violations}
    print(json.dumps(result,indent=2))
    Path(__file__).with_name('known_pieces_certificate.json').write_text(json.dumps(result,indent=2)+'\n')

if __name__=='__main__': optimize()
