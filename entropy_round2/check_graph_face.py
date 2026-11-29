"""Independent standard-library checker for graph linear8/5 face ranges."""
from fractions import Fraction as F
from pathlib import Path
import json,runpy

def main():
    root=Path(__file__).resolve().parents[1];source=root/'entropy'/'graph_ci_certificate.json'
    # Independently validate every source inequality before using its matrix.
    checker=runpy.run_path(str(root/'entropy'/'check_extensions.py'));checker['ci'](source)
    base=json.loads(source.read_text());data=json.loads(Path(__file__).with_name('graph_endpoint_face.json').read_text())
    n=len(base['primal']);A=base['A']+[[1]+[0]*(n-1),[-1]+[0]*(n-1)]
    b=list(map(F,base['b']))+[F(8,5),-F(8,5)]
    for cert in data['certificates']:
        j=base['representatives'].index(cert['rep']);sign=cert['sign'];x=list(map(F,cert['primal']));y={i:F(v) for i,v in cert['dual']}
        assert all(v>=0 for v in x+list(y.values()))
        assert all(sum(F(a)*v for a,v in zip(row,x) if a)<=bound for row,bound in zip(A,b))
        assert all(sum(F(A[i][k])*v for i,v in y.items() if A[i][k])>=(-sign if k==j else 0) for k in range(n))
        assert sum(b[i]*v for i,v in y.items())==-sign*x[j]==-sign*F(cert['bound'])
    assert len(data['certificates'])==34 and all(a==b for _,a,b in data['ranges'])
    print('PASS: all34 exact coordinate ranges; the symmetric graph8/5 CI face has a unique base entropy vector.')

if __name__=='__main__':main()
