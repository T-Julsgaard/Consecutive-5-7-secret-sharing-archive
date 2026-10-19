"""Independent stdlib exact expansion of the genuinely joint-copy cut.

Transcribes Kaced--Romashchenko1207.5742 Theorem2(iii), k=1, then
conditions on Z. Imports no discovery code or entropy generator.
"""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
import json
ROOT=Path(__file__).resolve().parents[2];source='research_sprint1/exchangeable_8_matus5.json'
d=json.loads((ROOT/source).read_text());v=list(map(F,d['primal']));ix={tuple(a):17+i for i,a in enumerate(d['free'])};rr=[1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127]
def authorized(p):return any(all(p>>(s+j)%7&1 for j in range(5))for s in range(7))
def orb(p):return min(sum(1<<((q*i+s)%7)for i in range(7)if p>>i&1)for s in range(7)for q in(-1,1))
def h(mask):
 t=mask&255;k=(mask>>8).bit_count()
 if authorized(t&127):t|=128
 if not k or t&55==55:return (v[rr.index(orb(t&127))]if t&127 else F(0))+int(bool(t&128)and not authorized(t&127))
 return v[ix[t,k]]
def mirow(a,b,z):return [(1,a|z),(1,b|z),(-1,z),(-1,a|b|z)]
def mi(a,b,z):return sum(q*h(mask)for q,mask in mirow(a,b,z))
a,b,c,e1,e2,z=2,8,16,256,512,69|1024
parts=[('I(C;D|A)',1,c,e1,a|z),('I(C;D|B)',1,c,e1,b|z),('I(A;B)',1,a,b,z),('-I(C;D)',-1,c,e1,z),('I(C;D|E)',1,c,e1,e2|z),('I(C;E|D)',1,c,e2,e1|z),('I(D;E|C)',1,e1,e2,c|z)]
row=defaultdict(int)
for name,weight,p,q,r in parts:
 for coef,mask in mirow(p,q,r):row[mask]+=weight*coef
row={mask:coef for mask,coef in row.items()if coef};slack=sum(coef*h(mask)for mask,coef in row.items())
assert slack==F(-1,44)
assert any(mask&256 and mask&512 for mask in row)
out=dict(source=source,valid_source='https://arxiv.org/html/1207.5742 Theorem2(iii), k=1',roles=dict(A=a,B=b,C=c,D=e1,E=e2,Z=z),slack=str(slack),terms=[[coef,mask]for mask,coef in sorted(row.items())],component_values={name:str(mi(p,q,r))for name,weight,p,q,r in parts},entropy_values={str(mask):str(h(mask))for mask in row},verified=True,qualification='Cuts this fixed relaxation witness; main bound must be reoptimized, not improved by this check alone.')
orbit=defaultdict(int)
for mask,coef in row.items():orbit[mask&255,(mask>>8).bit_count()]+=coef
out['orbit_terms']=[[coef,t,k]for(t,k),coef in sorted(orbit.items())if coef]
observed=[]
for filename in ['exchangeable_8.json','exchangeable_8_zy1.json','exchangeable_8_matus5.json']:
 pd=json.loads((ROOT/'research_sprint1'/filename).read_text());px=list(map(F,pd['primal']));pi={tuple(item):17+j for j,item in enumerate(pd['free'])}
 assert px[0]==F(50,33)
 def ph(mask):
  t=mask&255;k=(mask>>8).bit_count()
  if authorized(t&127):t|=128
  return ((px[rr.index(orb(t&127))]if t&127 else F(0))+int(bool(t&128)and not authorized(t&127)))if not k or t&55==55 else px[pi[t,k]]
 vals=[]
 for name,weight,p,q,r in parts:
  if weight>0:vals.append([name,str(sum(coef*ph(mask)for coef,mask in mirow(p,q,r)))])
 observed.append(dict(source=filename,positive_CMI_values=vals))
out['zero_premise_audit']=observed
out['not_forced_by_Shannon_copy_equality_face']=['I(C;D|A,Z)','I(C;D|E,Z)','I(C;E|D,Z)']
out['remaining_zero_premises']='Observed zero in these witnesses; no proof of universal entailment is claimed.'
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
