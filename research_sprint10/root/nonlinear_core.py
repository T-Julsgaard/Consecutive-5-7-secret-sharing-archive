"""An exact nonlinear control for the U,V,T,S endpoint marginal.

Enumerates only 128 and 32 equally likely elementary outcomes. Independent
products reproduce the 2**117-outcome marginal without enumerating it.
Does not construct W or a seven-participant cyclic scheme.
"""
from collections import Counter, defaultdict, deque
from fractions import Fraction
from itertools import product
from pathlib import Path
import json

OUT=Path(__file__).with_suffix('.json')
ROOT=Path(__file__).resolve().parents[2]


def outcomes(m):
    assert m in (2,4)
    return [(((s-c)%m,i),((s-c-k*(1+j if m==4 else 1))%m,j),(c,k),s)
            for s,c,k,i,j in product(range(m),range(m),range(2),range(2),range(2))]


def projection(data,mask):
    return Counter(tuple(row[i] for i in range(4) if mask>>i&1) for row in data)


def exponent(n):
    assert n>0 and n&(n-1)==0
    return n.bit_length()-1


def profile(data):
    result=[]
    for mask in range(16):
        counts=projection(data,mask)
        assert len(set(counts.values()))==1, ('nonuniform projection',mask)
        result.append(exponent(len(counts)))
    return result


def independent(data,left,right,condition=0):
    # Use direct rows to avoid any mask-order convention in conditional products.
    key=lambda r,m:tuple(r[i] for i in range(4) if m>>i&1)
    lc=Counter((key(r,left),key(r,condition)) for r in data)
    rc=Counter((key(r,right),key(r,condition)) for r in data)
    cc=Counter(key(r,condition) for r in data)
    abc=Counter((key(r,left),key(r,right),key(r,condition)) for r in data)
    return all(abc[(a,b,c)]*cc[c]==lc[(a,c)]*rc[(b,c)]
               for a,c in lc for b,cb in rc if cb==c)


def deterministic(data,target,given):
    seen={}
    for row in data:
        g=tuple(row[i] for i in range(4) if given>>i&1)
        t=tuple(row[i] for i in range(4) if target>>i&1)
        if g in seen and seen[g]!=t:
            return False
        seen[g]=t
    return True


def components(data):
    graph=defaultdict(set)
    for u,v,t,s in data:
        a,b=(0,u),(1,v)
        graph[a].add(b)
        graph[b].add(a)
    unseen=set(graph)
    sizes=[]
    while unseen:
        start=unseen.pop()
        todo=deque([start]);size=0
        while todo:
            x=todo.popleft();size+=1
            for y in graph[x]&unseen:
                unseen.remove(y);todo.append(y)
        sizes.append(size)
    return sizes


def check_block(m):
    data=outcomes(m)
    h=profile(data)
    assert independent(data,8,3) # S independent of (U,V).
    assert independent(data,1,4) and independent(data,2,4)
    assert independent(data,1,2,12) # U independent V given (T,S).
    assert deterministic(data,8,5) and deterministic(data,8,6)
    assert deterministic(data,4,11) # (S,U,V) determines T.
    sizes=components(data)
    assert len(sizes)==1
    return dict(m=m,outcomes=len(data),profile_bits=h,UV_support_components=sizes,
                I_U_V_bits=h[1]+h[2]-h[3])


def main():
    blocks={m:check_block(m) for m in [2,4]}
    combined=[16*blocks[4]['profile_bits'][i]+blocks[2]['profile_bits'][i]
              for i in range(16)]
    local=json.loads((ROOT/'research_sprint10/candidates/local_profile.json').read_text())['profile']
    # Four-label order U,V,T,S maps to five-label U,V,T,W,S with W absent.
    for m in range(16):
        full=(m&7)|(16 if m&8 else 0)
        assert combined[m]==33*Fraction(local[str(full)])
    assert combined[1]+combined[2]-combined[3]==16
    assert combined[8]==33 and combined[1]==combined[2]==combined[4]==50
    result=dict(verified=True,block_controls=blocks,product='16 independent m=4 blocks and one m=2 block',
                profile_bits=combined,secret_bits=33,share_bits=50,total_bits=117,
                UV_mutual_information_bits=16,
                UV_common_function='constant only: each support graph connected, as is their bipartite product',
                scope='Actual finite nonlinear U,V,T,S marginal only. No W variable, no cyclic scheme, no bound improvement.')
    OUT.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ['block_controls','profile_bits']},indent=2))


if __name__=='__main__':
    main()
