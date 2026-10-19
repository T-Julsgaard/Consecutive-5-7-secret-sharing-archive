"""Standalone exact Zhang--Yeung separation of the joint W1,...,W4 witness.

No generator/solver/third-party imports. This excludes the saved polymatroid
from AE; a stronger universal bound requires reoptimizing the variable chain.
"""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
import json
ROOT=Path(__file__).resolve().parents[2]
data=json.loads((ROOT/'robust_round5/entropy/joint_exact_6_stationary.json').read_text())
v=list(map(F,data['primal']));allw=((1<<data['stages'])-1)<<8
reps=[1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127]
def auth(m):return any(all(m>>(s+i)%7&1 for i in range(5))for s in range(7))
def orb(m):return min(sum(1<<((s*i+t)%7)for i in range(7)if m>>i&1)for s in(-1,1)for t in range(7))
def close(m):
    old=-1
    while old!=m:
        old=m
        if auth(m&127):m|=128
        if m&allw:m|=22
        if m&55==55:m|=allw
        if data.get('stationary'):
            pair=(1<<(7+data['stages']))|(1<<(6+data['stages']))
            if m&pair:m|=pair
    return m
known={}
for m in range(256):
    p=m&127;known[close(m)]=(v[reps.index(orb(p))]if p else F(0))+int(bool(m&128)and not auth(p))
known.update({m:v[17+i]for i,m in enumerate(data['free_auxiliary_sets'])})
def h(m):return known[close(m)]
def mi(a,b,c=0):return h(a|c)+h(b|c)-h(c)-h(a|b|c)
z=1814;p,q,r,s=2048,64,1,32
terms=[(2,p,q,z|r),(1,p,q,z|s),(1,r,s,z),(-1,p,q,z),(1,p,r,z|q),(1,q,r,z|p)]
expression=defaultdict(int)
for weight,a,b,c in terms:
    for factor,mask in[(1,a|c),(1,b|c),(-1,c),(-1,a|b|c)]:expression[mask]+=weight*factor
expression={m:c for m,c in expression.items()if c}
slack=sum(c*h(m)for m,c in expression.items())
ingleton=mi(p,q,z|r)+mi(p,q,z|s)+mi(r,s,z)-mi(p,q,z)
corrections=[mi(p,q,z|r),mi(p,r,z|q),mi(q,r,z|p)]
assert corrections==[0,0,0]
assert slack==ingleton==F(-1,33)
# Independently expand the unconditioned aggregate version and prove identity.
unconditioned=defaultdict(int)
for weight,a,b,c in[(2,p|z,q|z,r|z),(1,p|z,q|z,s),(1,r|z,s,0),(-1,p|z,q|z,0),(1,p|z,r|z,q|z),(1,q|z,r|z,p|z)]:
    for factor,mask in[(1,a|c),(1,b|c),(-1,c),(-1,a|b|c)]:unconditioned[mask]+=weight*factor
assert expression=={m:c for m,c in unconditioned.items()if c}
result=dict(source='robust_round5/entropy/joint_exact_6_stationary.json',inequality='Zhang-Yeung, conditioned on F=(E22,W1,W2,W3)',conditioner_mask=z,groups_PQRS=[p,q,r,s],unconditioned_aggregate_groups=[p|z,q|z,r|z,s],entropy_coefficients=[[m,c]for m,c in sorted(expression.items())],entropy_values=[[m,str(h(m))]for m in sorted(expression)],correction_CMIs=list(map(str,corrections)),conditional_Ingleton=str(ingleton),slack=str(slack),exact=True,implication='Saved fixed joint witness is not almost entropic; this alone is not a stronger universal c57 bound')
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
