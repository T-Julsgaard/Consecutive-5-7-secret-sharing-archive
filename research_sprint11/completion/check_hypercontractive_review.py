"""Independent exact matrix audit for the decoder-rich coupled-W bound.

Reconstructs adjacency by enumerating the actual source, then checks every
principal minor of the PSD certificate, independently of the LDL routine.
The all-functions norm and tensor proofs are analytic, not enumerated here.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


def determinant(matrix):
    a=[[F(v) for v in row] for row in matrix]
    n=len(a)
    result=F(1)
    for j in range(n):
        pivot=next((i for i in range(j,n) if a[i][j]),None)
        if pivot is None:
            return F(0)
        if pivot!=j:
            a[j],a[pivot]=a[pivot],a[j]
            result=-result
        result*=a[j][j]
        for i in range(j+1,n):
            factor=a[i][j]/a[j][j]
            for k in range(j,n):
                a[i][k]-=factor*a[j][k]
    return result


def main():
    edges=set()
    for s,c,k,i,j in product(range(4),range(4),range(2),range(2),range(2)):
        u=((s-c-i*k)%4,i)
        v=((s-c-(2+j)*k)%4,j)
        edges.add((u,v))
    us=sorted({u for u,v in edges});vs=sorted({v for u,v in edges})
    assert len(us)==len(vs)==8 and len(edges)==32
    b=[[int((u,v) in edges) for v in vs] for u in us]
    assert all(sum(row)==4 for row in b)
    assert all(sum(b[i][j] for i in range(8))==4 for j in range(8))
    psd=[]
    for transposed in (False,True):
        matrix=([list(row) for row in zip(*b)] if transposed else b)
        gram=[[sum(matrix[i][k]*matrix[j][k] for k in range(8))
               for j in range(8)] for i in range(8)]
        m=[[8*int(i==j)+3-2*gram[i][j] for j in range(8)] for i in range(8)]
        minors=[]
        for mask in range(1,256):
            selected=[i for i in range(8) if mask>>i&1]
            minor=determinant([[m[i][j] for j in selected] for i in selected])
            assert minor>=0,('negative principal minor',transposed,mask,minor)
            minors.append(minor)
        psd.append(dict(transposed=transposed,principal_minors_checked=len(minors),
                        positive=sum(v>0 for v in minors),zero=sum(v==0 for v in minors)))
    # Independent sign/normalization control in the orientation used for palettes.
    for mask in range(256):
        f=[int(mask>>j&1) for j in range(8)]
        kf=[sum(F(b[i][j],4)*f[j] for j in range(8)) for i in range(8)]
        norm2_squared=sum(v*v for v in kf)/8
        mean=F(sum(f),8)
        assert norm2_squared**3<=mean**4
    p=F(3,2)
    assert (p-1)*F(1,2)==F(1,4)
    exponent=F(1,2)+1/p
    assert exponent==F(7,6)
    # alpha/2 <= alpha^(7/6) implies alpha>=2^-6. q=2^50.
    palette_bits=50-6
    fiber_probability_exponent=84-palette_bits
    assert fiber_probability_exponent==40<42
    # Equivalent mutual-information form, valid for every auxiliary W of
    # this fixed UV law. The endpoint violates it by exactly 1/3 bit.
    endpoint_left=F(42+84-117)
    endpoint_right=F(1,2)*(42+50-84)+F(2,3)*(42+50-84)
    assert endpoint_right-endpoint_left==F(1,3)
    result=dict(verified=True,adjacency=b,
        exact_psd_checks=psd,indicator_controls=256,
        norm_exponents=dict(input=str(p),output='2'),
        minimum_palette_bits=palette_bits,maximum_W_bits=fiber_probability_exponent,
        auxiliary_information_inequality='I(W;UV)>=1/2 I(W;U)+2/3 I(W;V)',
        endpoint_information_margin=str(endpoint_right-endpoint_left),
        tensor_power_bound='H(W)<=40t for every admissible joint W on t copies of this fixed source',
        scope='Fixed alternative-core tensor only; no universal lower bound or proof of Q for all schemes.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
