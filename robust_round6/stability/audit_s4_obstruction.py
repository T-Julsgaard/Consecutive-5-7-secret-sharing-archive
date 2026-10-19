"""Third independent local verification for the S4^m point-secret obstruction.

Finite checks supplement, rather than replace, the Goursat proof for all m.
No modules from the construction/search implementation are imported.
"""
from itertools import permutations,combinations
from pathlib import Path
import json
P=set(permutations(range(4)));one=tuple(range(4))
def product(p,q):return tuple(p[q[i]]for i in range(4))
def subgroup(generators):
    h=set(generators)|{one}
    while True:
        extra={product(a,b)for a in h for b in h}-h
        if not extra:return frozenset(h)
        h|=extra
cyclic={subgroup([g])for g in P}
groups={frozenset([one])}
while True:
    added={subgroup(a|b)for a in groups for b in cyclic}-groups
    if not added:break
    groups|=added
assert len(groups)==30
def normal(n,l):
    return n<=l and all({product(g,z)for z in n}=={product(z,g)for z in n}for g in l)
V=frozenset(g for g in P if g==one or(product(g,g)==one and all(g[i]!=i for i in range(4))))
assert len(V)==4
transitive=[l for l in groups if {g[0]for g in l}==set(range(4))]
assert len(transitive)==9
assert sorted(len(n)for n in groups if normal(n,P))==[1,4,12,24]
for l in groups:
    if len(l)!=6:continue
    assert sum(all(g[i]==i for g in l)for i in range(4))==1
    assert {g for g in P if all(product(g,z)==product(z,g)for z in l)}=={one}
exceptionals=[];local=0
for l in transitive:
    for n in groups:
        if not normal(n,l):continue
        quotient=len(l)//len(n);base=24//len(l)*quotient
        for rest_index in range(1,10):
            index=base*rest_index
            if index>9:continue
            # This impossible C3 quotient is immaterial to the lemma:
            # its kernel already contains V, so retain it as an overapproximation.
            local+=1
            if V<=n:continue
            assert index==6 and len(n&V)==2
            assert next(g for g in n&V if g!=one)[0]!=0
            exceptionals.append((len(l),len(n),quotient,rest_index,index))
assert len(exceptionals)==9
assert set(exceptionals)=={(4,4,1,1,6),(8,4,2,1,6)}
A=[set(range(7))-{i,(i+1)%7}for i in range(7)]
for size in range(3):
    for critical in combinations(range(7),size):assert any(len(set(critical)&a)<2 for a in A)
assert 6**3*9**4<4**10*2 # 4^(21/2) is an integer here.
assert 9**5<4**8<12**5 # log_4(9)<8/5<log_4(12).
result=dict(status='PASS',subgroups=len(groups),transitive_subgroups=len(transitive),goursat_local_cases_including_impossible_C3=local,exceptional_cases=len(exceptionals),exceptional_types=sorted(set(exceptionals)),priority='Not assessed; retain qualified novelty language',unbounded_scope='Certified by separate Goursat and coset-action argument, not finite extrapolation')
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
