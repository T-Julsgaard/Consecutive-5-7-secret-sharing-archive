"""Bounded exhaustive grouped Zhang--Yeung and Ingleton checks.

Groups A,B,C,D,E are disjoint; E is optional common conditioning and unused
variables are permitted.  Ingleton is only a linear-rank restriction.
"""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
from shannon import entropy,linear_combination,shannon_constraints,Simplex,NONEMPTY,frac

def mi(a,b,e=0):
    return [(1,a|e),(1,b|e),(-1,a|b|e),(-1,e)]

def inequality(a,b,c,d,e,kind):
    if kind=='zy':
        terms=[(2,mi(a,b,c|e)),(1,mi(a,c,b|e)),(1,mi(b,c,a|e)),(1,mi(a,b,d|e)),(1,mi(c,d,e)),(-1,mi(a,b,e))]
    elif kind=='ingleton':
        terms=[(1,mi(a,b,c|e)),(1,mi(a,b,d|e)),(1,mi(c,d,e)),(-1,mi(a,b,e))]
    return [(mult*coef,mask) for mult,part in terms for coef,mask in part]

def assignments(conditioned=True):
    # Avoid A/B symmetry duplication. All variable groupings remain covered.
    for colors in product(range(6 if conditioned else 5),repeat=8):
        masks=[0]*6
        for i,col in enumerate(colors):masks[col]|=1<<i
        _,a,b,c,d,e=masks
        if a and b and c and d and a<b:yield a,b,c,d,e

def run(kind='zy',conditioned=True):
    cert=json.loads(Path(__file__).with_name('shannon_certificate.json').read_text())
    x=list(map(F,cert['primal']))
    h=[]
    for mask in range(256):
        row,constant=entropy(mask);h.append(sum(v*a for v,a in zip(x,row))+constant)
    # Scale to integers to make the exhaustive scan exact and fast.
    from math import lcm
    scale=lcm(*(v.denominator for v in h));hi=[int(v*scale) for v in h]
    minimum=10**9;witness=None;count=0;violations={}
    for a,b,c,d,e in assignments(conditioned):
        count+=1
        def im(u,v,w):return hi[u|w]+hi[v|w]-hi[u|v|w]-hi[w]
        value=im(a,b,c|e)+im(a,b,d|e)+im(c,d,e)-im(a,b,e)
        if kind=='zy':value+=im(a,b,c|e)+im(a,c,b|e)+im(b,c,a|e)
        if value<minimum:minimum=value;witness=(a,b,c,d,e)
        if value<0:
            terms=inequality(a,b,c,d,e,kind);row,bound=linear_combination(terms)
            violations.setdefault((tuple(-v for v in row),bound),(a,b,c,d,e))
    result={'kind':kind,'conditioned':conditioned,'groupings_checked':count,'minimum_slack':str(F(minimum,scale)),
            'witness':witness,'violated_unique_rows':len(violations)}
    if violations:
        A,b,_=shannon_constraints();c=[-1]+[0]*16
        for row,bound in violations:A.append(list(row));b.append(bound)
        xnew,y,val=Simplex(A,b,c).solve();result['cut_lp_bound']=str(frac(-val));result['cut_lp_primal']=list(map(lambda v:str(frac(v)),xnew))
    path=Path(__file__).with_name(f'{kind}_{"conditioned" if conditioned else "disjoint"}_scan.json')
    path.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--kind',choices=['zy','ingleton'],default='zy');p.add_argument('--unconditioned',action='store_true')
    args=p.parse_args();run(args.kind,not args.unconditioned)
