"""Exact numerical distinctions omitted by qualitative mixing arguments."""
from fractions import Fraction as F
from pathlib import Path
import json
from check_private_spectrum import echelon

ROOT=Path(__file__).resolve().parents[2]


def canonical(mask):
    return min(sum(1<<((s+d*i)%7) for i in range(7) if mask>>i&1)
               for s in range(7) for d in [-1,1])


def diagnostic(h):
    E,A,B,C,M=22,86,23,54,55
    def info(a,b,c=0):
        return h(a|c)+h(b|c)-h(c)-h(a|b|c)
    defect=info(A,B,C)+info(A,C,B)
    mutual=info(B,C,E)
    target=info(A,M,E)
    assert defect>0
    return dict(singleton=str(h(1)),exceptional_four=str(h(43)),
        exceptional_four_total_correlation=str(4*h(1)-h(43)),
        full=str(h(127)),D=str(defect),J=str(mutual),r=str(target),
        J_over_D=str(mutual/defect),r_over_D=str(target/defect))


def main():
    face=json.loads((ROOT/'research_sprint2/theory/original_face.json').read_text())['profile']
    results={'forced_50_33_face':diagnostic(lambda a:F(face[str(canonical(a))]) if a else F(0))}
    for file in ['cyclic_5_7_8_5.json','cyclic_5_7_8_5_F101.json','cyclic_5_7_13_8.json']:
        scheme=json.loads((ROOT/'constructions'/file).read_text())
        cache={}
        def entropy(mask):
            if mask not in cache:
                rows=[row for i,block in enumerate(scheme['shares']) if mask>>i&1 for row in block]
                cache[mask]=F(len(echelon(rows,scheme['field'])),scheme['secret_dim'])
            return cache[mask]
        def averaged(mask):
            return sum((entropy(sum(1<<((s+d*i)%7) for i in range(7) if mask>>i&1))
                        for s in range(7) for d in [-1,1]),F(0))/14
        results[file]=diagnostic(averaged)
    assert results['forced_50_33_face']['r_over_D']=='9/2'
    assert results['forced_50_33_face']['J_over_D']=='8'
    assert all(v['r_over_D']=='1' for k,v in results.items() if k!='forced_50_33_face')
    out=dict(verified=True,normalization='H(secret)=1; actual profiles dihedrally averaged',
        tuples=dict(E=22,A=86,B=23,C=54,M=55),profiles=results,
        scope='Comparison of forced endpoint and known constructions only. No universal r/D or J/D inequality is asserted.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
