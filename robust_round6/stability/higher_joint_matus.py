"""Exact conditional Ingleton consequences of the full joint-chain DM candidates.

Kaced--Romashchenko arXiv:1207.5742 Theorem2/Corollary1, with every fourth
aggregate label and all three conditional-Ingleton orientations. Source
premises are verified only at the saved rational witness, not universally.
"""
from pathlib import Path
from fractions import Fraction as F
import sys,json
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'robust_round6/root'))
from joint_stage_inequalities import table
h,scale=table(ROOT/'robust_round5/entropy/joint_exact_6_stationary.json',[1,2,3,4,5,6])
n=14
def cl(m):return m|sum(1<<i for i in range(n)if h[m|1<<i]==h[m])
groups=sorted({cl(m)for m in range(len(h))})
def mi(a,b,c=0):return int(h[a|c]+h[b|c]-h[c]-h[a|b|c])
def ing(c,d,a,b):return mi(c,d,a)+mi(c,d,b)+mi(a,b)-mi(c,d)
source=json.loads((ROOT/'robust_round6/root/joint_dm_1_2_3_4_5_6.json').read_text())
records=[];cuts=[]
for rec in source['nontrivial']:
    x,y,a=rec['x'],rec['y'],rec['a']
    assert mi(a,x,y)+mi(a,y,x)==0
    orientations=[(x,y,a),(a,y,x),(a,x,y)]
    for c,d,cond in orientations:
        best,b=min((ing(c,d,cond,b),b)for b in groups)
        out=dict(x=x,y=y,target=a,pair=[c,d],conditioner=cond,other_conditioner=b,slack=str(F(best,scale)))
        records.append(out)
        if best<0:cuts.append(out)
out=dict(source='robust_round5/entropy/joint_exact_6_stationary.json',stages=[1,2,3,4,5,6],primary='https://arxiv.org/html/1207.5742',family='Corollary1 I4prime/I5prime',tested=len(records)*len(groups),records=records,cuts=cuts)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print('conditional Ingleton candidates',len(records),'fourthgroups',len(groups),'tests',out['tested'],'cuts',len(cuts));print(cuts[:8])
