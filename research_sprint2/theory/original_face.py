from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[2]
REPS=[1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127]
def canon(p):return min(sum(1<<((s+d*i)%7)for i in range(7)if p>>i&1)for s in range(7)for d in(-1,1))
def auth(p):return any(p&sum(1<<((s+j)%7)for j in range(5))==sum(1<<((s+j)%7)for j in range(5))for s in range(7))
def h(p):
 r=[F(0)]*18
 if p&127:r[REPS.index(canon(p&127))]=1
 r[-1]=int(bool(p&128)and not auth(p&127));return r
def lin(terms):return [sum(F(c)*h(p)[i]for c,p in terms)for i in range(18)]
def mi(a,b,c=0):return lin([(1,a|c),(1,b|c),(-1,c),(-1,a|b|c)])
def replace(p):return p&255|(22 if p&256 else 0)
def rref(rows):
 rows=[list(map(F,r))for r in rows]; piv=[]
 for j in range(17):
  candidates=[i for i in range(len(piv),len(rows))if rows[i][j]]
  if not candidates:continue
  k=len(piv);i=candidates[0];rows[k],rows[i]=rows[i],rows[k]
  f=rows[k][j];rows[k]=[v/f for v in rows[k]]
  for i in range(len(rows)):
   if i!=k and rows[i][j]:
    f=rows[i][j];rows[i]=[a-f*b for a,b in zip(rows[i],rows[k])]
  piv.append(j)
 assert all(any(r[:17])or not r[-1]for r in rows)
 return rows[:len(piv)],piv
cert=json.loads((ROOT/'robust_round4/entropy/sharpened_k_4.json').read_text())
rows=[lin([(1,1)])];rows[0][-1]-=F(50,33); labels=['h1']
for label,w in cert['dual']:
 if label[0]=='H':r=lin([(1,replace(511)),(-1,replace(511^(1<<label[1])))])
 elif label[0]=='I':
  _,i,j,c=label;r=mi(replace(1<<i),replace(1<<j),replace(c))
 else:continue
 if any(r):rows.append(r);labels.append(label)
basis,piv=rref(rows)
print('rank',len(piv),'free',[REPS[j]for j in range(17)if j not in piv])
def reduce(r):
 r=r[:]
 for b,j in zip(basis,piv):
  f=r[j];r=[a-f*c for a,c in zip(r,b)]
 return r
rot=lambda p,s:sum(1<<((i+s)%7)for i in range(7)if p>>i&1)
targets=[]
for s in range(1,7):
 m,n=55,rot(55,s)
 rr=reduce(mi(m,n,m&n));print(s,'CI residual',[(REPS[i]if i<17 else 'const',str(v))for i,v in enumerate(rr)if v])
 targets.append({'shift':s,'M_other':n,'intersection':m&n,'residual':[str(v)for v in rr]})
assert len(piv)==17
profile=[-b[-1]for b in basis]
expected=list(map(F,json.loads((ROOT/'research_sprint1/exchangeable_8_joint_matus5.json').read_text())['primal'][:17]))
assert profile==expected
assert all(sum(v*q for v,q in zip(row[:17],profile))+row[-1]==0 for row in rows)
out=dict(verified=True,scope='Conditional on universal equality face F; original dihedral profile only',rank=len(piv),free=[REPS[j]for j in range(17)if j not in piv],profile={str(r):str(v)for r,v in zip(REPS,profile)},input_labels=labels,input_rows=[[str(v)for v in row]for row in rows],basis=[[str(v)for v in b]for b in basis],targets=targets)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
