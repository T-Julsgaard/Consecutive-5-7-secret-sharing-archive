"""Explore coordinate ranges on the Shannon-optimal h(singleton)=3/2 face."""
from fractions import Fraction as F
import json
from pathlib import Path
from shannon import shannon_constraints,Simplex,NONEMPTY,frac

def main():
    A,b,labels=shannon_constraints()
    row=[0]*len(NONEMPTY);row[0]=1;A.append(row);b.append(1.5)
    row=[0]*len(NONEMPTY);row[0]=-1;A.append(row);b.append(-1.5)
    ranges={};certificates=[]
    for j,rep in enumerate(NONEMPTY):
        ends=[]
        for sign in (-1,1):
            c=[0]*len(NONEMPTY);c[j]=sign
            x,y,val=Simplex(A,b,c).solve();xf=list(map(frac,x));yf=list(map(frac,y))
            assert all(sum(F(a)*v for a,v in zip(row,xf))<=bound for row,bound in zip(A,b))
            assert all(v>=0 for v in xf+yf)
            assert all(sum(F(A[i][k])*yf[i] for i in range(len(b)))>=c[k] for k in range(len(c)))
            bound=sum(F(a)*v for a,v in zip(b,yf))
            assert bound==sum(F(a)*v for a,v in zip(c,xf))
            ends.append(sign*bound)
            certificates.append({'representative':rep,'sign':sign,'bound':str(bound),
                'primal':list(map(str,xf)), 'dual':[[i,str(v)] for i,v in enumerate(yf) if v]})
        low,high=ends
        ranges[str(rep)]=[str(low),str(high)]
    p=Path(__file__).with_name('optimal_face_ranges.json');p.write_text(json.dumps(ranges,indent=2)+'\n')
    p=Path(__file__).with_name('optimal_face_certificates.json');p.write_text(json.dumps({'certificates':certificates},indent=2)+'\n')
    for rep,ends in ranges.items():print(rep,ends)

if __name__=='__main__':main()
