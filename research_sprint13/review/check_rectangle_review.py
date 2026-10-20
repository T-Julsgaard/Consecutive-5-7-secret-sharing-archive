"""Independent tiny rational control for the weighted rectangle normal form.

No root generator or checker is imported. Uses a binary core with an
independent nonuniform bit included in U and W.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


def marginal(law,coordinates):
    answer=defaultdict(F)
    for row,weight in law.items():
        answer[tuple(row[i] for i in coordinates)]+=weight
    return answer


def independent(law,a,b,c=()):
    ma=marginal(law,a);mb=marginal(law,b);mc=marginal(law,c)
    mac=marginal(law,a+c);mbc=marginal(law,b+c);mabc=marginal(law,a+b+c)
    for av,bv,cv in product(ma,mb,mc):
        assert mabc[av+bv+cv]*mc[cv]==mac[av+cv]*mbc[bv+cv]


def function(law,given,target):
    answer={}
    for row in law:
        key=tuple(row[i] for i in given)
        result=tuple(row[i] for i in target)
        assert key not in answer or answer[key]==result
        answer[key]=result
    return answer


def direct(law):
    assert sum(law.values())==1 and all(p>0 for p in law.values())
    assert marginal(law,(0,))=={(0,):F(1,2),(1,):F(1,2)}
    for mask in range(16):
        coordinates=tuple(i+1 for i in range(4) if mask>>i&1)
        if mask&5==5 or mask&6==6 or mask&11==11:
            function(law,coordinates,(0,))
        else:
            independent(law,(0,),coordinates)
    for pair in ((1,2),(1,4),(2,4),(3,4)):
        function(law,(0,)+pair,(0,1,2,3,4))
    independent(law,(1,),(3,));independent(law,(2,),(3,))
    independent(law,(1,),(2,),(0,3))


def main():
    law={}
    for s,c,k,i,j,r in product(range(2),repeat=6):
        row=(s,(s^c,i,r),(s^c^k,j),(c,k),(i^k^s,j^k,r))
        law[row]=F(1,32)*(F(1,3) if r==0 else F(2,3))
    direct(law)
    pu={u[0]:p for u,p in marginal(law,(1,)).items()}
    pv={v[0]:p for v,p in marginal(law,(2,)).items()}
    pt={t[0]:p for t,p in marginal(law,(3,)).items()}
    rebuilt={}
    f=lambda u,t:u[0]^t[0]
    g=lambda v,t:v[0]^t[0]^t[1]
    for t in pt:
        for s in (0,1):
            assert sum(p for u,p in pu.items() if f(u,t)==s)==F(1,2)
            assert sum(p for v,p in pv.items() if g(v,t)==s)==F(1,2)
        for u,v in product(pu,pv):
            if f(u,t)!=g(v,t):
                continue
            s=f(u,t);c,k=t
            w=(u[1]^k^s,v[1]^k,u[2])
            rebuilt[s,u,v,t,w]=2*pu[u]*pv[v]*pt[t]
    assert rebuilt==law
    bins=defaultdict(list)
    for row in law:
        s,u,v,t,w=row
        bins[u,v].append((s,t))
    for entries in bins.values():
        assert len(entries)==2 and {s for s,t in entries}=={0,1}
        assert len({pt[t] for s,t in entries})==1
    for coordinate,other in ((1,(2,3)),(2,(1,3)),(3,(1,2))):
        fibers=defaultdict(list)
        weights={1:pu,2:pv,3:pt}
        for row in law:
            weight=weights[other[0]][row[other[0]]]*weights[other[1]][row[other[1]]]
            fibers[row[coordinate],row[4]].append((row[0],weight))
        for entries in fibers.values():
            assert len(entries)==2 and {s for s,p in entries}=={0,1}
            assert len({p for s,p in entries})==1
    # Negative control: probability perturbation retains uniform S but breaks
    # at least one required local premise.
    bad=dict(law);same=[row for row in law if row[0]==0]
    bad[same[0]]+=F(1,10000);bad[same[1]]-=F(1,10000)
    try:
        direct(bad)
    except AssertionError:
        rejected=True
    else:
        raise AssertionError('probability perturbation not rejected')
    result=dict(verified=True,positive_rows=len(law),
        probabilities=sorted(str(p) for p in set(law.values())),
        entire_law_reconstructed=True,all_label_balance_fibers_verified=True,
        probability_mutation_rejected=rejected,
        scope='Independent actual-law control of the finite uniform-secret rectangle model, with nonuniform share and full-row probabilities.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
