"""Independent exact evaluation of recorded conditioned Zhang-Yeung violations."""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
import json
ROOT=Path(__file__).resolve().parents[2]
d=json.loads((ROOT/'research_sprint1/exchangeable_8.json').read_text());scan=json.loads((ROOT/'research_sprint1/scan_exchangeable_zy.json').read_text())
x=list(map(F,d['primal']));m=d['copies'];free={tuple(t):x[17+j] for j,t in enumerate(d['free'])}
reps=[1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127]
def authorized(p):return any(all(p&(1<<((s+j)%7)) for j in range(5))for s in range(7))
def h(mask):
    p=mask&127;t=mask&255;k=(mask>>8).bit_count()
    if authorized(p):t|=128
    if k and t&55!=55:return free[t,k]
    v=F(0)
    if p:
        orbit=min(sum(1<<((s+q*j)%7)for j in range(7)if p>>j&1)for q in(-1,1)for s in range(7))
        v=x[reps.index(orbit)]
    return v+int(bool(t&128)and not authorized(p))
minimum=F(0);example=None
for cut in scan['cuts']:
    atoms=cut['atoms'];available=[j for j in range(8,8+m)if j not in atoms]
    z=cut['conditioner_original']|sum(1<<j for j in available[:cut['conditioner_copies']]);a,b,c,e=[1<<j for j in atoms];terms=defaultdict(int)
    def mi(weight,u,v,w=0):
        w|=z
        for coef,mask in ((1,u|w),(1,v|w),(-1,w),(-1,u|v|w)):terms[mask]+=weight*coef
    mi(2,a,b,c);mi(1,a,b,e);mi(1,c,e);mi(-1,a,b);mi(1,a,c,b);mi(1,b,c,a)
    value=sum(coef*h(mask)for mask,coef in terms.items())
    assert value==F(cut['slack'])<0
    if value<minimum:
        minimum=value;example=dict(cut,entropy_expansion=[{'original_mask':mask&255,'copy_count':(mask>>8).bit_count(),'coefficient':coef,'entropy':str(h(mask))}for mask,coef in terms.items()if coef])
assert minimum==F(-2,33)
out={'source':'research_sprint1/exchangeable_8.json','verified_recorded_cuts':len(scan['cuts']),'minimum':str(minimum),'example':example,'meaning':'This exact Shannon witness is not almost entropic. It does not improve the bound for all perfect schemes.'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items()if k!='example'},indent=2));print('Example:',example['atoms'],example['conditioner_original'],example['conditioner_copies'])
