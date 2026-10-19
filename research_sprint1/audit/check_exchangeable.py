"""Independent standard-library audit of exchangeable individually tightened sources.

Regenerates the labelled Shannon orbit system without importing the generator.
"""
from fractions import Fraction as F
from pathlib import Path
from itertools import combinations
from collections import defaultdict
import json,sys
REPS=[1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127]
def auth(p):
    return any(all(p>>((s+j)%7)&1 for j in range(5)) for s in range(7))
def canon(p):
    return min(sum(1<<((s+q*i)%7) for i in range(7) if p>>i&1) for s in range(7) for q in(-1,1))
def check(path):
    d=json.loads(Path(path).read_text());m=d['copies'];x=list(map(F,d['primal']));idx={tuple(a):17+i for i,a in enumerate(d['free'])}
    def affine(t,k):
        if auth(t&127):t|=128
        if not k or t&55==55:
            p=t&127
            return ({REPS.index(canon(p)):F(1)} if p else {}),F(bool(t&128) and not auth(p))
        return {idx[t,k]:F(1)},F(0)
    expected_free=sorted({((t|128 if auth(t&127) else t),k) for k in range(1,m+1) for t in range(256) if t&55!=55})
    assert list(map(tuple,d['free']))==expected_free and len(x)==17+len(expected_free)
    def expr(terms):
        row=defaultdict(F);c=F(0)
        for a,t,k in terms:
            rr,cc=affine(t,k);c+=a*cc
            for j,v in rr.items():row[j]+=a*v
        return row,c
    def val(terms):
        rr,c=expr(terms);return sum(v*x[j]for j,v in rr.items())+c
    def source(label):
        ty=label[0]
        if ty=='H':
            i=label[1];return [(-1,255,m),(1,255^(1<<i),m)]
        if ty=='Ioo':
            _,i,j,t,k=label
            return [(-1,t|1<<i,k),(-1,t|1<<j,k),(1,t,k),(1,t|1<<i|1<<j,k)]
        if ty=='Iov':
            _,i,t,k=label
            return [(-1,t|1<<i,k),(-1,t,k+1),(1,t,k),(1,t|1<<i,k+1)]
        if ty=='Ivv':
            _,t,k=label;return [(-2,t,k+1),(1,t,k),(1,t,k+2)]
        if ty in ('ZY','Matus5'):
            if ty=='ZY':
                _,atoms,z,count=label;arity=4
            else:
                _,family,atoms,z,count,parameter=label;arity=5
                assert family in ('i','ii','iii') and parameter>=1 and isinstance(parameter,int)
            assert len(atoms)==arity and len(set(atoms))==arity and all(0<=v<8+m for v in atoms)
            assert 0<=z<256 and count>=0
            assert all(not(z>>v&1) for v in atoms if v<8)
            available=[j for j in range(8,8+m) if j not in atoms]
            assert count<=len(available)
            conditioner=z|sum(1<<j for j in available[:count])
            def hh(a,coef):return (coef,a&255,(a>>8).bit_count())
            def cm(a,b,c=0):
                c|=conditioner
                return [hh(a|c,1),hh(b|c,1),hh(a|b|c,-1),hh(c,-1)]
            def weighted(factor,terms):return [(factor*v,t,n)for v,t,n in terms]
            if ty=='ZY':
                a,b,c,e=[1<<j for j in atoms]
                lower=weighted(2,cm(a,b,c))+cm(a,b,e)+cm(c,e)+weighted(-1,cm(a,b))+cm(a,c,b)+cm(b,c,a)
            else:
                a,b,c,d,e=[1<<j for j in atoms]
                ingleton=cm(c,d,a)+cm(c,d,b)+cm(a,b)+weighted(-1,cm(c,d))
                if family=='i':
                    extra=cm(a,c,e)+cm(a,e,c);small=cm(c,e,a);defect=cm(a,d,c)+cm(a,c,d)
                elif family=='ii':
                    extra=cm(b,c,e)+cm(c,e,b);small=cm(b,e,c);defect=cm(b,c,d)+cm(c,d,b)
                else:
                    extra=cm(c,d,e)+cm(c,e,d);small=cm(d,e,c);defect=cm(b,c,d)+cm(c,d,b)
                lower=weighted(2*parameter,ingleton+extra)+weighted(2,small)+weighted(parameter*(parameter-1),defect)
            return [(-v,t,n)for v,t,n in lower]
        assert ty in ('copy+','copy-')
        _,t,k=label;sgn=1 if ty=='copy+' else -1
        return [(sgn,t,k),(-sgn,t|64,k-1),(sgn,119,0),(-sgn,55,0)]
    assert all(v>=0 for v in x)
    total=0;worst=F(0);worstlabel=None
    def test(label):
        nonlocal total,worst,worstlabel
        v=val(source(label));total+=1
        if v>worst:worst=v;worstlabel=label
    for i in range(8):test(['H',i])
    for i,j in combinations(range(8),2):
        for t in range(256):
            if t&((1<<i)|(1<<j)):continue
            for k in range(m+1):test(['Ioo',i,j,t,k])
    for i in range(8):
        for t in range(256):
            if t>>i&1:continue
            for k in range(m):test(['Iov',i,t,k])
    for t in range(256):
        for k in range(m-1):test(['Ivv',t,k])
    for t in range(128):
        if t&55!=t:continue
        for k in range(1,m+1):
            test(['copy+',t,k]);test(['copy-',t,k])
    cut_slacks=[]
    for cut in d.get('ZY_cuts',[]):
        label=(['Matus5',cut['family'],cut['atoms'],cut['conditioner_original'],cut['conditioner_copies'],cut['k']] if cut.get('family') else ['ZY',cut['atoms'],cut['conditioner_original'],cut['conditioner_copies']])
        test(label);cut_slacks.append(-val(source(label)))
    out={'source':str(path),'copies':m,'primal_rows':total,'worst_violation':str(worst),'worst_label':worstlabel,'non_Shannon_rows':len(cut_slacks),'minimum_added_slack':str(min(cut_slacks)) if cut_slacks else None}
    rr=defaultdict(F);cc=F(0)
    for label,w in d['dual']:
        w=F(w);assert w>=0
        row,c=expr(source(label));cc+=w*c
        for j,v in row.items():rr[j]+=w*v
    dualok=all(rr[j]>=(-1 if j==0 else 0)for j in range(len(x))) and cc==F(d['bound'])
    stationary=all(val([(1,t,m),(-1,t,m-1)])==0 for t in range(256))
    out.update(dual_exact=dualok,dual_constant=str(cc),primal_exact=not worst,terminal_stationary=stationary)
    if stationary:
        assert m>=2
        # Every new high-count Ioo is an old row, each Iov/Ivv is zero.
        # The repeated copy recurrence is the checked last-stage equation.
        assert all(val([(1,t,m),(-1,t|64,m),(1,119,0),(-1,55,0)])==0 for t in range(128) if t&55==t)
        out['infinite_Shannon_count_extension']='h(T,k)=h(T,min(k,m-1)); all orbit Shannon and copy rows hold; no new non-Shannon instances asserted'
    print(json.dumps(out,indent=2))
    Path(__file__).with_name(f'check_{Path(path).stem}.json').write_text(json.dumps(out,indent=2)+'\n')
    assert not worst and dualok
if __name__=='__main__':check(sys.argv[1])
