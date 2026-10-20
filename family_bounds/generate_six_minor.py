"""Bounded discovery/regeneration tool; requires NumPy and SciPy.

Run from any directory. Exports an exploratory primal/dual LP certificate
next to this script. The checked publication certificate omits the two cap
rows and proves a weighted inequality directly. Verification itself requires
only the standard library: python family_bounds/check_six_minor.py.
"""
import sys,json
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from itertools import combinations
from fractions import Fraction as F
from collections import defaultdict
from pathlib import Path

def build(n,holes=(0,3,5,6),path=False):
    full=(1<<n)-1;S=1<<n;W=2<<n
    E=full^sum(1<<v for v in holes);x=E|1<<holes[0];y=E|1<<holes[2];a=E|1<<holes[3];M=x|y
    def orb(s):
        if path:return min(s,sum(1<<(n-1-i) for i in range(n) if s>>i&1))
        return min(sum(1<<((sgn*i+d)%n) for i in range(n) if s>>i&1) for d in range(n) for sgn in (-1,1))
    os=[orb(s) for s in range(1<<n)];reps=sorted(set(os)-{0});ix={s:i for i,s in enumerate(reps)}
    def au(s): return any(s|((1<<i)|(1<<((i+1)%n)))==full for i in range(n-int(path)))
    def cl(s):
        if s&W:s|=E
        if s&M==M:s|=W
        if au(s&full):s|=S
        return s
    known={}
    for s in range(1<<(n+1)):
        p=s&full;known[cl(s)]=({ix[os[p]]:F(1)} if p else {},F(bool(s&S) and not au(p)))
    free=sorted({cl(s) for s in range(1<<(n+2))}-set(known));fi={s:len(reps)+i for i,s in enumerate(free)}
    def h(s):
        t=cl(s)
        return known[t] if t in known else ({fi[t]:F(1)},F(0))
    def expr(terms):
        row=defaultdict(F);c=F(0)
        for f,s in terms:
            r,k=h(s);c+=f*k
            for j,v in r.items():row[j]+=f*v
        return {j:v for j,v in row.items() if v},c
    rows=[];bs=[];labels=[];seen=set()
    def add(terms,label):
        r,c=expr(terms);r={j:-v for j,v in r.items()};key=tuple(sorted(r.items())),c
        if key in seen:return
        seen.add(key);rows.append(r);bs.append(c);labels.append(label)
    allmask=(1<<(n+2))-1
    for i in range(n+2):add([(1,allmask),(-1,allmask^(1<<i))],['H',i])
    for i,j in combinations(range(n+2),2):
        rest=allmask^((1<<i)|(1<<j));k=rest
        while True:
            add([(1,k|(1<<i)),(1,k|(1<<j)),(-1,k),(-1,k|(1<<i)|(1<<j))],['I',i,j,k])
            if not k:break
            k=(k-1)&rest
    D=[(1,a|y),(1,M),(-1,y),(-1,a|M),(1,a|x),(1,M),(-1,x),(-1,a|M)]
    J=[(1,x),(1,y),(-1,M),(-1,E)]
    r=[(1,a|W),(1,M|W),(-1,W),(-1,a|M|W)]
    e=[(1,x|W),(-1,x),(1,y|W),(-1,y)]
    return locals()

def solve(n,holes,ks=(4,),save=False,path=False):
    m=build(n,holes,path);rows=m['rows'];bs=m['bs'];labels=m['labels'];expr=m['expr'];N=len(m['reps'])+len(m['free']);results=[]
    for k in ks:
        terms=[(F(k+1,2)*f,s) for f,s in m['D']]+[(F(1,k)*f,s) for f,s in m['J']]+[(-f,s) for f,s in m['r']+m['e']]
        ext,b=expr(terms);newrows=rows+[{j:-v for j,v in ext.items()}];newbs=bs+[b]
        ri=[];ci=[];vv=[]
        for i,row in enumerate(newrows):
            for j,v in row.items():ri.append(i);ci.append(j);vv.append(float(v))
        c=[0]*N
        if path:
            for i in range(n):newrows.append({m['ix'][m['os'][1<<i]]:F(1),N:F(-1)});newbs.append(F(0))
            ri=[];ci=[];vv=[]
            for i,row in enumerate(newrows):
                for j,v in row.items():ri.append(i);ci.append(j);vv.append(float(v))
            c.append(1)
        else:c[m['ix'][1]]=1
        A=coo_matrix((vv,(ri,ci)),shape=(len(newrows),len(c))).tocsr()
        sol=linprog(c,A_ub=A,b_ub=list(map(float,newbs)),bounds=(0,None),method='highs');assert sol.success,sol.message
        result={'n':n,'holes':holes,'k':k,'bound':str(F(float(sol.fun)).limit_denominator(100000))}
        print(result,flush=True);results.append(result)
        if save:
            labs=labels+[['extension',k]]+([['cap',i] for i in range(n)] if path else [])
            result.update(path=path,representatives=m['reps'],free=m['free'],primal=[str(F(float(v)).limit_denominator(1000000)) for v in sol.x],dual=[[labs[i],str(F(float(-v)).limit_denominator(1000000))] for i,v in enumerate(sol.ineqlin.marginals) if abs(v)>1e-9])
            Path(__file__).with_name('six_minor_regenerated.json').write_text(json.dumps(result,indent=2)+'\n')
    return results

if __name__ == '__main__':
    solve(6,(2,5,0,1),ks=(4,),save=True,path=True)
