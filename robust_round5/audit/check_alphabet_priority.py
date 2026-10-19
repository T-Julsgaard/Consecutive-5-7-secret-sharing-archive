"""Exact finite alphabet game/spectral stopping checks, not a new bound."""
from fractions import Fraction as F

minimal=[127^((1<<i)|(1<<((i+1)%7)))for i in range(7)]
auth=[m for m in range(128)if any(m&a==a for a in minimal)]
assert len(auth)==15
for q in (4,5,9,17):
    theta=F(1,q-1)
    expected={b:sum(((-theta)**((a&~b).bit_count())for a in minimal),F(0))/7 for b in auth}
    assert all(v>=0 for v in expected.values())
    for b,v in expected.items():
        predicted={5:(1-2*theta+4*theta*theta)/7,6:(2-5*theta)/7,7:F(1)}[b.bit_count()]
        assert v==predicted
# The ternary contradiction's simpler Hamming adjacency has the claimed signs.
for m in auth:
    assert 14-3*m.bit_count()<0
# At q4, neither singleton nor adjacent-pair positive spectral weight helps.
for m in minimal:
    eigen=[-1 if m>>i&1 else 3 for i in range(7)]
    assert sum(eigen)==1
    assert sum(eigen[i]*eigen[(i+1)%7]for i in range(7))==7
print('PASS: q>=4 game witnesses; ternary spectral signs; q4 adjacency-class obstruction.')
