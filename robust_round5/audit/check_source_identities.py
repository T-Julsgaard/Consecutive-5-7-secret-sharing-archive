"""Independent formal entropy expansion for the sharpened source identities."""
from collections import Counter

# bits a=1,x=2,y=4,w=8; w is determined by x,y.
def canonical(s):return s&~8 if s&6==6 else s
def expr(*pairs):
    c=Counter()
    for k,s in pairs:c[canonical(s)]+=k
    return {s:k for s,k in c.items()if k and s}
def add(*es):
    c=Counter()
    for e in es:
        for s,k in e.items():c[s]+=k
    return {s:k for s,k in c.items()if k}
def minus(e):return {s:-k for s,k in e.items()}
def mi(a,b,z=0):return expr((1,a|z),(1,b|z),(-1,z),(-1,a|b|z))
def cond(a,z):return expr((1,a|z),(-1,z))
def equal(a,b):assert add(a,minus(b))=={},(a,b)

da=mi(1,2,4);db=mi(1,4,2)
dai=mi(1,2,12);dbi=mi(1,4,10)
equal(dai,add(da,minus(mi(1,8,4))))
equal(dbi,add(db,minus(mi(1,8,2))))
r=mi(1,6,8)
q=add(mi(2,4,8),minus(mi(2,4,9)))
equal(r,add(dai,dbi,q))

# From H(T,w_next)=H(T,a,w)-c with c=H(a|xy),
# the entropy and directional-leak increments equal these expressions.
c=cond(1,6)
equal(add(cond(1,8),minus(c)),r)
equal(add(cond(1,10),minus(c)),mi(1,4,10))
equal(add(cond(1,12),minus(c)),mi(1,2,12))
print('PASS: exact sharpened chain identities and stage entropy/leak increments.')
