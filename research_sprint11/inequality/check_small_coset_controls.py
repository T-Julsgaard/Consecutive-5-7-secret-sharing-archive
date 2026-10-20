"""Bounded exact counterexample controls for Q using uniform group cosets.

Searches S3 and S4 only. All tested sources are genuine uniform distributions;
privacy, decoding, completion, and conditional independence are checked by
integer subgroup cardinalities. Absence is not a bound for other sources.
"""
from collections import deque
from itertools import permutations
from pathlib import Path
import json
import time


def group_table(degree):
    perms=list(permutations(range(degree)))
    index={p:i for i,p in enumerate(perms)}
    table=[[index[tuple(a[b[k]] for k in range(degree))] for b in perms] for a in perms]
    identity=index[tuple(range(degree))]
    return perms,table,identity


def enumerate_subgroups(table,identity):
    n=len(table)
    def generated(group,g):
        generators=[j for j in range(n) if group>>j&1]+[g]
        found=1<<identity
        todo=deque([identity])
        while todo:
            a=todo.popleft()
            for b in generators:
                c=table[a][b]
                if not (found>>c&1):
                    found|=1<<c
                    todo.append(c)
        return found
    groups={1<<identity}
    todo=deque(groups)
    while todo:
        group=todo.popleft()
        for g in range(n):
            if not group>>g&1:
                new=generated(group,g)
                if new not in groups:
                    groups.add(new);todo.append(new)
    return sorted(groups,key=lambda a:(a.bit_count(),a))


def audit_group(degree):
    perms,table,identity=group_table(degree)
    groups=enumerate_subgroups(table,identity)
    n=len(perms); allbits=(1<<n)-1
    assert len(groups)=={3:6,4:30}[degree]
    # Every returned set is separately checked to be a subgroup.
    for group in groups:
        assert group>>identity&1
        elems=[i for i in range(n) if group>>i&1]
        assert all(group>>table[a][b]&1 for a in elems for b in elems)
    def independent(a,b):
        return n*(a&b).bit_count()==a.bit_count()*b.bit_count()
    def subset(a,b):
        return a&b==a
    cores=[]
    witnesses=[]
    completed=0; zero=0; strict=0
    for s in groups:
        if s==allbits:
            continue
        for u in groups:
            for v in groups:
                uv=u&v
                if not independent(s,uv):
                    continue
                for t in groups:
                    if not independent(u,t) or not independent(v,t):
                        continue
                    if not subset(u&t,s) or not subset(v&t,s):
                        continue
                    k=s&uv
                    if not subset(k,t):
                        continue
                    st=s&t
                    if st.bit_count()*(st&u&v).bit_count()!=(st&u).bit_count()*(st&v).bit_count():
                        continue
                    cores.append((s,u,v,t))
                    for w in groups:
                        if not subset(k,w):
                            continue
                        if not all(independent(s,pair) for pair in [u&w,v&w,t&w]):
                            continue
                        if not subset(u&v&w,s):
                            continue
                        if not all(s&pair==k for pair in [u&w,v&w,t&w]):
                            continue
                        # All private-pair completions agree with the full kernel.
                        assert s&u&v&t&w==k
                        completed+=1
                        lhs=n*n*uv.bit_count()**2
                        rhs=s.bit_count()*u.bit_count()*v.bit_count()*w.bit_count()
                        if lhs>rhs:
                            witnesses.append(dict(S=s,U=u,V=v,T=t,W=w,
                                subgroup_orders=[g.bit_count() for g in [s,u,v,t,w]],
                                Q_ratio_numerator=lhs,Q_ratio_denominator=rhs))
                        elif lhs==rhs:
                            zero+=1
                        else:
                            strict+=1
    return dict(group='S'+str(degree),group_order=n,subgroup_count=len(groups),
        core_count=len(cores),completed_ordered_subgroup_tuples=completed,
        Q_equality_tuples=zero,Q_strict_satisfaction_tuples=strict,
        Q_violations=witnesses,
        scope='All ordered subgroup tuples in this group only; uniform left-coset source.')


def main():
    start=time.monotonic()
    results=[audit_group(3),audit_group(4)]
    # Positive control from the binary local completion, checked as coset
    # kernels of F2^5, without enumerating that group's subgroup tuples.
    def kernel(forms):
        return sum(1<<x for x in range(32) if all((a&x).bit_count()%2==0 for a in forms))
    s,u,v,t,w=[kernel(forms) for forms in [[1],[3,8],[7,16],[2,4],[13,20]]]
    def ind(a,b):
        return 32*(a&b).bit_count()==a.bit_count()*b.bit_count()
    k=s&u&v
    assert all(ind(s,p) and s&p==k for p in [u&v,u&w,v&w,t&w])
    assert all(p&s==p for p in [u&t,v&t,u&v&w])
    assert ind(u,t) and ind(v,t)
    st=s&t
    assert st.bit_count()*(st&u&v).bit_count()==(st&u).bit_count()*(st&v).bit_count()
    assert s&u&v&t&w==k
    lhs=32*32*(u&v).bit_count()**2
    rhs=s.bit_count()*u.bit_count()*v.bit_count()*w.bit_count()
    assert lhs<rhs
    out=dict(verified=True,results=results,
        positive_control=dict(group='F2^5',forms=dict(S=[1],U=[3,8],V=[7,16],T=[2,4],W=[13,20]),
            all_premises=True,Q_ratio_numerator=lhs,Q_ratio_denominator=rhs,
            note='One known source only; no search over subgroups of F2^5.'),
        elapsed_seconds=round(time.monotonic()-start,6),
        scope='A negative result excludes only these two finite-group controls, not arbitrary coset sources, '
              'nonlinear distributions, or almost-entropic profiles.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
