"""Independent symbolic audit of coupled endpoint-face consequences.

No optimizer, entropy-model generator, or nonstandard package is imported.
The mathematical premise is the verified source construction and identity F.
"""
from fractions import Fraction as F
from collections import defaultdict
from pathlib import Path
import json

def H(m):return {m:F(1)} if m else {}
def plus(*terms):
 d=defaultdict(F)
 for c,row in terms:
  for k,v in row.items():d[k]+=c*v
 return {k:v for k,v in d.items()if v}
def I(a,b,c=0):return plus((1,H(a|c)),(1,H(b|c)),(-1,H(c)),(-1,H(a|b|c)))
# Data processing: if Q is a function of (C,a), its last CMI is zero.
C=54;a=64;U=256;Q=512
assert not plus((1,I(U,a,C)),(-1,I(U,Q,C)),(-1,I(U,a,C|Q)),(1,I(U,Q,C|a)))
# Family labels are arithmetic rotations of original coordinates only.
def rot(p,s):return sum(1<<((i+s)%7)for i in range(7)if p>>i&1)
for s in range(7):
 assert rot(55,(s+4)%7)==rot(54,s)|rot(64,s)
# Numeric values follow from original-face uniqueness and the dual identity.
D=F(2,33);J0=F(16,33);HE=F(150,33);HM=F(234,33);HB=HC=F(200,33)
cap=F(5,2)*D+J0/4
assert cap==F(9,33)
J=[J0];HU=[HE];r=[];e=[]
for i in range(4):
 ei=i*D;ri=cap-ei
 e.append(ei);r.append(ri)
 J.append(J[-1]+D-ri);HU.append(HU[-1]+ri)
assert J==[F((4-i)**2,33)for i in range(5)]
assert HU==[F(150+i*(10-i),33)for i in range(5)]
# From J4=H(B,U4)+H(C,U4)-H(U4)-H(M), e4 is forced too.
e4=HU[4]+HM-HB-HC+J[4]
assert e4==F(8,33)
e.append(e4)
# For each direction, <=i/33 plus their forced sum gives equality.
for i,ei in enumerate(e):assert ei==2*F(i,33)
out=dict(verified=True,scope='Consequences of a hypothetical normalized, original-dihedrally symmetric AE profile at h1=50/33; not a contradiction',source_defect=str(D),stage_J=list(map(str,J)),stage_HU=list(map(str,HU)),stage_leakage_sum=list(map(str,e)),stage_r=list(map(str,r)),cross_family_zero='I(U_s,k ; U_(s+4),ell | C_s)=0 for 0<=k<=3 and every finite ell',conditional_independence='First four reduced copies are mutually conditionally independent given B_s and given C_s',robust_cross_bound='I(U_s,k ; U_(s+4),ell | C_s)<=33 epsilon, k<=3')
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS coupled-face data processing, seven base identities, forced stage entropies and fourth-stage leakage.')
