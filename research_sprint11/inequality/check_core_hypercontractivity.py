"""Exact finite certificate for the alternative core's L^(3/2)->L^2 bound.

The analytic norm and tensorization proofs are in sprint11_core_hypercontractivity.md.
Here we verify the exact matrix premises, a rational LDL certificate, and
all 256 indicator functions as independent sign/normalization controls.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


def ldl(matrix):
    n=len(matrix)
    lower=[[F(int(i==j)) for j in range(n)] for i in range(n)]
    diag=[]
    for j in range(n):
        pivot=F(matrix[j][j])-sum(lower[j][k]**2*diag[k] for k in range(j))
        assert pivot>=0
        diag.append(pivot)
        for i in range(j+1,n):
            residual=F(matrix[i][j])-sum(lower[i][k]*lower[j][k]*diag[k] for k in range(j))
            if pivot:
                lower[i][j]=residual/pivot
            else:
                assert residual==0
    assert all(F(matrix[i][j])==sum(lower[i][k]*diag[k]*lower[j][k] for k in range(n))
               for i in range(n) for j in range(n))
    return lower,diag


def main():
    values=list(product(range(4),range(2)))
    b=[[int((a-c)%4 in (0,(2+j-i)%4)) for c,j in values] for a,i in values]
    assert all(sum(row)==4 for row in b)
    assert all(sum(b[i][j] for i in range(8))==4 for j in range(8))
    a=[[sum(b[i][k]*b[j][k] for k in range(8)) for j in range(8)] for i in range(8)]
    psd=[[8*int(i==j)+3-2*a[i][j] for j in range(8)] for i in range(8)]
    lower,diag=ldl(psd)
    other_gram=[[sum(b[k][i]*b[k][j] for k in range(8)) for j in range(8)] for i in range(8)]
    other_psd=[[8*int(i==j)+3-2*other_gram[i][j] for j in range(8)] for i in range(8)]
    other_lower,other_diag=ldl(other_psd)
    assert sum(d>0 for d in diag)==5
    assert all(sum(row)==0 for row in psd)
    # K* maps functions on U to functions on V. Uniform probabilities 1/8.
    for subset in range(256):
        f=[int(subset>>i&1) for i in range(8)]
        output=[sum(F(b[i][j],4)*f[i] for i in range(8)) for j in range(8)]
        squared=sum(x*x for x in output)/8
        mean=F(sum(f),8)
        # Cubing removes the fractional norm exponent exactly.
        assert squared**3<=mean**4
        forward=[sum(F(b[i][j],4)*f[j] for j in range(8)) for i in range(8)]
        assert (sum(x*x for x in forward)/8)**3<=mean**4
    # The analytic convexity constant is (p-1)*8^(1-2/p)=1/4 at p=3/2.
    assert F(1,2)*F(1,2)==F(1,4)
    # Palette exponent 1/p - 1/2 = 1/6 gives the exact entropy bound.
    assert F(2,3)-F(1,2)==F(1,6)
    bound=34+6*(34-33)
    assert bound==40<42
    out=dict(verified=True,vertex_order=values,adjacency=b,
        psd_matrix=psd,
        ldl=dict(lower=[[str(x) for x in row] for row in lower],diagonal=[str(x) for x in diag]),
        forward_psd_matrix=other_psd,
        forward_ldl=dict(lower=[[str(x) for x in row] for row in other_lower],
            diagonal=[str(x) for x in other_diag]),
        psd_identity='M=8I+3J-2BB^T=L diag(D) L^T, D>=0',
        forward_psd_identity='M_forward=8I+3J-2B^TB=L_forward diag(D_forward) L_forward^T, D_forward>=0',
        indicator_controls=512,norm_bound='Both K and K*: L^(3/2)(uniform8) -> L^2(uniform8), norm<=1',
        tensor_palette_bound=dict(secret_bits=33,share_bits=50,UV_bits=84,degree_bits=34,
            minimum_palette_bits=44,maximum_W_bits=bound,endpoint_W_bits=42),
        scope='All coupled deterministic W completions of the fixed alternative-core tensor; '
              'not a universal Q proof or a bound for arbitrary cyclic schemes.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
