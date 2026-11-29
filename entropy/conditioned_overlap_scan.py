"""All grouped four-variable Ingleton inequalities, with arbitrary conditioning.

Every group can overlap every other group. Remove common conditioning from
groups first, then use only symmetries fixing that conditioner. Integer scan.
"""
from fractions import Fraction as F
from math import lcm
from pathlib import Path
import json
import numpy as np
from shannon import entropy,transform,canonical

def main():
    cert=json.loads(Path(__file__).with_name('shannon_certificate.json').read_text());x=list(map(F,cert['primal']))
    hv=[]
    for mask in range(256):
        a,b=entropy(mask);hv.append(sum(F(u)*v for u,v in zip(a,x))+b)
    scale=lcm(*(v.denominator for v in hv));h=np.array([int(v*scale) for v in hv],dtype=np.int64)
    conditioners=[mask for mask in range(256) if canonical(mask&127)|(mask&128)==mask]
    minimum=0;witness=None;count=0;ab_count=0
    for e in conditioners:
        masks=np.array([s for s in range(256) if not s&e],dtype=np.int64)
        ht=h[masks|e]-h[e]
        mi=ht[:,None]+ht[None,:]-(h[(masks[:,None]|masks[None,:])|e]-h[e])
        transforms=[[transform(s&127,shift,r)|(s&128) for s in masks] for shift in range(7) for r in (-1,1) if transform(e&127,shift,r)|(e&128)==e]
        seen=set();local=0
        for ai,a in enumerate(masks):
            for bi in range(ai,len(masks)):
                b=masks[bi]
                if (int(a),int(b)) in seen:continue
                seen.update(tuple(sorted((t[ai],t[bi]))) for t in transforms)
                local+=1;count+=len(masks)**2
                v=h[a|masks|e]+h[b|masks|e]-h[a|b|masks|e]-h[masks|e]
                values=v[:,None]+v[None,:]+mi-mi[ai,bi]
                flat=int(values.argmin());ci,di=divmod(flat,len(masks));value=int(values[ci,di])
                if value<minimum:minimum=value;witness=[int(a),int(b),int(masks[ci]),int(masks[di]),int(e)]
        ab_count+=local
        print(f'E={e}, groups={len(masks)}, ABorbits={local}, min={F(minimum,scale)}',flush=True)
    result={'description':'All arbitrarily overlapping four-subset Ingleton inequalities with arbitrary common conditioner',
        'conditioner_orbits':len(conditioners),'AB_orbits_total':ab_count,'CD_pairs_checked_total':count,
        'minimum_slack':str(F(minimum,scale)),'witness':witness,'primal':list(map(str,x))}
    p=Path(__file__).with_name('ingleton_all_conditioned_scan.json');p.write_text(json.dumps(result,indent=2)+'\n');print(result)

if __name__=='__main__':main()
