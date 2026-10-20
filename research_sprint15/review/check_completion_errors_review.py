"""Independent quotient-space proof of the perfect-law completion correction.

Checks the entropy identity modulo all perfect-access equalities, rather
than reusing the root's manual entropy replacements. The actual control is
checked separately through binary source linear forms and exact ranks.
"""
from fractions import Fraction as F
from pathlib import Path
import json

S,U,V,T,W=1,2,4,8,16
FULL=31


def add(*terms):
    out={}
    for scale,row in terms:
        for mask,c in row.items():
            if mask:out[mask]=out.get(mask,F(0))+scale*c
    return {mask:c for mask,c in out.items() if c}


def h(mask):return {mask:F(1)} if mask else {}
def hc(mask,given):return add((1,h(mask|given)),(-1,h(given)))
def mi(a,b,c=0):return add((1,h(a|c)),(1,h(b|c)),(-1,h(c)),(-1,h(a|b|c)))


def main():
    equalities=[]
    for coalition in range(16):
        mask=coalition<<1
        if mask&(U|T)==U|T or mask&(V|T)==V|T or mask&(U|V|W)==U|V|W:
            equalities.append(hc(S,mask))
        else:equalities.append(mi(S,mask))
    basis={}
    for row in equalities:
        row=dict(row)
        for pivot in sorted(basis):
            if row.get(pivot):row=add((1,row),(-row[pivot],basis[pivot]))
        if row:
            pivot=min(row);scale=row[pivot]
            basis[pivot]={mask:c/scale for mask,c in row.items()}
    def reduce(row):
        for pivot in sorted(basis):
            if row.get(pivot):row=add((1,row),(-row[pivot],basis[pivot]))
        return row
    for a in (F(0),F(1),F(3),F(1,2)):
        delta=add((1,mi(U,V)),(-1,mi(U,V,W)))
        ell=add((1,mi(U,W,V)),(1,mi(V,W,U)))
        defect=add((1,mi(U,T)),(1,mi(V,T)),(1,mi(U,V,S|T)))
        f=add((a,ell),(2*a+1,defect),(-1,delta))
        j=add((a,h(U)),(a,h(V)),(2*a+1,h(T)),(1,hc(T,W)),(-(6*a+3),h(S)))
        correction=add((-(2*a+1),hc(FULL,S|U|V)),
            (-(a+1),hc(FULL,S|U|W)),(-(a+1),hc(FULL,S|V|W)),
            (2*a+1,hc(FULL,U|V|W)),(2*a+1,hc(FULL,U|V|T)),
            (1,hc(FULL,S|T|W)))
        assert reduce(add((1,f),(-1,j),(-1,correction)))=={}
    # Independent 4-bit uniform source control as binary observation forms.
    blocks=[[1],[2,4],[2,8],[3],[15]]
    def rank(forms):
        pivots={}
        for value in forms:
            while value:
                pivot=value.bit_length()-1
                if pivot in pivots:value^=pivots[pivot]
                else:
                    pivots[pivot]=value;break
        return len(pivots)
    entropy={mask:rank(sum((blocks[i] for i in range(5) if mask>>i&1),[]))
             for mask in range(32)}
    evaluate=lambda row:sum(c*entropy[mask] for mask,c in row.items())
    assert all(evaluate(row)==0 for row in equalities)
    eps={name:entropy[FULL]-entropy[mask] for name,mask in
         (('UV',S|U|V),('UW',S|U|W),('VW',S|V|W),('TW',S|T|W))}
    assert eps=={'UV':0,'UW':0,'VW':0,'TW':1}
    assert evaluate(delta)==evaluate(ell)==evaluate(defect)==0
    result=dict(verified=True,access_equalities_generated=16,
        independent_access_equality_rank=len(basis),
        formal_parameter_checks=['0','1','3','1/2'],
        method='Exact rational reduction modulo the full perfect-access equality span; independent bitmask entropy representation.',
        independent_control='Uniform four-bit linear source with S=[1],U=[2,4],V=[2,8],T=[3],W=[15].',
        completion_errors_bits=eps,Delta=0,L=0,D=0,
        conclusion='Weighted entropy form equals original target only after the displayed completion corrections. The weighted form alone fails on this perfect-law control.',
        limitation='The original Q/L3 targets are not refuted and no robust theorem is proved.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
