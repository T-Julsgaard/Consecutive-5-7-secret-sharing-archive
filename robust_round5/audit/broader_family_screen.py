"""Bounded exact integer family screen on selected nine-variable pair labels.

For every selected x,y and z=0 or22, minimizes Theorem11 over ALL aggregate
a,b,c,d (512 choices each) by separating its (a,b) and (c,d) blocks.
The integer parameter k is minimized analytically, so its full infinite
range k>=1 is covered. A k=0 output denotes the limiting infimum k->infinity.
"""
from source_family_screen import h,scale,mi,witness_path,stage,os,data
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import json,time,argparse
from math import isqrt

parser=argparse.ArgumentParser();parser.add_argument('--expanded',action='store_true');parser.add_argument('--seconds',type=int,default=240);args=parser.parse_args()
labels=sorted(set([1<<i for i in range(9)]+[22,23,54,55,86]+(data['free_auxiliary_sets']if args.expanded else [])))
rows=[];start=time.monotonic()
for z in(0,22):
  hz=h[z];v=[h[a|z] for a in range(512)]
  unions=[[h[a|b|z]for b in range(512)]for a in range(512)]
  for x,y in combinations(labels,2):
    if time.monotonic()-start>=args.seconds:break
    j=mi(x,y,z)
    f=[mi(x,y,a|z)for a in range(512)]
    d=[mi(x,a,y|z)+mi(y,a,x|z)for a in range(512)]
    fv=[f[a]+v[a]for a in range(512)]
    fb=[fv[b]+d[b]for b in range(512)]
    cd=(10**9,0,0);ab=[]
    for a in range(512):
      ua=unions[a];p=min((fv[b]-ua[b],b)for b in range(512))
      cand=(fv[a]+p[0]-j-hz,a,p[1])
      if cand<cd:cd=cand
      p=min((fb[b]-ua[b],b)for b in range(512))
      ab.append((fv[a]+p[0]-j-hz,p[1]))
    best=None
    for a in range(512):
      if d[a] == 0:
        candidate=(Fraction(ab[a][0]+cd[0],scale),0,a,ab[a][1],cd[1],cd[2])
        if best is None or candidate<best:best=candidate
      else:
        k0=max(1,isqrt(j//d[a]))
        for k in (k0,k0+1):
          value=k*(ab[a][0]+cd[0]+(k-1)*d[a])+j
          candidate=(Fraction(value,k*scale),k,a,ab[a][1],cd[1],cd[2])
          if best is None or candidate<best:best=candidate
    rows.append({'x':x,'y':y,'z':z,'minimum':str(best[0]),'k':best[1],'a':best[2],'b':best[3],'c':best[4],'d':best[5]})
    if best[0]<0:print('VIOLATION',rows[-1],flush=True)
    if len(rows)%100==0:print('family rows',len(rows),'/',len(labels)*(len(labels)-1),'seconds',round(time.monotonic()-start,2),flush=True)
print('rows',len(rows),'seconds',round(time.monotonic()-start,3),'negative',sum(Fraction(r['minimum']) < 0 for r in rows),flush=True)
Path(os.environ.get('CYCLIC_AUDIT_OUTPUT',str(Path(__file__).with_suffix('.json')))).write_text(json.dumps({'witness':str(witness_path),'stage':stage,'labels_xy':labels,'aggregate_choices':'all512','k_range':'all positive integers; k0 denotes an infinite-parameter infimum','rows':rows},indent=2)+'\n')
