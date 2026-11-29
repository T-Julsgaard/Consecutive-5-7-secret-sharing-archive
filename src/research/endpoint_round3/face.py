"""Unsymmetrized original Shannon endpoint, with exact LP certificates."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json, sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'.deps'))
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

def auth(s):
    return any(s & (127 ^ (1<<i) ^ (1<<((i+1)%7))) == (127 ^ (1<<i) ^ (1<<((i+1)%7))) for i in range(7))

def build():
    rows={}
    def add(terms,label):
        row=[0]*127;b=0
        for k,m in terms:
            s=m&127
            if s: row[s-1]-=k
            b+=k*int(bool(m&128) and not auth(s))
        if any(row) or b<0:rows.setdefault((tuple(row),b),label)
    for i in range(8):add([(1,255),(-1,255^(1<<i))],['H',i])
    for i,j in combinations(range(8),2):
        rest=255^(1<<i)^(1<<j);k=rest
        while True:
            add([(1,k|1<<i),(1,k|1<<j),(-1,k),(-1,k|1<<i|1<<j)],['I',i,j,k])
            if not k:break
            k=(k-1)&rest
    result=[(list(a),F(b),label) for (a,b),label in rows.items()]
    for i in range(7):
        a=[0]*127;a[(1<<i)-1]=1;result.append((a,F(3,2),['cap',i]))
    return result

def transform(s,shift,reflection):
    return sum(1<<((shift+reflection*i)%7) for i in range(7) if s>>i&1)

def main():
    rows=build();A=csr_matrix(np.array([a for a,b,l in rows]));b=np.array([float(b) for a,b,l in rows])
    reps=sorted({min(transform(s,t,r) for t in range(7) for r in (-1,1)) for s in range(1,128)})
    certs=[];ranges={}
    for s in reps:
        ends=[]
        for sign in (-1,1):
            c=np.zeros(127);c[s-1]=-sign
            sol=linprog(c,A_ub=A,b_ub=b,bounds=(0,None),method='highs')
            assert sol.success,sol.message
            x=[F(float(v)).limit_denominator(1000000) for v in sol.x]
            y=[-F(float(v)).limit_denominator(1000000) for v in sol.ineqlin.marginals]
            assert all(v>=0 for v in x+y)
            assert all(sum(v*k for v,k in zip(x,a))<=bb for a,bb,l in rows)
            assert all(sum(yv*rows[i][0][j] for i,yv in enumerate(y) if yv)>= (sign if j==s-1 else 0) for j in range(127))
            bound=sum(yv*bb for yv,(a,bb,l) in zip(y,rows))
            assert bound==sign*x[s-1]
            ends.append(str(sign*bound))
            certs.append(dict(mask=s,sign=sign,bound=str(bound),primal=list(map(str,x)),dual=[[rows[i][2],str(v)] for i,v in enumerate(y) if v]))
        ranges[s]=ends;print(s,ends,flush=True)
    target=Path(__file__).with_name('face.json')
    target.write_text(json.dumps(dict(description='No symmetry assumed: original perfectness, H(S)=1, every share entropy <=3/2',ranges=ranges,certificates=certs),indent=2)+'\n')

if __name__=='__main__':main()
