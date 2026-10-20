"""Exact alternative endpoint marginal with larger minimal decoder statistics.

This provides no fourth share. It tests the proposed extraction of a
secret-entropy deterministic statistic from either U or V, while keeping
the actual endpoint S,U,V,T marginal and its conditional-independence rules.
"""
from collections import Counter, defaultdict, deque
from itertools import product
from pathlib import Path
import json


def counts(rows, coords):
    return Counter(tuple(row[i] for i in coords) for row in rows)


def block(m, variant):
    rows=[]
    for s,c,k,i,j in product(range(m),range(m),range(2),range(2),range(2)):
        if variant:
            u=((s-c-i*k)%m,i)
            v=((s-c-(2+j)*k)%m,j)
        else:
            u=((s-c)%m,i)
            v=((s-c-k)%m,j)
        rows.append((s,u,v,(c,k)))
    assert len(set(rows))==len(rows)
    n=len(rows)
    h={}
    for mask in range(16):
        p=counts(rows,[i for i in range(4) if mask>>i&1])
        assert len(set(p.values()))==1
        size=len(p); assert size&(size-1)==0
        h[mask]=size.bit_length()-1
    s_count=counts(rows,[0]);u_count=counts(rows,[1]);v_count=counts(rows,[2]);t_count=counts(rows,[3])
    uv=counts(rows,[1,2]);ut=counts(rows,[1,3]);vt=counts(rows,[2,3]);suv=counts(rows,[0,1,2])
    st=counts(rows,[0,3]);stu=counts(rows,[0,3,1]);stv=counts(rows,[0,3,2])
    for s,u,v,t in rows:
        assert suv[s,u,v]*n==s_count[s,]*uv[u,v]
        assert ut[u,t]*n==u_count[u,]*t_count[t,]
        assert vt[v,t]*n==v_count[v,]*t_count[t,]
        assert st[s,t]==stu[s,t,u]*stv[s,t,v]
        assert suv[s,u,v]==1
        c,k=t
        assert (u[0]+c+(u[1]*k if variant else 0))%m==s
        assert (v[0]+c+((2+v[1])*k if variant else k))%m==s
    # Canonical exact decoding statistic: the whole row of the decoder table.
    # Independence ensures every pair (share,t) occurs, so no entries are arbitrary.
    t_values=sorted({t for s,u,v,t in rows})
    decoder_classes={}
    for coord in [1,2]:
        decoder={}
        for row in rows:
            key=(row[coord],row[3])
            assert key not in decoder or decoder[key]==row[0]
            decoder[key]=row[0]
        classes=Counter()
        for row in rows:
            signature=tuple(decoder[row[coord],t] for t in t_values)
            classes[signature]+=1
        assert len(set(classes.values()))==1
        size=len(classes); assert size&(size-1)==0
        decoder_classes['U' if coord==1 else 'V']=dict(
            class_count=size,entropy_bits=size.bit_length()-1)
    adj=defaultdict(set)
    for u,v in uv:
        adj['U',u].add(('V',v));adj['V',v].add(('U',u))
    seen=set();todo=deque([next(iter(adj))])
    while todo:
        a=todo.popleft()
        if a not in seen:
            seen.add(a);todo.extend(adj[a]-seen)
    assert len(seen)==len(adj)
    return dict(m=m,variant=variant,outcomes=n,profile_bits={str(k):v for k,v in h.items()},
        decoder_statistics=decoder_classes,UV_support_connected=True,
        scope='Actual three-share core only. No W is constructed.')


def main():
    four=block(4,True);two=block(2,False)
    assert four['decoder_statistics']['U']['entropy_bits']==3
    assert four['decoder_statistics']['V']['entropy_bits']==3
    assert two['decoder_statistics']['U']['entropy_bits']==1
    assert two['decoder_statistics']['V']['entropy_bits']==1
    combined={k:16*four['profile_bits'][k]+two['profile_bits'][k] for k in four['profile_bits']}
    root=Path(__file__).resolve().parents[2]
    target=json.loads((root/'research_sprint10/candidates/local_profile.json').read_text())['profile']
    from fractions import Fraction as F
    for mask in range(16):
        local=sum(new for bit,new in [(1,16),(2,1),(4,2),(8,4)] if mask&bit)
        assert F(combined[str(mask)],33)==F(target[str(local)])
    out=dict(verified=True,blocks=[four,two],tensor_multiplicities=[16,1],
        tensor_profile_bits=combined,
        tensor_minimal_decoder_statistic_bits=dict(U=49,V=49),
        secret_bits=33,
        scope='Counterexample to extracting A=f(U) or f(V) with HA=HS and S recoverable from AT '
              'using this exact three-share marginal alone. No counterexample to Q; a separate checker supplies a valid fourth share.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
