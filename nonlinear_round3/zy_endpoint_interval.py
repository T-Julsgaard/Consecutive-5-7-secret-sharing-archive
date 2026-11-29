"""Exact-integer exhaustive conditioned/overlapping ZY scan on endpoint line.

This reads the already certified Shannon face and only adds valid
Zhang--Yeung substitutions. No LP or floating arithmetic is used here.
"""
from fractions import Fraction as F
import json
from math import lcm
from pathlib import Path
import time
import numpy as np

VALUES={1:F(3,2),3:F(3),5:F(3),7:F(9,2),9:F(3),11:F(9,2),15:F(6),
        19:F(9,2),21:F(9,2),23:F(6),27:F(6),31:F(15,2),43:None,47:F(7),55:F(7),63:F(8),127:F(8)}

def transform(mask,shift,sign):
    return sum(1<<((shift+sign*i)%7) for i in range(7) if mask>>i&1)

def canonical(mask):return min(transform(mask,t,s) for t in range(7) for s in (-1,1))

def authorized(mask):return any(mask & (127^(1<<i)^(1<<((i+1)%7)))==(127^(1<<i)^(1<<((i+1)%7))) for i in range(7))

def h(mask,t):
    participant=mask&127;value=VALUES[canonical(participant)] if participant else F(0)
    if value is None:value=t
    return value+int(bool(mask&128) and not authorized(participant))

def slack(groups,t):
    a,b,c,d,e=groups
    def mi(a,b,e):return h(a|e,t)+h(b|e,t)-h(a|b|e,t)-h(e,t)
    return 2*mi(a,b,c|e)+mi(a,c,b|e)+mi(b,c,a|e)+mi(a,b,d|e)+mi(c,d,e)-mi(a,b,e)

def scan(t):
    start=time.monotonic();hv=[h(mask,t) for mask in range(256)]
    scale=lcm(*(v.denominator for v in hv));hh=np.array([int(v*scale) for v in hv],dtype=np.int64)
    conditioners=[mask for mask in range(256) if canonical(mask&127)|(mask&128)==mask]
    minimum=0;witness=None;count=ab_count=0
    for e in conditioners:
        masks=np.array([m for m in range(256) if not m&e],dtype=np.int64)
        ht=hh[masks|e]-hh[e]
        mis=ht[:,None]+ht[None,:]-(hh[(masks[:,None]|masks[None,:])|e]-hh[e])
        actions=[[transform(int(m)&127,shift,s)|(int(m)&128) for m in masks]
                 for shift in range(7) for s in (-1,1) if transform(e&127,shift,s)|(e&128)==e]
        seen=set();local=0
        for ai,a in enumerate(masks):
            for bi in range(ai,len(masks)):
                b=masks[bi]
                if (int(a),int(b)) in seen:continue
                seen.update(tuple(sorted((action[ai],action[bi]))) for action in actions)
                local+=1;count+=len(masks)**2
                ac=hh[a|masks|e];bc=hh[b|masks|e];abc=hh[a|b|masks|e]
                v=ac+bc-abc-hh[masks|e]
                u=2*v+2*hh[a|b|e]+ac+bc-2*abc-hh[a|e]-hh[b|e]
                values=u[:,None]+v[None,:]+mis-mis[ai,bi]
                flat=int(values.argmin());ci,di=divmod(flat,len(masks));value=int(values[ci,di])
                if value<minimum:minimum=value;witness=[int(a),int(b),int(masks[ci]),int(masks[di]),int(e)]
        ab_count+=local
    result={'t':str(t),'minimum_slack':str(F(minimum,scale)),'witness':witness,
            'conditioner_orbits':len(conditioners),'AB_orbits':ab_count,'CD_tests':count,
            'elapsed_seconds':round(time.monotonic()-start,3)}
    if witness is not None:assert slack(witness,t)==F(minimum,scale)
    return result

def run():
    upper=F(6);rounds=[]
    for _ in range(12):
        record=scan(upper);rounds.append(record);print(json.dumps(record),flush=True)
        if F(record['minimum_slack'])>=0:break
        witness=record['witness'];beta=slack(witness,F(0));alpha=slack(witness,F(1))-beta
        assert alpha<0
        new=-beta/alpha;assert F(23,4)<=new<upper
        record['affine_slack']={'constant':str(beta),'coefficient_of_t':str(alpha),'implied_upper':str(new)}
        upper=new
    else:raise RuntimeError('Iteration cap reached')
    result={'description':'All arbitrarily overlapping ZY groups and all common conditioners; dihedral/AB symmetry only',
            'exact_symmetric_endpoint_interval':['23/4',str(upper)],'rounds':rounds,
            'lower_point_justification':'Prior independently checked all-homogeneous-four-variable barrier at t=23/4',
            'raw_normalized_assignments':17**8}
    Path(__file__).with_name('zy_endpoint_interval.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2),flush=True)

if __name__=='__main__':run()
