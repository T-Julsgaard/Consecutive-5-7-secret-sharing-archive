"""Bounded exact non-Shannon separation on JOINT source-stage marginals.

Retains W1 and W2 from the full fourteen-variable stationary witness. The
four groups may overlap. A,B run over a finite selected dictionary involving
the source auxiliaries, while C,D run over every aggregate of the marginal.
This is a fixed-witness screen, not a universal lower-bound certificate.
"""
from pathlib import Path
from fractions import Fraction as Q
from math import lcm
from itertools import combinations
import sys,json,time,argparse
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'.deps'))
import numpy as np
REPS=[1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127]

def auth(m):return any(all(m>>(i+j)%7&1 for j in range(5))for i in range(7))
def orbit(m):return min(sum(1<<((s*i+t)%7)for i in range(7)if m>>i&1)for s in(-1,1)for t in range(7))
def table(path,stages):
    data=json.loads(Path(path).read_text());vals=list(map(Q,data['primal']));allw=((1<<data['stages'])-1)<<8
    def close(m):
        while True:
            old=m
            if auth(m&127):m|=128
            if m&allw:m|=22
            if m&55==55:m|=allw
            if data.get('stationary'):
                pair=(1<<(7+data['stages']))|(1<<(6+data['stages']))
                if m&pair:m|=pair
            if m==old:return m
    known={}
    for m in range(256):
        p=m&127;known[close(m)]=(vals[REPS.index(orbit(p))]if p else Q(0))+int(bool(m&128)and not auth(p))
    known.update({m:vals[17+i]for i,m in enumerate(data['free_auxiliary_sets'])})
    full=(1<<(8+len(stages)))-1;out=[]
    for m in range(full+1):
        original=m&255
        for j,s in enumerate(stages):
            if m>>(8+j)&1:original|=1<<(7+s)
        out.append(known[close(original)])
    scale=lcm(*(v.denominator for v in out))
    return np.array([int(v*scale)for v in out],dtype=np.int64),scale

def main(args):
    stages=list(map(int,args.stages.split(',')));assert len(stages)==2
    h,scale=table(ROOT/args.source,stages);full=len(h)-1;start=time.monotonic()
    # Deduplicate all literal aggregates by exact functional closure.
    def close(m):return m|sum(1<<j for j in range(10)if h[m|1<<j]==h[m])
    groups=np.array(sorted({close(m)for m in range(full+1)}),dtype=np.int64)
    selected={close(1<<i)for i in range(10)}|{close(m)for m in(22,23,54,55,86,128)}
    for u in(256,512,768):
        selected|={close(u|s)for s in[0]+[1<<i for i in range(8)]+[8,64,128,86,30]}
    selected=sorted(selected);records=[];cuts=[]
    for z in(0,22,128):
        gg=np.array(sorted({close(int(g)|z)for g in groups}),dtype=np.int64)
        def mi(a,b,c=z):return h[a|c]+h[b|c]-h[a|b|c]-h[c]
        cd=mi(gg[:,None],gg[None,:])
        for a,b in combinations(selected,2):
            if time.monotonic()-start>args.seconds:break
            if mi(a,b)<=0:continue
            v=mi(a,b,gg|z);dc=mi(a,gg,b|z)+mi(b,gg,a|z)
            base=v[:,None]+v[None,:]+cd-mi(a,b)
            low=int(base.min())
            if low>=0:continue
            zy=base+(v+dc)[:,None]
            lowzy=int(zy.min());minimum=Q(lowzy,scale)
            if lowzy<0:
                i,j=np.unravel_index(zy.argmin(),zy.shape)
                cuts.append(dict(kind='ZY',groups=list(map(int,(a,b,gg[i],gg[j],z))),slack=str(minimum)))
            bestd=base.argmin(axis=1);ing=base[np.arange(len(gg)),bestd]
            for i in range(len(gg)):
                g=int(ing[i]);d=int(dc[i]);v0=int(v[i]);assert d>=0
                if d==0:ss=[1]if g>=0 else[max(1,v0//(-g)+1)]
                else:
                    t=(-2*g-d)//(2*d);ss=sorted({1,max(1,t),max(1,t+1)})
                for s in ss:
                    value=s*g+v0+s*(s+1)//2*d
                    if value<0:cuts.append(dict(kind='Matus',s=s,groups=list(map(int,(a,b,gg[i],gg[bestd[i]],z))),slack=str(Q(value,scale))))
            records.append(dict(a=int(a),b=int(b),z=z,ingleton_minimum=str(Q(low,scale)),zy_minimum=str(minimum)))
            if cuts:break
        if cuts:break
    output=dict(description=__doc__,source=args.source,stages=stages,selected_labels=selected,all_aggregate_groups=len(groups),records=records,cuts=cuts,seconds=time.monotonic()-start)
    Path(__file__).with_name('joint_stage_'+args.stages.replace(',','_')+'.json').write_text(json.dumps(output,indent=2)+'\n')
    print('stages',stages,'labels',len(selected),'groups',len(groups),'negative Ingleton cases',len(records),'cuts',len(cuts),'seconds',round(output['seconds'],2),flush=True)
    if cuts:print(cuts[:12],flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--stages',default='1,2');p.add_argument('--seconds',type=int,default=120);p.add_argument('--source',default='robust_round5/entropy/joint_exact_6_stationary.json');main(p.parse_args())
