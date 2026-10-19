"""Exact integer Zhang--Yeung separation on the nine-variable 50/33 witness.

Unlike the old original-eight-variable endpoint screen, this test allows the
new approximate common-part auxiliary in each of the four aggregates. Only
the stated unconditional (or fixed common conditioner) family is screened.
"""
from pathlib import Path
from fractions import Fraction as Q
from math import lcm
import json,sys,time,argparse
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'.deps'))
import numpy as np


def load_h(source=None,stage=1):
    data=json.loads((ROOT/(source or 'robust_round4/entropy/sharpened_k_4.json')).read_text())
    if 'local_auxiliary_coordinates' in data:
        local=data['local_auxiliary_coordinates'];assert local==len(data['free_auxiliary_sets'])
        data['primal']=data['primal'][:17]+data['primal'][17+(stage-1)*local:17+stage*local]
    vals=list(map(Q,data['primal']));reps=[1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127]
    def auth(p):return any(all(p>>(i+j)%7&1 for j in range(5))for i in range(7))
    def closure(m):
        old=-1
        while old!=m:
            old=m
            if auth(m&127):m|=128
            if m&256:m|=22
            if m&55==55:m|=256
        return m
    def orbit(p):return min(sum(1<<((s*i+t)%7)for i in range(7)if p>>i&1)for s in(-1,1)for t in range(7))
    known={}
    for mask in range(256):
        p=mask&127;v=(vals[reps.index(orbit(p))]if p else Q(0))+int(bool(mask&128)and not auth(p))
        key=closure(mask)
        if key in known:assert known[key]==v
        known[key]=v
    for i,m in enumerate(data['free_auxiliary_sets']):known[m]=vals[17+i]
    scale=lcm(*(v.denominator for v in vals))
    return np.array([int(known[closure(m)]*scale)for m in range(512)],dtype=np.int64),closure,scale


def run(conditioner=0,limit=120,source=None,stage=1,parameter_family=True):
    started=time.monotonic();h,close,scale=load_h(source,stage)
    groups=np.array(sorted({close(i|conditioner)for i in range(512)}),dtype=np.int64)
    def mi(a,b,c=conditioner):return h[a|c]+h[b|c]-h[a|b|c]-h[c]
    cd=mi(groups[:,None],groups[None,:]);checks=0;cuts=[];minval=0;min_ingleton=0
    matus_cuts=[];matus_min=Q(0)
    for ai,a in enumerate(groups):
        for b in groups[ai:]:
            if time.monotonic()-started>limit:break
            iab=mi(a,b)
            # If I(a;b|E)=0, every summand is already Shannon nonnegative.
            if iab<=0:continue
            v=mi(a,b,groups)
            base=v[:,None]+v[None,:]+cd-iab
            low_ing=int(base.min());min_ingleton=min(min_ingleton,low_ing)
            if low_ing>=0:
                # ZY and this Matus family are sums of this Ingleton term
                # and nonnegative CMIs. All c,d are therefore certified.
                checks+=len(groups)**2
                continue
            left=2*v+mi(a,groups,b)+mi(b,groups,a)
            values=left[:,None]+v[None,:]+cd-iab
            checks+=len(groups)**2
            low=int(values.min());minval=min(minval,low)
            if low<0:
                row,col=np.unravel_index(values.argmin(),values.shape)
                cuts.append(dict(groups=list(map(int,(a,b,groups[row],groups[col],conditioner))),slack=str(Q(low,scale))))
            # Matus's infinite four-variable family. Minimize the Ingleton
            # part over d once, then evaluate every integer s=1,...,64.
            dc=mi(a,groups,b)+mi(b,groups,a)
            bestd=base.argmin(axis=1);ing=base[np.arange(len(groups)),bestd]
            # Minimize the quadratic exactly on ALL positive integers s.
            for ci in range(len(groups))if parameter_family else []:
                g=int(ing[ci]);d=int(dc[ci]);v0=int(v[ci]);assert d>=0
                if d==0:
                    params=[1] if g>=0 else [max(1,v0//(-g)+1)]
                else:
                    vertex_floor=(-2*g-d)//(2*d)
                    params=sorted({1,max(1,vertex_floor),max(1,vertex_floor+1)})
                for s in params:
                    low=s*g+v0+(s*(s+1)//2)*d
                    matus_min=min(matus_min,Q(low,scale))
                    if low<0:
                        matus_cuts.append(dict(s=s,groups=list(map(int,(a,b,groups[ci],groups[bestd[ci]],conditioner))),slack=str(Q(low,scale))))
        else:continue
        break
    data=dict(description=__doc__,source=source,stage=stage,conditioner=conditioner,closed_groups=len(groups),tests=checks,
              minimum=str(Q(minval,scale)),ingleton_minimum=str(Q(min_ingleton,scale)),violations=cuts,matus_parameters=('all positive integers, exact quadratic minimization or nonnegative Ingleton shortcut'if parameter_family else 'not explicitly screened; follows if Ingleton minimum is nonnegative'),matus_minimum=str(matus_min)if parameter_family else None,matus_violations=matus_cuts,complete=time.monotonic()-started<=limit,seconds=time.monotonic()-started)
    prefix=('stage'+str(stage)+'_')if source else ''
    Path(__file__).with_name(prefix+'zy_extended_'+str(conditioner)+'.json').write_text(json.dumps(data,indent=2)+'\n')
    print({k:v for k,v in data.items()if k not in('description','violations','matus_violations')},'violations',len(cuts),'Matusviolations',len(matus_cuts),flush=True)
    if cuts:print(cuts[:8],flush=True)
    if matus_cuts:print(matus_cuts[:8],flush=True)
    return data


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--conditioner',type=int,default=0);p.add_argument('--limit',type=int,default=120);p.add_argument('--source');p.add_argument('--stage',type=int,default=1);p.add_argument('--zy-only',action='store_true');a=p.parse_args();run(a.conditioner,a.limit,a.source,a.stage,not a.zy_only)
