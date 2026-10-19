"""Exact orbit screen: three five-variable Matus families on atomic roles.

All ordered distinct original/copy roles, all literal original conditioners,
all extra-copy conditioning counts allowed by the saved horizon, every k>=1.
No LP, no entropic realizability assertion. A discovered cut needs a separate
coefficient-level primary-source audit before use in a lower bound.
"""
import os
os.environ['OMP_NUM_THREADS']='1';os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
from fractions import Fraction as F
from math import lcm
import sys,json,time,argparse
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'.deps'))
import numpy as np
ap=argparse.ArgumentParser();ap.add_argument('--source',default='research_sprint1/exchangeable_8.json');ap.add_argument('--output',default=None);ap.add_argument('--distinct-copy-family3',action='store_true');args=ap.parse_args()
data=json.loads((ROOT/args.source).read_text());x=list(map(F,data['primal']));m=data['copies'];scale=lcm(*(v.denominator for v in x))
reps=[1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127]
def au(p):return any(all(p>>((i+j)%7)&1 for j in range(5))for i in range(7))
def ca(p):return min(sum(1<<((t+s*i)%7)for i in range(7)if p>>i&1)for t in range(7)for s in(-1,1))
ix={tuple(a):17+i for i,a in enumerate(data['free'])};hh=np.zeros((256,m+1),dtype=np.int64)
for t in range(256):
 tt=t|128 if au(t&127)else t
 for k in range(m+1):
  v=((x[reps.index(ca(tt&127))]if tt&127 else F(0))+int(bool(tt&128)and not au(tt&127)))if not k or tt&55==55 else x[ix[tt,k]]
  hh[t,k]=int(v*scale)
def roles(prefix=(),used=0,nv=0):
 if len(prefix)==5:
  yield prefix,used,nv;return
 for i in range(8):
  if not used>>i&1:yield from roles(prefix+(1<<i,),used|1<<i,nv)
 if nv<5:yield from roles(prefix+(1<<(8+nv),),used,nv+1)
start=time.monotonic();assignments=negative_contexts=evaluations=0;cuts=[];timedout=False
for rr,used,nv in roles():
 if args.distinct_copy_family3 and not(rr[3:]==(256,512)and all(r<256 for r in rr[:3])):continue
 if time.monotonic()-start>90:timedout=True;break
 assignments+=1
 rest=255^used;tt=[];t=rest
 while True:
  tt.append(t)
  if not t:break
  t=(t-1)&rest
 ts=np.repeat(np.array(tt,dtype=np.int64),m-nv+1);ks=np.tile(np.arange(m-nv+1,dtype=np.int64),len(tt))
 ent=[]
 for s in range(32):
  mask=0
  for j in range(5):
   if s>>j&1:mask|=rr[j]
  ent.append(hh[ts|(mask&255),ks+(mask>>8).bit_count()])
 def I(a,b,c=0):return ent[a|c]+ent[b|c]-ent[c]-ent[a|b|c]
 a,b,c,d,e=1,2,4,8,16
 ing=I(c,d,a)+I(c,d,b)+I(a,b)-I(c,d)
 bad=ing<0
 if not np.any(bad):continue
 negative_contexts+=int(np.count_nonzero(bad))
 families=[(I(a,c,e)+I(a,e,c),I(c,e,a),I(a,d,c)+I(a,c,d)),(I(b,c,e)+I(c,e,b),I(b,e,c),I(b,c,d)+I(c,d,b)),(I(c,d,e)+I(c,e,d),I(d,e,c),I(b,c,d)+I(c,d,b))]
 for fi,(corr,small,defect)in enumerate(families,1):
  if args.distinct_copy_family3 and fi!=3:continue
  linear=2*(ing+corr)-defect
  assert np.all(defect>=0)and np.all(corr>=0)and np.all(small>=0)
  nz=defect>0;denom=np.maximum(1,2*defect);near=np.floor_divide(-linear,denom)
  params=[np.ones(len(ts),dtype=np.int64),np.maximum(1,near),np.maximum(1,near+1)]
  unbounded=(defect==0)&(linear<0)
  if np.any(unbounded):
   extra=np.ones(len(ts),dtype=np.int64);extra[unbounded]=np.floor_divide(2*small[unbounded],-linear[unbounded])+1;params.append(extra)
  for kk in params:
   value=defect*kk*kk+linear*kk+2*small;evaluations+=int(np.count_nonzero(bad))
   for j in np.flatnonzero((value<0)&bad):
    cuts.append(dict(family=fi,roles=list(rr),original_conditioner=int(ts[j]),extra_copy_conditioner_count=int(ks[j]),k=int(kk[j]),twice_k_slack=str(F(int(value[j]),scale)),ingleton=str(F(int(ing[j]),scale))))
 if cuts:break
out=dict(source=args.source,source_families='Kaced-Romashchenko1207.5742 Theorem2(iii)'if args.distinct_copy_family3 else'Kaced-Romashchenko1207.5742 Theorem2(i)-(iii)',complete=not timedout and not cuts,assignments=assignments,negative_ingleton_contexts=negative_contexts,parameter_evaluations=evaluations,cuts=cuts,seconds=time.monotonic()-start,scope=('D=V1,E=V2; distinct original atomic A,B,C; all disjoint original conditioners and other-copy conditioner counts; every k>=1'if args.distinct_copy_family3 else'five distinct atomic roles, all disjoint literal original conditioners and allowed copy counts; every integer k>=1'))
Path(args.output or Path(__file__).with_suffix('.json')).write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2),flush=True)
