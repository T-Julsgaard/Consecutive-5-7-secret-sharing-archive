"""Bounded binary vector-secret weighted-piece search, without a subspace pool.

The secret is the first d coordinates. Each participant row space projects
injectively onto the random coordinates, enforcing exact singleton secrecy.
Search uses direct row-space mutations and annealing; no nonexistence claim.
"""
import argparse
from functools import lru_cache
import json
import math
from pathlib import Path
import random
import time

def normalize(rows,d):
    pivots={}
    for row in rows:
        x=int(row)
        for pivot in sorted(pivots,reverse=True):
            if x>>pivot&1:x^=pivots[pivot]
        if not x:continue
        random_part=x>>d
        if not random_part:return None
        pivot=x.bit_length()-1
        for old in list(pivots):
            if pivots[old]>>pivot&1:pivots[old]^=x
        pivots[pivot]=x
    return tuple(pivots[p] for p in sorted(pivots,reverse=True))

class Space:
    __slots__=('rows','words','shifts')
    def __init__(self,rows,d,n,low_masks):
        self.rows=rows;words=[0]
        for row in rows:words += [x^row for x in words]
        self.words=words
        shifts=[sum(1<<x for x in words)]
        for bit in range(d):
            step=1<<bit;low=low_masks[bit]
            shifts += [((value&low)<<step)|((value>>step)&low) for value in shifts]
        self.shifts=tuple(shifts)

def pair_information(a,b):
    mask=a.shifts[0]
    hits=sum(bool(mask&shift) for shift in b.shifts)
    assert hits and not hits&(hits-1)
    return hits.bit_length()-1

def field_multiply2(value,d):
    polynomial={2:0b111,3:0b1011,4:0b10011,5:0b100101,6:0b1000011}[d]
    value<<=1
    return value^polynomial if value>>d else value

def seeds(d,r):
    zero=[[] for _ in range(7)]
    b=[list(x) for x in zero]
    for v in (0,1):b[v]=[1<<(d+k) for k in range(d)]
    for v in (3,4,5):b[v]=[(1<<(d+k))|(1<<k) for k in range(d)]
    result=[b]
    t=[list(x) for x in zero]
    t[0]=[1<<(d+k) for k in range(d)]
    t[2]=[(1<<(d+k))|(1<<k) for k in range(d)]
    alpha=[field_multiply2(1<<j,d) for j in range(d)]
    for v in (4,5):
        t[v]=[(1<<(d+k))|sum((1<<j) for j in range(d) if alpha[j]>>k&1) for k in range(d)]
    result.append(t)
    previous=Path(__file__).resolve().parents[1]/'graph'/'piece_search_F2_d2_6_3.json'
    if previous.exists() and d>=3:
        old=json.loads(previous.read_text())['rows'];mixed=[[] for _ in range(7)]
        copies=d//2
        for copy in range(copies):
            if 4*(copy+1)>r:break
            for v in range(7):
                mixed[v] += [((row&3)<<(2*copy))|((row>>2)<<(d+4*copy)) for row in old[v]]
        if d%2 and 4*copies<r:
            random_bit=1<<(d+4*copies);secret_bit=1<<(d-1)
            for v in (0,1):mixed[v].append(random_bit)
            for v in (3,4,5):mixed[v].append(random_bit|secret_bit)
        if all(len(x)<=r for x in mixed):result.append(mixed)
    return result

