"""Bounded Shannon certificate discovery for cyclic and path interval complements.

Requires NumPy/SciPy. Each solve has a 60-second solver limit and supports
at most fourteen retained participants. Exact independent verification must
pass before a certificate is exported. Publication checks are standard-library
only: python family_bounds/check_shannon_family.py.
"""
import sys,json
from itertools import combinations
from fractions import Fraction as F
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from pathlib import Path

def solve(n,j,cycle=False,output=None):
    assert 4 <= n <= 14 and 2 <= j < n
    full=(1<<n)-1;S=1<<n;allmask=(S<<1)-1
    reverse=lambda s:sum(1<<(n-1-i) for i in range(n) if s>>i&1)
    def orbit(s):
        vals=[s,reverse(s)]
        if cycle:
            for _ in range(n-1):
                vals += [((v<<1)&full)|(v>>(n-1)) for v in vals[-2:]]
        return min(vals)
    orbs=[orbit(s) for s in range(1<<n)];reps=sorted(set(orbs)-{0});index={v:i for i,v in enumerate(reps)}
    def auth(s):
        return any((s | sum(1<<((i+t)%n) for t in range(j)))==full
                   for i in range(n if cycle else n-j+1))
    def ent(s):
        a=s&full
        return (index[orbs[a]] if a else None, int(bool(s&S) and not auth(a)))
    rows=[];bs=[];labels=[];seen=set()
    def add(terms,label):
        row={};b=0
        for f,s in terms:
            h,c=ent(s);b+=f*c
            if h is not None:row[h]=row.get(h,0)-f
        row={h:v for h,v in row.items() if v};key=tuple(sorted(row.items())),b
        if key not in seen:
            seen.add(key);rows.append(row);bs.append(b);labels.append(label)
    for i in range(n+1):add([(1,allmask),(-1,allmask^(1<<i))],['H',i])
    for i,q in combinations(range(n+1),2):
        rest=allmask^((1<<i)|(1<<q));z=rest
        while True:
            add([(1,z|1<<i),(1,z|1<<q),(-1,z),(-1,z|1<<i|1<<q)],['I',i,q,z])
            if not z:break
            z=(z-1)&rest
    cap=len(reps)
    for i in range(n):rows.append({index[orbs[1<<i]]:1,cap:-1});bs.append(0);labels.append(['cap',i])
    ri=[];ci=[];vv=[]
    for i,row in enumerate(rows):
        for h,v in row.items():ri.append(i);ci.append(h);vv.append(v)
    A=coo_matrix((vv,(ri,ci)),shape=(len(rows),cap+1)).tocsr();c=[0]*cap+[1]
    sol=linprog(c,A_ub=A,b_ub=bs,bounds=(0,None),method='highs',options={'time_limit':60});assert sol.success,sol.message
    out={'n':n,'j':j,'cycle':cycle,'bound':str(F(float(sol.fun)).limit_denominator(100000)),'representatives':reps,
         'primal':[str(F(float(v)).limit_denominator(1000000)) for v in sol.x],
         'dual':[[labels[i],str(F(float(-v)).limit_denominator(1000000))] for i,v in enumerate(sol.ineqlin.marginals) if abs(v)>1e-9]}
    print({k:v for k,v in out.items() if k not in ('representatives','primal','dual')},'terms',len(out['dual']),flush=True)
    if output:
        from check_shannon_family import checker
        checker(out)
        Path(output).write_text(json.dumps(out,indent=2)+'\n')
    return out

if __name__ == '__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--n',type=int,default=10)
    parser.add_argument('--j',type=int,default=3)
    parser.add_argument('--path',action='store_true')
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    solve(args.n,args.j,cycle=not args.path,output=args.output)
