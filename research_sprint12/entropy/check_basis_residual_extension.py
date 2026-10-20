"""Exact closed-form Shannon extension for seven independent basis residuals.

The general construction is the truncation of a direct sum. No solver or
search is used. It demonstrates a limitation of these auxiliary equalities
alone, not an almost-entropic realization of the endpoint.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import time


def main():
    start=time.monotonic();root=Path(__file__).resolve().parents[2]
    face=json.loads((root/'research_sprint2/theory/original_face.json').read_text())['profile']
    authorized=[127^((1<<i)|(1<<((i+1)%7))) for i in range(7)]
    def canon(m):
        return min(sum(1<<((s+d*i)%7) for i in range(7) if m>>i&1) for s in range(7) for d in [-1,1])
    def value(m):
        p=m&127
        h=F(face[str(canon(p))]) if p else F(0)
        if m&128 and not any(p&a==a for a in authorized):h+=1
        scaled=h*33;assert scaled.denominator==1
        return int(scaled)
    old=[value(m) for m in range(256)]
    cap=old[255];assert cap==267
    residual=[cap-old[y] for y in authorized];assert residual==[17]*7
    h=[min(old[m&255]+17*(m>>8).bit_count(),cap) for m in range(1<<15)]
    assert h[:256]==old
    minimum=cap;rows=0
    for i in range(15):
        val=h[-1]-h[((1<<15)-1)^(1<<i)]
        assert val>=0;minimum=min(minimum,val);rows+=1
        for j in range(i+1,15):
            remainder=((1<<15)-1)^((1<<i)|(1<<j));cond=remainder
            while True:
                val=h[cond|(1<<i)]+h[cond|(1<<j)]-h[cond]-h[cond|(1<<i)|(1<<j)]
                assert val>=0;minimum=min(minimum,val);rows+=1
                if cond==0:break
                cond=(cond-1)&remainder
    assert rows==860175
    for i,y in enumerate(authorized):
        r=1<<(8+i)
        assert h[r]==17 and h[y|r]==cap
        assert h[y]+h[r]-h[y|r]==0
        assert h[127|r]==h[127]==cap
        assert h[y|r]==h[(1<<15)-1]
        assert sum(h[1<<j] for j in range(7) if y>>j&1)+h[r]==cap
    assert h[((1<<7)-1)<<8]==119
    out=dict(verified=True,original_labels=8,auxiliary_labels=7,integer_scale=33,
        formula='h_extension(A,J)=min(h_original(A)+17*|J|,267)',
        elemental_Shannon_rows=rows,minimum_slack=minimum,
        original_profile_preserved=True,all_authorized_five_residual_equalities=True,
        all_seven_residuals_mutually_independent=True,
        elapsed_seconds=round(time.monotonic()-start,6),
        scope='Polymatroid feasibility only. The auxiliary availability follows asymptotically from '
              'conditional source coding, but this particular truncated-direct-sum witness is not asserted entropic.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':main()
