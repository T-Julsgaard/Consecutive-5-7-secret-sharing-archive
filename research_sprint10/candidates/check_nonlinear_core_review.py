"""Independent exhaustive review of the proposed 3-share nonlinear core.

This checker imports no construction/checking implementation. Source tuples are
enumerated explicitly, and all projection laws use integer multiplicities.
"""
from collections import Counter, defaultdict, deque
from itertools import product
from fractions import Fraction
from pathlib import Path
import json


def projection(rows, coords):
    return Counter(tuple(row[i] for i in coords) for row in rows)


def rank_of_uniform_law(rows, coords):
    counts = projection(rows, coords)
    assert len(set(counts.values())) == 1
    size = len(counts)
    assert size & (size-1) == 0
    return size.bit_length()-1


def independently_check(m):
    rows=[]
    for secret,c,k,i,j in product(range(m),range(m),range(2),range(2),range(2)):
        jump = j+1 if m==4 else 1
        t=(c,k)
        u=((secret-c)%m,i)
        v=((secret-c-k*jump)%m,j)
        rows.append((secret,u,v,t))
    assert len(rows)==len(set(rows))
    n=len(rows)
    h={mask:rank_of_uniform_law(rows,[i for i in range(4) if mask>>i&1])
       for mask in range(16)}
    # Independent direct privacy and decoder checks; no entropy approximation.
    s=projection(rows,[0]); u=projection(rows,[1]); v=projection(rows,[2]); t=projection(rows,[3])
    uv=projection(rows,[1,2]); ut=projection(rows,[1,3]); vt=projection(rows,[2,3])
    suv=projection(rows,[0,1,2]); st=projection(rows,[0,3])
    stu=projection(rows,[0,3,1]); stv=projection(rows,[0,3,2])
    for (ss,uu,vv),q in suv.items():
        assert q*n==s[ss,]*uv[uu,vv]
    for (uu,tt),q in ut.items():
        assert q*n==u[uu,]*t[tt,]
    for (vv,tt),q in vt.items():
        assert q*n==v[vv,]*t[tt,]
    for ss,uu,vv,tt in rows:
        assert suv[ss,uu,vv]==1  # SUV uniquely determines T and source row
        assert (uu[0]+tt[0])%m==ss
        jump=vv[1]+1 if m==4 else 1
        assert (vv[0]+tt[0]+tt[1]*jump)%m==ss
        assert st[ss,tt]==stu[ss,tt,uu]*stv[ss,tt,vv]  # full row mass=1
    # Support graph on separate U and V vertex copies.
    adj=defaultdict(set)
    for uu,vv in uv:
        a=('U',uu); b=('V',vv)
        adj[a].add(b); adj[b].add(a)
    seen=set(); todo=deque([next(iter(adj))])
    while todo:
        vertex=todo.popleft()
        if vertex not in seen:
            seen.add(vertex); todo.extend(adj[vertex]-seen)
    assert len(seen)==len(adj)
    expected = {4:[2,3,3,3,5,6,6,7],2:[1,2,2,2,4,4,4,5]}[m]
    assert [h[k] for k in [1,2,4,8,6,10,12,15]]==expected
    return dict(m=m,rows=n,entropy_bits={str(k):v for k,v in h.items()},
        uv_support_connected=True,uv_vertices=len(adj),uv_edges=len(uv),
        I_U_V_bits=h[2]+h[4]-h[6],
        scope='Perfect three-participant access {UT,VT}; no W or cyclic completion.')


def main():
    block4=independently_check(4); block2=independently_check(2)
    tensor={k:16*block4['entropy_bits'][k]+block2['entropy_bits'][k]
            for k in block4['entropy_bits']}
    assert [tensor[str(k)] for k in [1,2,4,8,6,10,12,15]]==[33,50,50,50,84,100,100,117]
    target=json.loads(Path(__file__).with_name('local_profile.json').read_text())['profile']
    for core_mask in range(16):
        local_mask=sum(new for bit,new in [(1,16),(2,1),(4,2),(8,4)] if core_mask&bit)
        assert Fraction(tensor[str(core_mask)],33)==Fraction(target[str(local_mask)])
    out=dict(verified=True,blocks=[block4,block2],
        tensor_multiplicities=[16,1],tensor_entropy_bits=tensor,
        tensor_connectivity='Proved by two-step walks with backtracking in other factors; not enumerated.',
        scope='Exact endpoint S,U,V,T marginal only. No W or full cyclic scheme.')
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
