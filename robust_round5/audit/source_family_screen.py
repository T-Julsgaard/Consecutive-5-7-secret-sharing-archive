"""Independent integer screen of a Csirmaz-family slice at the 50/33 witness.

No solver or project entropy modules. Tests Theorem 11 for x=B,y=C,a=A,
all 512 aggregates b,c,d; pairs c,d separate additively. Conditional versions
are legitimate by conditioning finite distributions and taking the AE closure.
"""
from fractions import Fraction
from pathlib import Path
from math import lcm
import json,os

ROOT=Path(__file__).resolve().parents[2]
witness_path=Path(os.environ.get('CYCLIC_AUDIT_WITNESS',str(ROOT/'robust_round4/entropy/sharpened_k_4.json')))
stage=int(os.environ.get('CYCLIC_AUDIT_STAGE','0'))
data=json.loads(witness_path.read_text())
reps=[1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127]
vals=list(map(Fraction,data['primal']))
if stage:
    width=data['local_auxiliary_coordinates'];assert 1<=stage<=data['stages']
    vals=vals[:17]+vals[17+(stage-1)*width:17+stage*width]
def auth(p):return any(all(p>>(i+j)%7&1 for j in range(5))for i in range(7))
def closure(m):
    old=-1
    while old!=m:
        old=m
        if auth(m&127):m|=128
        if m&256:m|=22
        if m&55==55:m|=256
    return m
def orbit(p):return min(sum(1<<((s*i+t)%7) for i in range(7)if p>>i&1)for s in(-1,1)for t in range(7))
known={}
for m in range(256):
    p=m&127
    v=(vals[reps.index(orbit(p))]if p else Fraction(0))+int(bool(m&128)and not auth(p))
    key=closure(m)
    if key in known:assert known[key]==v
    known[key]=v
for i,m in enumerate(data['free_auxiliary_sets']):known[m]=vals[17+i]
scale=lcm(*(v.denominator for v in vals))
h=[int(known[closure(m)]*scale)for m in range(512)]
def mi(a,b,z=0):return h[a|z]+h[b|z]-h[z]-h[a|b|z]
def ing(x,y,a,b,z=0):return -mi(x,y,z)+mi(x,y,a|z)+mi(x,y,b|z)+mi(a,b,z)
def defect(x,y,a,z=0):return mi(x,a,y|z)+mi(y,a,x|z)

def main():
    out={'scale':scale,'witness':str(witness_path),'stage':stage,'screens':[]}
    for z in(0,22):
        x,y,a=23,54,86
        minimum_cd=min((ing(x,y,c,d,z),c,d)for c in range(512)for d in range(c,512))
        minimum_b=min((ing(x,y,a,b,z)+defect(x,y,b,z),b)for b in range(512))
        d=defect(x,y,a,z);j=mi(x,y,z)
        for k in range(1,65):
            v=Fraction(minimum_cd[0]+minimum_b[0]+(k-1)*d,scale)+Fraction(j,k*scale)
            out['screens'].append({'conditioner':z,'k':k,'minimum':str(v),'b':minimum_b[1],'c':minimum_cd[1],'d':minimum_cd[2]})
        print('z',z,'D',Fraction(d,scale),'J',Fraction(j,scale),'CD',minimum_cd,'AB+Db',minimum_b,'best',min((Fraction(s['minimum']),s['k'])for s in out['screens']if s['conditioner']==z))
    def perm(m,s,t):return sum(1<<((s*i+t)%7)for i in range(7)if m>>i&1)
    out['dihedral_stabilizers']=[]
    for s in(-1,1):
        for t in range(7):
            image=[perm(m,s,t)for m in(22,23,54,86)]
            if image[0]==22 and set(image[1:3])=={23,54}:
                out['dihedral_stabilizers'].append({'sign':s,'shift':t,'images_E_B_C_A':image})
    print('stabilizers',out['dihedral_stabilizers'])
    Path(os.environ.get('CYCLIC_AUDIT_OUTPUT',str(Path(__file__).with_suffix('.json')))).write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':main()
