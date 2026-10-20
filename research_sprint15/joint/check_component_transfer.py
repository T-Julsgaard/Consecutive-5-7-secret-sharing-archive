"""Exact actual-law audit of component identities, using rational prime logs.

No floating-point entropy, external optimizer, or other research imports.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


def plus(*vectors):
    result=defaultdict(F)
    for vector in vectors:
        for prime,c in vector.items():result[prime]+=c
    return {p:c for p,c in result.items() if c}


def scale(vector,c):return {p:x*c for p,x in vector.items() if x*c}


def logq(q):
    def factors(n):
        result=defaultdict(int);d=2
        while d*d<=n:
            while n%d==0:result[d]+=1;n//=d
            d+=1
        if n>1:result[n]+=1
        return result
    return plus(factors(q.numerator),scale(factors(q.denominator),-1))


def marginal(law,A):
    result=defaultdict(F)
    for row,p in law.items():result[tuple(row[i] for i in A)]+=p
    return dict(result)


def H(law,A):return plus(*(scale(logq(p),-p) for p in marginal(law,A).values()))


def HC(law,A,B):return plus(H(law,tuple(set(A+B))),scale(H(law,B),-1))


def I(law,A,B,C=()):
    return plus(HC(law,A,C),HC(law,B,C),scale(HC(law,tuple(set(A+B)),C),-1))


def delta(law,C=()):return plus(I(law,(1,),(2,),C),scale(I(law,(1,),(2,),(4,)+C),-1))


def loss(law,C=()):return plus(I(law,(1,),(4,),(2,)+C),I(law,(2,),(4,),(1,)+C))


def build(biased):
    law=defaultdict(F)
    for s,c,k,i,j in product(range(2),repeat=5):
        for a in (range(2) if biased else (0,)):
            pa=(F(1,3) if a==0 else F(2,3)) if biased else F(1)
            row=(s,(s^c,i,a),(s^c^k,j),(c,k),(i^j,s^k^i,a))
            law[row]+=pa/32
    return dict(law)


def components(law):
    rows=list(law);parent=list(range(len(rows)))
    def find(i):
        while parent[i]!=i:parent[i]=parent[parent[i]];i=parent[i]
        return i
    for pair in ((1,2),(1,4),(2,4),(3,4)):
        lookup={}
        for i,row in enumerate(rows):
            key=tuple(row[j] for j in pair)
            if key in lookup:parent[find(i)]=find(lookup[key])
            else:lookup[key]=i
    labels={};result={}
    for i,row in enumerate(rows):
        z=labels.setdefault(find(i),len(labels))
        result[row+(z,)]=law[row]
    return result,len(labels)


def serialize(vector):return {str(p):str(c) for p,c in sorted(vector.items())}


def audit(biased):
    law,ncomponents=components(build(biased))
    assert sum(law.values())==1
    Z=(5,);S=(0,);U=(1,);V=(2,);T=(3,);W=(4,)
    for A,B,C in ((S,U+V,()),(S,U+W,()),(S,V+W,()),(S,T+W,()),
                  (U,T,()),(V,T,()),(U,V,S+T)):
        assert I(law,A,B,C)=={}
    h=H(law,Z);eU=HC(law,Z,U);eV=HC(law,Z,V);eW=HC(law,Z,W)
    a=I(law,U,T,Z);b=I(law,V,T,Z);c=I(law,U,V,S+T+Z);j=I(law,Z,T)
    assert plus(eU,eV,scale(h,-1))==plus(a,b,c,j)
    assert delta(law)==plus(delta(law,Z),h,scale(eU,-1),scale(eV,-1),scale(eW,-1))
    assert loss(law)==plus(loss(law,Z),eU,eV)
    C=plus(a,b,c)
    residual=plus(delta(law),scale(loss(law),-3))
    conditional=plus(delta(law,Z),scale(loss(law,Z),-3))
    assert residual==plus(conditional,scale(C,-4),scale(j,-4),scale(h,-3),scale(eW,-1))
    assert C=={2:F(1)} and conditional=={}
    transfer={}
    for alpha in (0,1,3):
        def weighted_face(condition=()):
            return plus(scale(HC(law,U,condition),alpha),
                        scale(HC(law,V,condition),alpha),
                        scale(HC(law,T,condition),2*alpha+1),
                        HC(law,T,W+condition),
                        scale(HC(law,S,condition),-(6*alpha+3)))
        correction=plus(scale(I(law,Z,U),alpha),scale(I(law,Z,V),alpha),
                        scale(I(law,Z,T),2*alpha+1),eW)
        assert weighted_face()==plus(weighted_face(Z),correction)
        D=plus(I(law,U,T),I(law,V,T),I(law,U,V,S+T))
        assert weighted_face()==plus(scale(loss(law),alpha),scale(D,2*alpha+1),
                                     scale(delta(law),-1))
        transfer[str(alpha)]={'face':serialize(weighted_face()),
                              'conditional_face':serialize(weighted_face(Z)),
                              'exact_nonnegative_correction':serialize(correction)}
    return {'biased':biased,'rows':len(law),'components':ncomponents,
            'component_entropy':serialize(h),'defect_C':serialize(C),
            'Delta':serialize(delta(law)),'L':serialize(loss(law)),
            'global_Delta_minus_3L':serialize(residual),
            'conditional_Delta_minus_3L':serialize(conditional),
            'weighted_face_transfer':transfer,
            'all_identities_exact':True}


def main():
    result={'entropy_representation':'exact rational coefficients of log2(prime)',
            'controls':[audit(False),audit(True)],
            'scope':'checks identities on actual controls; transfer theorem proved algebraically in note'}
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))


if __name__=='__main__':main()
