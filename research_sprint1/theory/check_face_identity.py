"""Standard-library symbolic audit of the universal near-50/33 face identity.

Imports no entropy model or generator. It verifies the dual identity at
four simultaneous auxiliaries, and the telescoping loss identity modulo
exact CMI recurrences, using rational coefficient dictionaries.
"""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
import json
ROOT=Path(__file__).resolve().parents[2]
cert=json.loads((ROOT/'robust_round4/entropy/sharpened_k_4.json').read_text())
REPS=[1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127]
def auth(p):return any(all(p>>((i+j)%7)&1 for j in range(5))for i in range(7))
def canonical(p):return min(sum(1<<((t+s*i)%7)for i in range(7)if p>>i&1)for t in range(7)for s in(-1,1))
def close(m):
 while True:
  old=m
  if auth(m&127):m|=128
  if m&3840:m|=22
  if m&55==55:m|=3840
  if old==m:return m
def h(m):
 m=close(m)
 # Some closed original masks contain all auxiliaries through M55.
 p=m&255
 if m&3840==0 or p&55==55:
  d={('p',canonical(p&127)):F(1)}if p&127 else{}
  if p&128 and not auth(p&127):d[('constant',0)]=F(1)
  return d
 return {('aux',m):F(1)}
def add(*parts):
 d=defaultdict(F)
 for weight,row in parts:
  for key,value in row.items():d[key]+=weight*value
 return {k:v for k,v in d.items()if v}
def I(a,b,c=0):return add((1,h(a|c)),(1,h(b|c)),(-1,h(c)),(-1,h(a|b|c)))
def H(a,c=0):return add((1,h(a|c)),(-1,h(c)))
def replace(mask,w):return (mask&255)|(w if mask&256 else 0)
def shannon(label,w):
 if label[0]=='H':
  _,i=label;return add((1,h(replace(511,w))),(-1,h(replace(511^(1<<i),w))))
 _,i,j,c=label;return I(replace(1<<i,w),replace(1<<j,w),replace(c,w))
D=add((1,I(86,23,54)),(1,I(86,54,23)));J0=I(23,54,22)
gap=add((1,h(1)),(-F(50,33),{('constant',0):F(1)}))
Gs=[];rs=[];es=[];Ds=[];Js=[]
for i,w in enumerate([22,256,512,1024,2048]):
 rs.append(I(86,55,w));es.append(add((1,H(w,23)),(1,H(w,54))))
 Ds.append(add((1,I(86,23,54|w)),(1,I(86,54,23|w))));Js.append(I(23,54,w))
 if i==4:continue
 G=add(*[(F(weight),shannon(label,w))for label,weight in cert['dual']if label[0]in('H','I')]);Gs.append(G)
 V=add((F(5,2),D),(F(1,4),J0),(-1,rs[i]),(-1,es[i]))
 assert not add((1,gap),(-1,G),(-F(4,33),V)),('dual identity',i)
 # D-D_i = I(A;Wi|B)+I(A;Wi|C), since Wi is a function of M.
 assert not add((1,D),(-1,Ds[i]),(-1,I(86,w,23)),(-1,I(86,w,54)))
loss=add((1,Js[4]),*[(1,D)for _ in range(4)],*[(-1,row)for row in Ds[:4]],*[(i,D)for i in range(4)],*[(-1,row)for row in es[:4]])
recurrences=[]
for i in range(4):
 recurrence=add((1,Js[i+1]),(-1,I(23,54,86|[22,256,512,1024][i])))
 recurrences.append(recurrence)
 # This is a formal Shannon identity, before enforcing recurrence=0.
 assert not add((1,rs[i]),(-1,Ds[i]),(-1,Js[i]),(1,Js[i+1]),(-1,recurrence))
identity=add((33,gap),*[(F(-33,4),row)for row in Gs],(-1,loss))
assert not add((1,identity),*[(1,row)for row in recurrences])
out=dict(verified=True,dual_terms=len(cert['dual']),simultaneous_stages=4,original_symmetry=True,identity='33*(h1-50/33)=(33/4)*sum(G_i)+J4+sum(D-D_i)+sum(i*D-e_i)',modulo='J_(i+1)=I(B;C|A,W_i)',equality_conditions=['G_i=0 for i0..3','J4=0','D_i=D for i0..3','e_i=iD for i0..3'],scope='Every valid joint source chain, not merely one saved primal.')
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS exact universal face identity; all24 dual terms at four stages; telescoping and each defect identity.')
