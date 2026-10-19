"""Exact bounded screen of three derived closed conditional inequalities.

All literal aggregates Z are covered modulo the two exchangeable-copy
symmetries of the declared input. Participant symmetrization is performed
while keeping Z fixed. This is a fixed-profile screen, not feasibility.
"""
from fractions import Fraction as F
from pathlib import Path
from math import lcm
import argparse,json,time

REPS = [1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127]

def transformed(p,s,d):
    return sum(1 << ((s+d*i)%7) for i in range(7) if p & (1<<i))

def screen(source, output=None):
    start = time.monotonic()
    data = json.loads(Path(source).read_text())
    if 'profile_scaled' in data:
        assert data['exact'], 'Require an independently checkable exact profile'
        hf = [F(v)/data['scale'] for v in data['profile_scaled']]
        den = lcm(*(v.denominator for v in hf))
        literal = [int(v*den) for v in hf]
        aggregates = [(z,dict(Z_mask=z)) for z in range(len(literal))]
        coverage = 'All literal aggregates in the declared full entropy profile'
    else:
        m,n = data['copies']
        hf = {(t,k,l):F(v) for t,k,l,v in data['profile']}
        den = lcm(*(v.denominator for v in hf.values()))
        hv = {key:int(v*den) for key,v in hf.items()}
        literal = [hv[p&255,((p>>8)&((1<<m)-1)).bit_count(),
                      (p>>(8+m)).bit_count()] for p in range(1<<(8+m+n))]
        aggregates = []
        for t in range(256):
            for k in range(m+1):
                for ell in range(n+1):
                    z = t | (((1<<k)-1)<<8) | (((1<<ell)-1)<<(8+m))
                    aggregates.append((z,dict(Z_original=t,V_count=k,W_count=ell,Z_mask=z)))
        coverage = 'All literal aggregates modulo declared within-family copy exchangeability'
    cert = json.loads(Path(__file__).with_name('approximate_common_information.json').read_text())
    rc = {int(k.split(':')[1]):int(F(v)*66) for k,v in cert['R'].items()}
    lc = {int(k.split(':')[1]):int(F(v)*66) for k,v in cert['lower_privacy_correction'].items()}
    permutations = {p:[transformed(p,s,d) for s in range(7) for d in (-1,1)]
                    for p in REPS}
    private = [127^((1<<i)|(1<<j)) for i in range(7) for j in range(i+1,7)
               if (j-i)%7 not in (1,6)]
    assert len(private) == 14
    delta66 = 66*sum(literal[1<<i] for i in range(7))*2 -100*14*literal[128]
    assert delta66 == 0
    records = {name:dict(minimum=None,negative_count=0,examples=[]) for name in
               ('conditioned_source_budget','conditioned_full_lower','approximate_common_information')}
    tested = 0
    for z,description in aggregates:
        hz = literal[z]
        hc = lambda p:literal[p|z]-hz
        hs = 14*hc(128)
        bars = {p:sum(hc(q) for q in permutations[p]) for p in REPS}
        rho = {p:bars[p]+hs-sum(hc(q|128) for q in permutations[p])
               for p in set(rc)|set(lc)}
        assert min(rho.values()) >= 0
        dz66 = 66*bars[1]-100*hs
        source_slack = dz66-sum(rc[p]*rho[p] for p in rc)
        lower_slack = (66*14*hc(127)-534*hs+18*dz66
                       -sum(lc[p]*rho[p] for p in lc))
        fullinfo = 14*(literal[127]-hc(127))
        singletoninfo = 2*sum(literal[1<<i]-hc(1<<i) for i in range(7))
        secretinfo = 14*(literal[128]-hc(128))
        eta = 14*max(literal[z|u]-literal[u] for u in private)
        common_slack = (57*delta66+3720*eta-66*fullinfo
                        -1188*singletoninfo-1386*secretinfo)
        values = (source_slack,lower_slack,common_slack)
        for name,value in zip(records,values):
            record=records[name]
            item=dict(description,slack=str(F(value,66*14*den)))
            if record['minimum'] is None or value < record['_minimum_integer']:
                record['minimum']=item;record['_minimum_integer']=value
            if value < 0:
                record['negative_count'] += 1
                if len(record['examples']) < 10:record['examples'].append(item)
        tested += 1
    for record in records.values():record.pop('_minimum_integer')
    out=dict(complete=True,verified_arithmetic=True,source=str(source),
             cases=tested,aggregate_coverage=coverage,
             common_denominator=str(den),records=records,seconds=time.monotonic()-start,
             scope='Necessary closed inequalities; no almost-entropic realization or endpoint infeasibility claim.')
    Path(output or Path(__file__).with_suffix('.json')).write_text(json.dumps(out,indent=2)+'\n')
    return out

if __name__ == '__main__':
    parser=argparse.ArgumentParser();parser.add_argument('profile');parser.add_argument('--output')
    args=parser.parse_args()
    print(json.dumps(screen(args.profile,args.output),indent=2))
