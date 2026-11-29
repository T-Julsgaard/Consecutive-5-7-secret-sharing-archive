"""Exact exhaustive four-subset inequality scan, allowing arbitrary overlaps.

The 256 choices for each group are not restricted to disjointness. A/B
symmetry and the dihedral action reduce the first two groups only; C/D
remain exhaustive. NumPy integer arithmetic makes discovery exact.
"""
from fractions import Fraction as F
from math import lcm
from pathlib import Path
import json
import numpy as np
from shannon import entropy, transform, shannon_constraints, Simplex, frac, linear_combination
from grouped_inequalities import inequality

def ab_representatives():
    seen=set();reps=[]
    transforms=[[transform(mask&127,s,r)|(mask&128) for mask in range(256)] for s in range(7) for r in (-1,1)]
    for a in range(1,256):
        for b in range(a,256):
            if (a,b) in seen:continue
            reps.append((a,b))
            seen.update(tuple(sorted((t[a],t[b]))) for t in transforms)
    return reps

def scan(x,kind,ab_reps):
    h=[]
    for mask in range(256):
        row,constant=entropy(mask);h.append(sum(v*a for v,a in zip(x,row))+constant)
    scale=lcm(*(v.denominator for v in h));h=np.array([int(v*scale) for v in h],dtype=np.int64)
    masks=np.arange(256);unions=masks[:,None]|masks[None,:]
    mis=h[:,None]+h[None,:]-h[unions]
    violations={};minimum=0;witness=None
    for a,b in ab_reps:
        v=h[a|masks]+h[b|masks]-h[a|b|masks]-h[masks]
        u=v.copy()
        if kind=='zy':
            iacb=h[a|b]+h[b|masks]-h[a|b|masks]-h[b]
            ibca=h[a|b]+h[a|masks]-h[a|b|masks]-h[a]
            u=2*v+iacb+ibca
        values=u[:,None]+v[None,:]+mis-mis[a,b]
        flat=int(values.argmin());c,d=divmod(flat,256);value=int(values[c,d])
        if value<minimum:minimum=value;witness=(a,b,c,d)
        if value<0:
            row,bound=linear_combination(inequality(a,b,c,d,0,kind))
            violations.setdefault((tuple(-i for i in row),bound),(a,b,c,d))
    return violations,F(minimum,scale),witness

def main(kind,max_rounds):
    cert=json.loads(Path(__file__).with_name('shannon_certificate.json').read_text());x=list(map(F,cert['primal']))
    A,b,labels=shannon_constraints();c=[-1]+[0]*16
    reps=ab_representatives();print('AB representatives',len(reps),flush=True)
    records=[]
    for roundnum in range(max_rounds):
        violations,minimum,witness=scan(x,kind,reps)
        record={'round':roundnum,'minimum_slack':str(minimum),'witness':witness,'new_cuts':len(violations),'point':list(map(str,x))}
        records.append(record);print(record,flush=True)
        if not violations:break
        for (row,bound),groups in violations.items():
            A.append(list(row));b.append(bound);labels.append(f'{kind}:{groups}')
        xn,y,val=Simplex(A,b,c).solve();x=list(map(frac,xn))
        if not all(sum(F(a)*v for a,v in zip(row,x))<=bound for row,bound in zip(A,b)):raise ValueError('rational primal infeasible')
        print('new bound',frac(-val),flush=True)
    data={'kind':kind,'AB_orbits':len(reps),'CD_choices':65536,'rounds':records,'point':list(map(str,x)),'bound':str(x[0]),
          'A':A,'b':b,'labels':labels}
    p=Path(__file__).with_name(f'{kind}_overlap_scan.json');p.write_text(json.dumps(data,indent=2)+'\n')

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--kind',choices=['zy','ingleton'],default='zy');p.add_argument('--rounds',type=int,default=10)
    args=p.parse_args();main(args.kind,args.rounds)
