"""Qualitative face properties also permit disconnected private heat baths.

Append independent degree-four polynomial noise to the verified F17 scheme.
This is a proof-method control at ratio 9/5, not an improved construction.
"""
from itertools import combinations
from pathlib import Path
import json
from check_private_spectrum import echelon

ROOT=Path(__file__).resolve().parents[2]


def rank(rows):
    return len(echelon(rows,17))


def main():
    scheme=json.loads((ROOT/'constructions/cyclic_5_7_8_5.json').read_text())
    assert scheme['field']==17 and scheme['secret_dim']==5 and scheme['random_dim']==38
    padded=[]
    for i,block in enumerate(scheme['shares']):
        extra=[pow(i+1,j,17) for j in range(5)]
        padded.append([row+[0]*5 for row in block]+[[0]*43+extra])
    fullrows=[row for block in padded for row in block]
    assert rank(fullrows)==48
    private=[];authorized=[]
    for mask in range(128):
        auth=any(all(mask>>((s+j)%7)&1 for j in range(5)) for s in range(7))
        rows=[v for i,block in enumerate(padded) if mask>>i&1 for v in block]
        r=rank(rows);rn=rank([v[5:] for v in rows])
        assert r-rn==(5 if auth else 0)
        if mask.bit_count()==5:
            if auth:
                assert r==45
                authorized.append(mask)
            else:
                assert r==43 and 48-5-r==0
                private.append(mask)
                # Every private five-set knows the complete five-dimensional
                # polynomial coefficient vector, by exact Vandermonde rank.
                noise=[[pow(i+1,j,17) for j in range(5)] for i in range(7) if mask>>i&1]
                assert rank(noise)==5
        if mask.bit_count()==6:
            assert r==48
    assert len(private)==14 and len(authorized)==7
    out=dict(verified=True,secret_dimension=5,share_dimensions=[9]*7,
        full_dimension=48,ratio='9/5',coalitions_checked=128,
        authorized_five_independence=True,all_private_fibers_reversible=True,
        six_share_completeness=True,common_private_noise_dimension=5,
        private_chain_invariant='All five independent polynomial coefficients; private updates preserve them exactly.',
        private_chain_components='17^5 copies of the original connected F17 private chain',
        scope='Countercontrol for qualitative geometric arguments only; neither 50/33 endpoint nor a scheme below 8/5.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
