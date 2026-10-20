"""Exact all-overlapping-four-group Ingleton audit of the local endpoint.

For each of five original labels, membership is either in the common
conditioner, or one of 16 group-membership patterns. Thus the raw normalized
ordered scope has exactly 17**5 choices. Pair symmetries reduce actual work.
This is a method limitation, not a distribution-realizability certificate.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import time


def main():
    start=time.monotonic()
    root=Path(__file__).resolve().parents[2]
    data=json.loads((root/'research_sprint10/candidates/local_profile.json').read_text())
    fractions=[F(data['profile'][str(k)])*33 for k in range(32)]
    assert all(x.denominator==1 for x in fractions)
    h=[int(x) for x in fractions]
    def info(a,b,c):
        return h[a|c]+h[b|c]-h[c]-h[a|b|c]
    mi=[[[info(a,b,c) for c in range(32)] for b in range(32)] for a in range(32)]
    shannon_rows=0
    for i in range(5):
        assert h[31]-h[31^(1<<i)]>=0
        shannon_rows+=1
        for j in range(i+1,5):
            for cond in range(32):
                if cond&((1<<i)|(1<<j))==0:
                    assert mi[1<<i][1<<j][cond]>=0
                    shannon_rows+=1
    assert shannon_rows==85
    raw=0; actual=0; minimum=None; witness=None; negatives=[]
    for e in range(32):
        groups=[mask for mask in range(32) if mask&e==0]
        for ia,a in enumerate(groups):
            for b in groups[ia:]:
                qab=mi[a][b]
                wab=1 if a==b else 2
                for ic,c in enumerate(groups):
                    vc=qab[c|e]-qab[e]
                    for d in groups[ic:]:
                        val=vc+qab[d|e]+mi[c][d][e]
                        raw+=wab*(1 if c==d else 2)
                        actual+=1
                        if minimum is None or val<minimum:
                            minimum=val; witness=[a,b,c,d,e]
                        if val<0 and len(negatives)<10:
                            negatives.append(dict(groups=[a,b,c,d],conditioner=e,value_33=val))
    assert raw==17**5
    out=dict(verified=True,profile_scope='five labels U,V,T,W,S conditioned on E22',
        integer_scale=33,elemental_shannon_rows=shannon_rows,
        ordered_normalized_scope=raw,symmetry_reduced_checks=actual,
        minimum_scaled_ingleton=minimum,minimum_witness=witness,
        negative_examples=negatives,all_grouped_four_variable_conclusions_satisfied=minimum>=0,
        elapsed_seconds=round(time.monotonic()-start,6),
        scope='Tests Ingleton as an inner-cone criterion, never as a universal entropy inequality. '
              'If minimum is nonnegative, every grouped/conditioned four-label profile is almost entropic; '
              'this does not establish a five-label almost-entropic realization.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
