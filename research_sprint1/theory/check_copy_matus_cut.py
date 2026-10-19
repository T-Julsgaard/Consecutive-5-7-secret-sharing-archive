"""Independent stdlib audit of a five-variable k2 inequality violation.

Formula transcribed separately from Kaced--Romashchenko1207.5742 Theorem2(i),
with square_AB,CD defined in its preliminaries. No search imports.
"""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
import json
ROOT=Path(__file__).resolve().parents[2];source='research_sprint1/exchangeable_8_zy1.json'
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
a,b,c,e1,e2,z=2,1,64,256,512,20
parts=[('I(C;D|A)',2,c,e1,a|z),('I(C;D|B)',2,c,e1,b|z),('I(A;B)',2,a,b,z),('-I(C;D)',-2,c,e1,z),('I(A;C|E)',2,a,c,e2|z),('I(A;E|C)',2,a,e2,c|z),('I(C;E|A)',1,c,e2,a|z),('I(A;D|C)',1,a,e1,c|z),('I(A;C|D)',1,a,c,e1|z)]
row=defaultdict(int)
for name,weight,p,q,r in parts:
 for coef,mask in mirow(p,q,r):row[mask]+=weight*coef
row={mask:coef for mask,coef in row.items()if coef}
slack=sum(coef*h(mask)for mask,coef in row.items())
assert slack==F(-2,99)
out=dict(source=source,valid_source='https://arxiv.org/html/1207.5742 Theorem2(i), k=2, multiplied by2',roles=dict(A=a,B=b,C=c,D=e1,E=e2,Z=z),multiplied_slack=str(slack),unmultiplied_slack=str(slack/2),terms=[[coef,mask]for mask,coef in sorted(row.items())],component_values={name:str(mi(p,q,r))for name,weight,p,q,r in parts},entropy_values={str(mask):str(h(mask))for mask in row},verified=True)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
