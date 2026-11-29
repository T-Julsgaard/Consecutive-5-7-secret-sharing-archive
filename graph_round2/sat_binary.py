"""Bounded exact F2 construction search with existential linear witnesses.

Privacy on adjacent pairs: A_v=B_v T_e for each endpoint v of e.
Reconstruction on graph edges: a linear combination of their rows equals each
secret unit vector. Thus every SAT result is an exact candidate; UNSAT only
excludes the stated dimensions/gauge. The default full-anchor gauge assumes
one forbidden pair spans the entire random row space.
"""
import argparse
import json
from pathlib import Path
import sys
import time
sys.path.insert(0,str(Path(__file__).with_name('.deps')))
import z3

def xor_terms(values,width):
    result=z3.BitVecVal(0,width)
    for value in values:result=result^value
    return result

def build(d,r,sizes,edges=None,full_anchor=True,seed=1,timeout=120,neighbor_intersection=None):
    n=len(sizes)
    edges=edges or [(i,j) for i in range(n) for j in range(i+1,n) if min(j-i,n-j+i)>1]
    forbidden=[(i,j) for i in range(n) for j in range(i+1,n) if (i,j) not in edges]
    solver=z3.Solver();solver.set(timeout=int(timeout*1000),random_seed=seed)
    aa=[[z3.BitVec(f'A_{v}_{i}',d) for i in range(sizes[v])] for v in range(n)]
    bb=[[z3.BitVec(f'B_{v}_{i}',r) for i in range(sizes[v])] for v in range(n)]
    rows=[[z3.Concat(b,a) for a,b in zip(aa[v],bb[v])] for v in range(n)]
    for e,(u,v) in enumerate(forbidden):
        tt=[z3.BitVec(f'T_{e}_{k}',d) for k in range(r)]
        for endpoint in (u,v):
            for a,b in zip(aa[endpoint],bb[endpoint]):
                solver.add(a==xor_terms([z3.If(z3.Extract(k,k,b)==1,tt[k],z3.BitVecVal(0,d)) for k in range(r)],d))
    for e,(u,v) in enumerate(edges):
        joined=rows[u]+rows[v]
        for secret in range(d):
            cc=z3.BitVec(f'C_{e}_{secret}',len(joined))
            solver.add(xor_terms([z3.If(z3.Extract(k,k,cc)==1,row,z3.BitVecVal(0,d+r)) for k,row in enumerate(joined)],d+r)==(1<<secret))
    if full_anchor:
        assert (0,1) in forbidden
        overlap=sizes[0]+sizes[1]-r
        assert 0<=overlap<=min(sizes[:2])
        for a in aa[0]+aa[1]:solver.add(a==0)
        indices=[list(range(sizes[0])),list(range(sizes[0]-overlap,r))]
        for v in (0,1):
            assert len(indices[v])==sizes[v]
            for b,i in zip(bb[v],indices[v]):solver.add(b==(1<<i))
        # Each other vertex authorized with a pure-random anchor has full
        # secret projection, so its row basis can normalize A to [I_d;0].
        for v in range(2,n):
            if (0,v) in edges or (1,v) in edges:
                assert sizes[v]>=d
                for row,a in enumerate(aa[v]):solver.add(a==(1<<row if row<d else 0))
    if neighbor_intersection is not None:
        assert d==3 and r==8 and sizes[:3]==(4,5,5) and full_anchor
        assert neighbor_intersection in (0,1)
        # Complete residual gauge for U2: see notes/graph_round2.md.
        b2=[0,1,2]+([3,4] if neighbor_intersection else [4,5])
        for b,index in zip(bb[2],b2):solver.add(b==(1<<index))
    return solver,rows,edges

def run(d=3,r=8,sizes=(4,5,5,5,5,5,5),timeout=120,seed=1,full_anchor=True,test=False,neighbor_intersection=None,seed_piece=None,free_vertices=None):
    start=time.time();edges=None
    if test:
        d,r,sizes=1,1,(1,1,0,1,1,1,0)
        edges=[(i,j) for i in (0,1) for j in (3,4,5)]
    fixed=None
    if seed_piece:
        fixed=json.loads(Path(seed_piece).read_text());assert fixed['field']==2
        d,r=fixed['secret_dim'],fixed['random_dim'];sizes=tuple(map(len,fixed['shares']))
        full_anchor=False
    solver,rows,edges=build(d,r,sizes,edges,full_anchor,seed,timeout,neighbor_intersection)
    if fixed is not None:
        free_vertices=set(free_vertices or ())
        for v in range(7):
            if v not in free_vertices:
                for symbolic,actual in zip(rows[v],fixed['shares'][v]):
                    solver.add(symbolic==sum(int(x)<<c for c,x in enumerate(actual)))
    build_seconds=time.time()-start;answer=solver.check()
    result={'field':2,'secret_dim':d,'random_dim':r,'share_caps':sizes,'timeout_seconds':timeout,
            'seed':seed,'full_anchor_random_span':full_anchor,'neighbor_intersection':neighbor_intersection,'answer':str(answer),
            'build_seconds':round(build_seconds,3),'total_seconds':round(time.time()-start,3),
            'constraints':len(solver.assertions()),'solver':z3.get_version_string(),
            'seed_piece':str(seed_piece) if seed_piece else None,'free_vertices':sorted(free_vertices) if free_vertices is not None else None,
            'reason_unknown':solver.reason_unknown() if answer==z3.unknown else None,
            'scope':'Existential exact finite-field matrix search. Full-anchor gauge additionally assumes forbidden pair(0,1) spans the random row space.'}
    stem='test' if test else f'd{d}_r{r}_m'+''.join(map(str,sizes))+f'_seed{seed}_anchor{int(full_anchor)}'
    if neighbor_intersection is not None:stem+=f'_neighbor{neighbor_intersection}'
    if seed_piece:stem+='_repair'+''.join(map(str,sorted(free_vertices)))
    path=Path(__file__).with_name('sat_'+stem+'.json')
    if answer==z3.sat:
        model=solver.model()
        matrices=[[[int(model.eval(row,model_completion=True).as_long()>>c&1) for c in range(d+r)] for row in block] for block in rows]
        candidate={'name':'SAT binary '+stem,'field':2,'secret_dim':d,'random_dim':r,
                   'shares':matrices,'minimal_authorized':[(1<<u)|(1<<v) for u,v in edges]}
        candidate_path=path.with_name(path.stem+'_candidate.json')
        candidate_path.write_text(json.dumps(candidate,indent=2)+'\n');result['candidate']=candidate_path.name
    path.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2),flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--secret-dim',type=int,default=3)
    parser.add_argument('--random-dim',type=int,default=8);parser.add_argument('--sizes',default='4,5,5,5,5,5,5')
    parser.add_argument('--seconds',type=int,default=120);parser.add_argument('--seed',type=int,default=1)
    parser.add_argument('--no-anchor',action='store_true');parser.add_argument('--test',action='store_true')
    parser.add_argument('--neighbor-intersection',type=int)
    parser.add_argument('--seed-piece');parser.add_argument('--free-vertices');args=parser.parse_args()
    run(args.secret_dim,args.random_dim,tuple(map(int,args.sizes.split(','))),args.seconds,args.seed,not args.no_anchor,args.test,args.neighbor_intersection,
        args.seed_piece,tuple(map(int,args.free_vertices.split(','))) if args.free_vertices else None)