def run(d=3,r=8,max_share=5,seconds=60,seed=20261019,steps=1000000,fixed_sizes=None):
    start=time.monotonic();rng=random.Random(seed);n=d+r
    assert 2<=d<=6 and n<=16 and max_share<=r
    low_masks=[((1<<(1<<n))-1)//((1<<(1<<bit))+1) for bit in range(d)]
    @lru_cache(maxsize=4096)
    def space(rows):return Space(rows,d,n,low_masks)
    coeff=[[0 if i==j else {1:-13,2:6,3:7}[min(abs(i-j),7-abs(i-j))] for j in range(7)] for i in range(7)]
    def score(state):
        return sum(coeff[i][j]*pair_information(state[i],state[j]) for i in range(7) for j in range(i+1,7))-8*sum(len(x.rows) for x in state)
    candidates=seeds(d,r)
    if fixed_sizes:
        assert len(fixed_sizes)==7 and max(fixed_sizes)<=max_share
        for candidate in candidates:
            for v in range(7):
                while len(candidate[v])<fixed_sizes[v]:
                    extended=normalize(candidate[v]+[rng.randrange(1,1<<r)<<d],d)
                    if extended is not None:candidate[v]=list(extended)
                candidate[v]=candidate[v][:fixed_sizes[v]]
    initial=[[space(normalize(rows,d)) for rows in candidate] for candidate in candidates if all(len(rows)<=max_share for rows in candidate)]
    assert initial
    if not fixed_sizes:
        for state in initial:assert score(state)==0
    best=max(initial,key=score);best_score=score(best);accepted=invalid=0;best_updates=[]
    state=list(best);current=best_score;restart=0
    suffix='_fixed'+''.join(map(str,fixed_sizes)) if fixed_sizes else ''
    output=Path(__file__).with_name(f'vector_d{d}_r{r}_m{max_share}_seed{seed}{suffix}.json')
    last_checkpoint=start
    def save(step):
        counts=[sum(pair_information(best[i],best[j]) for i in range(7) for j in range(i+1,7) if min(j-i,7-j+i)==dist) for dist in (1,2,3)]
        matrices=[[[row>>k&1 for k in range(n)] for row in participant.rows] for participant in best]
        record={'kind':'weighted_partial_linear_piece','field':2,'secret_dim':d,'random_dim':r,'fixed_share_sizes':fixed_sizes,
                'max_share':max_share,'seed':seed,'seconds_limit':seconds,'steps_limit':steps,
                'elapsed_seconds':round(time.monotonic()-start,3),'steps_completed':step,'accepted':accepted,'invalid_proposals':invalid,
                'restarts':restart,'best_dual_violation_numerator':best_score,'denominator':8,
                'cost':sum(len(x.rows) for x in best),'counts':counts,'shares':matrices,'row_codes':[list(x.rows) for x in best],
                'best_updates':best_updates,'scope':'Annealed direct subspace mutation; not exhaustive. Positive score would disprove the conjectural cyclic weighted-rank inequality.'}
        output.write_text(json.dumps(record,indent=2)+'\n')
        return record
    for step in range(1,steps+1):
        if step%128==0 and time.monotonic()-start>=seconds:break
        if step%3000==1:
            state=list(initial[rng.randrange(len(initial))]);current=score(state);restart+=1
        progress=(step%3000)/3000
        temperature=6*(1-progress)**2+0.15
        v=rng.randrange(7);rows=list(state[v].rows);action=rng.randrange(10)
        if action==0 and rows and not fixed_sizes:
            rows.pop(rng.randrange(len(rows)))
        elif action<=2 and len(rows)<max_share and not fixed_sizes:
            other=state[rng.randrange(7)]
            row=rng.choice(other.words) if other.rows and rng.randrange(2) else rng.randrange(1,1<<n)
            rows.append(row)
        elif rows:
            index=rng.randrange(len(rows));which=rng.randrange(4)
            if which==0:rows[index]^=rng.randrange(1,1<<d)
            elif which==1:rows[index]^=1<<rng.randrange(n)
            elif which==2:
                other=state[rng.randrange(7)];rows[index]=rng.choice(other.words) if other.rows else rng.randrange(1,1<<n)
            else:rows[index]=rng.randrange(1,1<<n)
        else:
            rows.append(rng.randrange(1,1<<n))
        canonical=normalize(rows,d)
        if canonical is None or len(canonical)>max_share or (fixed_sizes and len(canonical)!=fixed_sizes[v]):
            invalid+=1;continue
        proposed=space(canonical)
        delta=-8*(len(proposed.rows)-len(state[v].rows))
        delta+=sum(coeff[v][j]*(pair_information(proposed,state[j])-pair_information(state[v],state[j])) for j in range(7) if j!=v)
        if delta>=0 or rng.random()<math.exp(delta/temperature):
            state[v]=proposed;current+=delta;accepted+=1
        if current>best_score or (current==best_score and sum(len(x.rows) for x in state)>sum(len(x.rows) for x in best)):
            best=list(state);best_score=current;best_updates.append({'step':step,'score':current,'cost':sum(len(x.rows) for x in best)})
            save(step)
        if best_score>0:break
        now=time.monotonic()
        if now-last_checkpoint>20:save(step);last_checkpoint=now
        if now-start>=seconds:break
    record=save(step)
    print(json.dumps({key:value for key,value in record.items() if key not in ('shares','row_codes','best_updates')},indent=2),flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--secret-dim',type=int,default=3)
    parser.add_argument('--random-dim',type=int,default=8);parser.add_argument('--max-share',type=int,default=5)
    parser.add_argument('--seconds',type=int,default=60);parser.add_argument('--seed',type=int,default=20261019)
    parser.add_argument('--steps',type=int,default=1000000)
    parser.add_argument('--fixed-sizes');args=parser.parse_args()
    run(args.secret_dim,args.random_dim,args.max_share,args.seconds,args.seed,args.steps,
        tuple(map(int,args.fixed_sizes.split(','))) if args.fixed_sizes else None)
