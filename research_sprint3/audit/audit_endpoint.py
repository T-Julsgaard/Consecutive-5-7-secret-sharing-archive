"""Independent exact audit of coupled endpoint entropy profiles.

Only standard-library imports; does not import the generator or an LP solver.
By default diagnoses all residuals. --require-feasible rejects any negative
Shannon/information row or nonzero required equation. The whole-face conditions
are necessary consequences of the published source/face identity, not assumed
extra universal information inequalities. A pass certifies this finite entropy
relaxation only; it never certifies an almost-entropic vector or a scheme.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
from collections import Counter
import argparse
import json

ROOT = Path(__file__).resolve().parents[2]

def authorized(mask):
    return any(all(mask >> ((start+j)%7)&1 for j in range(5)) for start in range(7))

def rotate(t,s):
    return (t&128) | sum(1<<((i+s)%7) for i in range(7) if t>>i&1)

def audit(path, require=False, round_den=None):
    data=json.loads(Path(path).read_text())
    families=data.get('families') or [dict(support=rotate(55,r),target=rotate(64,r),copies=data['copies']) for r in data['rotations']]
    rotations=data.get('rotations')
    if rotations is None:
        rotations=[next(r for r in range(7) if rotate(55,r)==f['support'] and rotate(64,r)==f['target']) for f in families]
    copies=[f['copies'] for f in families]
    assert len(rotations)==len(families)
    for r,f in zip(rotations,families):
        assert isinstance(r,int) and 0<=r<7
        assert f['support']==rotate(55,r) and f['target']==rotate(64,r)
        assert isinstance(f['copies'],int) and f['copies']>=1
        if 'copies' in data:assert f['copies']==data['copies']
    z=(0,)*len(families)
    raw=data.get('entropy_profile') or [[r[0],r[1:-1],r[-1]] for r in data['profile']]
    coords={(int(t),tuple(k)):Q(v) for t,k,v in raw}
    if round_den:
        coords={k:Q(round(v*round_den),round_den) for k,v in coords.items()}
    grid=list(product(*(range(m+1) for m in copies)))
    assert set(coords)=={(t,k) for t in range(256) for k in grid}
    assert len(coords)==len(raw)
    # Manifest completeness is independently regenerated from the archived
    # cut catalog; no generator labels or inclusion decisions are trusted.
    catalog=json.loads((ROOT/'research_sprint1/cuts_joint_matus5.json').read_text())['cuts']
    expected_information=[]
    for j,m in enumerate(copies):
        for cut in catalog:
            needed=cut['conditioner_copies']+len({v for v in cut['atoms'] if v>=8})
            if needed>m:continue
            for k in grid:
                if k[j]==0:expected_information.append(['information',j,cut,list(k)])
    manifest=lambda rows:Counter(json.dumps(r,sort_keys=True) for r in rows)
    recorded_information=data.get('added_information_rows',[])
    manifest_complete=manifest(expected_information)==manifest(recorded_information)
    if 'added_information_rows' in data:
        assert manifest_complete, 'Incomplete or extra information-cut manifest'
    def h(t,k=z): return coords[t,tuple(k)]
    def plus(k,i,j=None):
        r=list(k);r[i]+=1
        if j is not None:r[j]+=1
        return tuple(r)
    stats={}
    def test(value,label,equation=False):
        kind=label[0]
        s=stats.setdefault(kind,dict(rows=0,failed=0,worst=Q(0),example=None))
        s['rows']+=1
        violation=abs(value) if equation else max(Q(0),-value)
        if violation:
            s['failed']+=1
            if violation>s['worst']:
                s['worst']=violation;s['example']=label
    test(h(0),('normalization_empty',),True)
    test(h(128)-1,('normalization_secret',),True)
    for t,k in coords:test(h(t,k),('entropy_nonnegative',t,k))
    for t in range(128):
        test(h(t|128)-h(t)-(0 if authorized(t) else 1),('perfect',t),True)
        for sign in (-1,1):
            for shift in range(7):
                u=sum(1<<((sign*i+shift)%7) for i in range(7) if t>>i&1)
                test(h(t)-h(u),('dihedral',t,u),True)
    for t in range(256):
        for k in grid:
            for j,f in enumerate(families):
                if t&f['support']==f['support']:
                    kk=list(k);kk[j]=0
                    test(h(t,k)-h(t,kk),('function',t,k,j),True)
    for i in range(8):
        test(h(255,copies)-h(255^(1<<i),copies),('H',i))
    for i,j in combinations(range(8),2):
        for t in range(256):
            if t&((1<<i)|(1<<j)):continue
            for k in grid:
                test(h(t|1<<i,k)+h(t|1<<j,k)-h(t,k)-h(t|1<<i|1<<j,k),('oo',i,j,t,k))
    for i in range(8):
        for t in range(256):
            if t>>i&1:continue
            for k in grid:
                for j,m in enumerate(copies):
                    if k[j]<m:
                        kk=plus(k,j)
                        test(h(t|1<<i,k)+h(t,kk)-h(t,k)-h(t|1<<i,kk),('ov',i,j,t,k))
    for t in range(256):
        for k in grid:
            for i,m in enumerate(copies):
                if k[i]+2<=m:
                    test(2*h(t,plus(k,i))-h(t,k)-h(t,plus(k,i,i)),('vv',i,t,k))
            for i,j in combinations(range(len(copies)),2):
                if k[i]<copies[i] and k[j]<copies[j]:
                    test(h(t,plus(k,i))+h(t,plus(k,j))-h(t,k)-h(t,plus(k,i,j)),('cross',i,j,t,k))
    for j,f in enumerate(families):
        c=h(f['support']|f['target'])-h(f['support'])
        for t in range(128):
            if t&f['support']!=t:continue
            for k in range(1,copies[j]+1):
                kk=list(z);pp=list(z);kk[j]=k;pp[j]=k-1
                test(h(t,kk)-h(t|f['target'],pp)+c,('copy',j,t,k),True)

    # Rebuild information cuts from literal distinct variable labels.
    def lh(mask):
        kk=[];offset=8
        for m in copies:
            kk.append(((mask>>offset)&((1<<m)-1)).bit_count());offset+=m
        return h(mask&255,kk)
    def mi(a,b,c=0):return lh(a|c)+lh(b|c)-lh(c)-lh(a|b|c)
    def family_mask(j,k): return sum(1<<(8+sum(copies[:j])+v) for v in range(k))
    for label in data.get('added_information_rows',[]):
        typ,f,cut,other=label
        assert typ=='information'
        ids=sorted({v for v in cut['atoms'] if v>=8})
        offset=8+sum(copies[:f]);translated={v:offset+j for j,v in enumerate(ids)}
        atoms=[rotate(1<<v,rotations[f]) if v<8 else 1<<translated[v] for v in cut['atoms']]
        conditioner=rotate(cut['conditioner_original'],rotations[f])
        assert cut['conditioner_copies']+len(ids)<=copies[f]
        conditioner|=sum(1<<(offset+len(ids)+j) for j in range(cut['conditioner_copies']))
        for j,m in enumerate(copies):
            assert other[j]<=m
            if j!=f:conditioner|=family_mask(j,other[j])
            else:assert other[j]==0
        assert all(not a&conditioner for a in atoms)
        def ci(a,b,c=0):return mi(a,b,c|conditioner)
        if not cut.get('family'):
            a,b,c,d=atoms
            slack=2*ci(a,b,c)+ci(a,b,d)+ci(c,d)-ci(a,b)+ci(a,c,b)+ci(b,c,a)
        else:
            a,b,c,d,e=atoms;q=cut['k']
            ing=ci(c,d,a)+ci(c,d,b)+ci(a,b)-ci(c,d)
            if cut['family']=='i':
                extra,small,defect=ci(a,c,e)+ci(a,e,c),ci(c,e,a),ci(a,d,c)+ci(a,c,d)
            elif cut['family']=='ii':
                extra,small,defect=ci(b,c,e)+ci(c,e,b),ci(b,e,c),ci(b,c,d)+ci(c,d,b)
            else:
                assert cut['family']=='iii'
                extra,small,defect=ci(c,d,e)+ci(c,e,d),ci(d,e,c),ci(b,c,d)+ci(c,d,b)
            slack=2*q*(ing+extra)+2*small+q*(q-1)*defect
        test(slack,('information',label))

    # Explicit whole-face deductions, at all represented copy layers.
    reps=[1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127]
    numerators=[50,100,100,150,100,150,200,150,150,200,200,250,192,234,234,267,267]
    for t,n in zip(reps,numerators):test(h(t)-Q(n,33),('face_original',t),True)
    cert=json.loads((ROOT/'robust_round4/entropy/sharpened_k_4.json').read_text())
    for j,r in enumerate(rotations):
        b,c,a,m,e=[rotate(t,r) for t in (23,54,86,55,22)]
        for k in range(min(copies[j],4)+1):
            u=e|family_mask(j,k)
            test(lh(u)-Q(150+k*(10-k),33),('face_U_entropy',j,k),True)
            test(lh(u|b)-lh(b)-Q(k,33),('face_leak_B',j,k),True)
            test(lh(u|c)-lh(c)-Q(k,33),('face_leak_C',j,k),True)
            test(mi(b,c,u)-Q((4-k)**2,33),('face_J',j,k),True)
            for conditioning,label_side in [(b,'B'),(c,'C')]:
                singleton=family_mask(j,1)
                joint=family_mask(j,k)
                additivity=lh(conditioning|joint)-lh(conditioning)-k*(lh(conditioning|singleton)-lh(conditioning))
                test(additivity,('face_conditional_additivity',j,k,label_side),True)
            if k>3:continue
            test(mi(a,u,b),('face_no_leak_A_B',j,k),True)
            test(mi(a,u,c),('face_no_leak_A_C',j,k),True)
            def sub(mask):return rotate(mask&255,r)|(u if mask&256 else 0)
            for label,weight in cert['dual']:
                if label[0]=='H':
                    slack=lh(sub(511))-lh(sub(511^(1<<label[1])))
                elif label[0]=='I':
                    _,v,w,t=label;slack=mi(sub(1<<v),sub(1<<w),sub(t))
                else:continue
                assert Q(weight)>0
                test(slack,('face_dual_summand',j,k,label),True)
        for jj,rr in enumerate(rotations):
            if rr!=(r+4)%7:continue
            for k in range(min(copies[j],3)+1):
                for ell in range(copies[jj]+1):
                    u=e|family_mask(j,k)
                    q=rotate(22,rr)|family_mask(jj,ell)
                    test(mi(u,q,c),('face_cross_CI',j,jj,k,ell),True)
    failed=sum(s['failed'] for s in stats.values())
    out=dict(source=str(path),rounded_denominator=round_den,scope='Finite rational entropy relaxation with explicit necessary endpoint face equations; no entropic realization asserted',profile_entries=len(coords),bound=str(h(1)),failed_rows=failed,exact_feasible=not failed,information_manifest=dict(catalog_cuts=len(catalog),expected_rows=len(expected_information),recorded_rows=len(recorded_information),complete=manifest_complete),denominators=Counter(str(q.denominator) for q in coords.values()).most_common(12),checks=stats)
    out=json.loads(json.dumps(out,default=str))
    return out

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('file');p.add_argument('--require-feasible',action='store_true')
    p.add_argument('--round-denominator',type=int);p.add_argument('--output')
    a=p.parse_args();result=audit(a.file,a.require_feasible,a.round_denominator)
    text=json.dumps(result,indent=2)
    print(text)
    if a.output:Path(a.output).write_text(text+'\n')
    if a.require_feasible and not result['exact_feasible']:raise SystemExit(1)
