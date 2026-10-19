"""Exact symbolic audit of the refined robust Double Markov identities.

No solver or project entropy modules. Labels x,y,a,w use bits 0,1,2,3.
The extension premise H(w|x,y)=0 implies I(a;w|x,y)=0; only that premise
is needed for the refinement beyond the published construction estimate.
"""
from collections import defaultdict
from fractions import Fraction as Q


def expression(terms):
    out=defaultdict(Q)
    for multiplier,mask in terms:
        if mask:out[mask]+=Q(multiplier)
    return {m:v for m,v in out.items() if v}


def plus(*items):
    return expression((v,m) for item in items for m,v in item.items())


def scale(item,factor):
    return {m:v*factor for m,v in item.items() if v*factor}


def mi(left,right,condition=0):
    return expression([(1,left|condition),(1,right|condition),
                       (-1,left|right|condition),(-1,condition)])


def main():
    x,y,a,w=1,2,4,8
    r=mi(a,x|y,w)
    stage_defect=plus(mi(a,x,y|w),mi(a,y,x|w))
    drop=plus(mi(x,y,w),scale(mi(x,y,a|w),-1))
    assert not plus(r,scale(stage_defect,-1),scale(drop,-1))
    correction=mi(a,w,x|y)
    assert not plus(mi(a,x,y|w),scale(mi(a,x,y),-1),
                    mi(a,w,y),scale(correction,-1))
    assert not plus(mi(a,y,x|w),scale(mi(a,y,x),-1),
                    mi(a,w,x),scale(correction,-1))
    # Under H(w|xy)=0, correction=I(a;w|xy)=0. Then
    # stage_defect=original_defect-I(a;w|x)-I(a;w|y).
    original_defect=plus(mi(a,x,y),mi(a,y,x))
    assert not plus(stage_defect,scale(original_defect,-1),
                    mi(a,w,x),mi(a,w,y),scale(correction,-2))
    for k in range(1,101):
        for lam in [Q(0),Q(1,2),Q(1),Q(2),Q(3)]:
            average=Q(sum(1+lam*i for i in range(k)),k)
            assert average==1+lam*Q(k-1,2)
    print('PASS: exact entropy-coordinate identities and refined averaging coefficient for k=1,...,100.')
    print('Given source Construction 2, the combined coefficient is 1+lambda*(k-1)/2; no floating arithmetic used.')


if __name__=='__main__':main()
