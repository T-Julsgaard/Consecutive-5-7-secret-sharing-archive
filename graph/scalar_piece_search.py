"""Bounded stochastic search for useful scalar/vector weighted-cover pieces.

This is not an exhaustive scheme search. The secret occupies the first d columns;
participants receive arbitrary subspaces of dimension <= max_share, disjoint
from that line. Pair leak is exact. A positive score violates the 13/8 cover
dual and produces a potentially useful new weighted block.
"""
import argparse
import itertools
import json
import random
import time
from pathlib import Path
import numpy as np

def subspaces(n,maxdim,prime=2,secret_dim=1):
    if prime!=2:
        assert secret_dim==1, 'Vector-secret search currently implemented for binary fields only.'
        # Coordinate arithmetic table; vectors are base-p integers, e0=1.
        order=prime**n
        digits=[[v//(prime**i)%prime for i in range(n)] for v in range(order)]
        add=[[sum(((a+b)%prime)*prime**i for i,(a,b) in enumerate(zip(x,y))) for y in digits] for x in digits]
        scalar=[[sum((c*a%prime)*prime**i for i,a in enumerate(x)) for x in digits] for c in range(prime)]
        projective=[v for v in range(1,order) if next(a for a in digits[v] if a)==1]
        spaces={(0,):()};frontier=spaces
        for dim in range(1,maxdim+1):
            nxt={}
            for words,rows in frontier.items():
                for v in projective:
                    if v in words:continue
                    extended=tuple(sorted({add[x][scalar[c][v]] for x in words for c in range(prime)}))
                    if 1 not in extended:nxt.setdefault(extended,rows+(v,))
            spaces.update(nxt);frontier=nxt
        return list(spaces.items())
    spaces={(0,):()}
    frontier={(0,):()}
    for dim in range(1,maxdim+1):
        nxt={}
        for words,rows in frontier.items():
            for v in range(2,1<<n):
                if v in words:continue
                extended=tuple(sorted(set(words)|{x^v for x in words}))
                if any(x in extended for x in range(1,1<<secret_dim)):continue
                if extended not in nxt:nxt[extended]=rows+(v,)
        spaces.update(nxt);frontier=nxt
    return list(spaces.items())

def run(ambient=5,max_share=2,restarts=1000,seed=20261019,prime=2,secret_dim=1):
    rng=random.Random(seed);start=time.time()
    spaces=subspaces(ambient,max_share,prime,secret_dim);q=len(spaces)
    masks=[sum(1<<x for x in words) for words,_ in spaces]
    def complement(x):
        # e0-x, in base-p coordinate representation.
        if prime==2:return x^1
        digits=[x//prime**i%prime for i in range(ambient)]
        return sum(((int(i==0)-a)%prime)*prime**i for i,a in enumerate(digits))
    if secret_dim==1:
        flipped=[sum(1<<complement(x) for x in words) for words,_ in spaces]
        leaks=np.array([[int(bool(a&b)) for b in flipped] for a in masks],dtype=np.int16)
    else:
        assert prime==2 and secret_dim==2
        leaks=np.zeros((q,q),dtype=np.int16)
        # A subspace intersects the 2D secret in 1, 2, or 4 vectors. Count
        # recoverable nonzero secret vectors, then convert 0,1,3 -> rank 0,1,2.
        for secret in (1,2,3):
            flipped=[sum(1<<(x^secret) for x in words) for words,_ in spaces]
            leaks+=np.array([[int(bool(a&b)) for b in flipped] for a in masks],dtype=np.int16)
        leaks[leaks==3]=2
    costs=np.array([len(rows) for _,rows in spaces],dtype=np.int16)
    coeff=np.zeros((7,7),dtype=np.int16)
    for i,j in itertools.combinations(range(7),2):
        dist=min(j-i,7-j+i);coeff[i,j]=coeff[j,i]={1:-13,2:6,3:7}[dist]
    def score(state):
        return sum(int(coeff[i,j]*leaks[state[i],state[j]]) for i,j in itertools.combinations(range(7),2))-8*sum(int(costs[x]) for x in state)
    best_score=-1000;best=None;updates=0
    lookup={words:i for i,(words,_) in enumerate(spaces)}
    if secret_dim==1:
        line0=tuple(c*prime for c in range(prime))
        line1=tuple(c*(prime+1) for c in range(prime))
    else:
        line0=(0,4,8,12);line1=(0,5,10,15)
    ideal_seed=[lookup[line0],lookup[line0],0,lookup[line1],lookup[line1],lookup[line1],0]
    for restart in range(restarts):
        state=[rng.randrange(q) for _ in range(7)] if restart%2 else list(ideal_seed)
        if restart%2==0:
            for _ in range(rng.randrange(1,5)):state[rng.randrange(7)]=rng.randrange(q)
        # Randomized exact coordinate ascent, allowing zero-score plateau moves.
        for sweep in range(60):
            order=list(range(7));rng.shuffle(order);changed=False
            for i in order:
                values=-8*costs.copy()
                for j in range(7):
                    if j!=i:values+=coeff[i,j]*leaks[:,state[j]]
                maximum=int(values.max())
                choices=np.flatnonzero(values==maximum)
                choice=int(choices[rng.randrange(len(choices))])
                if choice!=state[i]:changed=True;updates+=1
                state[i]=choice
            value=score(state)
            if value>best_score or (value==best_score and sum(costs[x] for x in state)>sum(costs[x] for x in best)):
                best_score=value;best=list(state)
            if value>0:break
            if not changed:break
        if best_score>0:break
    counts=[sum(int(leaks[best[i],best[j]]) for i,j in itertools.combinations(range(7),2) if min(j-i,7-j+i)==dist) for dist in (1,2,3)]
    result=dict(field=prime,secret_dim=secret_dim,ambient=ambient,max_share=max_share,seed=seed,restarts_completed=restart+1,
                allowed_subspaces=q,best_dual_violation_numerator=best_score,denominator=8,
                cost=sum(int(costs[x]) for x in best),counts=counts,
                rows=[list(spaces[x][1]) for x in best],updates=updates,
                elapsed_seconds=round(time.time()-start,3),
                scope='Stochastic coordinate-ascent search only; no global nonexistence conclusion.')
    path=Path(__file__).with_name(f'piece_search_F{prime}_d{secret_dim}_{ambient}_{max_share}.json')
    path.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--ambient',type=int,default=5)
    parser.add_argument('--max-share',type=int,default=2);parser.add_argument('--restarts',type=int,default=1000)
    parser.add_argument('--seed',type=int,default=20261019);parser.add_argument('--field',type=int,default=2)
    parser.add_argument('--secret-dim',type=int,default=1);args=parser.parse_args()
    run(args.ambient,args.max_share,args.restarts,args.seed,args.field,args.secret_dim)
