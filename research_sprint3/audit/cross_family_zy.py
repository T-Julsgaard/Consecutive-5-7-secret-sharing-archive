"""Bounded exact mixed-family Zhang--Yeung test; no LP or generator imports.

One distinct source label is taken from each of two families, together
with each pair of original atoms. All 24 assignments to A,B,C,D are
checked, optionally conditioned on one of four original masks. Every
violating row is saved as a literal exact entropy coefficient list.
"""
from fractions import Fraction as Q
from itertools import combinations, permutations
from collections import defaultdict
from pathlib import Path
import argparse
import json
import time

def run(path):
    started=time.process_time()
    d=json.loads(Path(path).read_text())
    copies=d.get('copies',3)
    assert d['rotations']==[0,3]
    p={(r[0],tuple(r[1:-1])):Q(r[-1]) for r in d['profile']}
    cache={}
    def h(t):
        if t not in cache:
            k=((t>>8)&((1<<copies)-1)).bit_count(),((t>>(8+copies))&((1<<copies)-1)).bit_count()
            cache[t]=p[t&255,k]
        return cache[t]
    def mi(a,b,c=0):
        return [(1,a|c),(1,b|c),(-1,c),(-1,a|b|c)]
    conditioners=sorted({0,22,51,54})
    rows=set();violations=[]
    for x,y in combinations(range(8),2):
        atoms=(1<<x,1<<y,1<<8,1<<(8+copies))
        for q in conditioners:
            if q&((1<<x)|(1<<y)):continue
            for a,b,c,e in permutations(atoms):
                terms=defaultdict(int)
                for coef,row in [(2,mi(a,b,c|q)),(1,mi(a,b,e|q)),(1,mi(c,e,q)),(-1,mi(a,b,q)),(1,mi(a,c,b|q)),(1,mi(b,c,a|q))]:
                    for w,t in row:terms[t]+=coef*w
                key=tuple(sorted((t,w) for t,w in terms.items() if w))
                if key in rows:continue
                rows.add(key)
                slack=sum(w*h(t) for t,w in key)
                if slack<0:
                    violations.append(dict(atoms=[a,b,c,e],conditioner=q,slack=str(slack),literal_entropy_terms=[[w,t]for t,w in key]))
    violations.sort(key=lambda v:Q(v['slack']))
    return dict(source=str(path),scope='Tests this exact finite witness only; a violation excludes its almost-entropic realization, not every endpoint extension',source_labels=[8,8+copies],conditioners=conditioners,unique_ZY_rows=len(rows),violations=len(violations),minimum_slack=violations[0]['slack'] if violations else None,violating_rows=violations,seconds=time.process_time()-started)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('file');p.add_argument('--output',required=True)
    a=p.parse_args();out=run(a.file);Path(a.output).write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='violating_rows'},indent=2))
