"""Exact coordinate ranges for the symmetric linear8/5 endpoint CI face."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
import numpy as np
from scipy.optimize import linprog
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'entropy'))
from shannon import frac

def main():
    source=Path(__file__).resolve().parents[1]/'entropy'/'graph_ci_certificate.json'
    original=json.loads(source.read_text());n=len(original['primal']);A=original['A'];b=list(map(F,original['b']))
    A += [[1]+[0]*(n-1),[-1]+[0]*(n-1)];b += [F(8,5),-F(8,5)]
    ranges=[];certs=[]
    for j,rep in enumerate(original['representatives']):
        ends=[]
        for sign in(-1,1):
            c=np.zeros(n);c[j]=sign
            result=linprog(c,A_ub=np.array(A),b_ub=list(map(float,b)),bounds=(0,None),method='highs')
            assert result.success
            x=list(map(frac,result.x));y=list(map(lambda v:frac(-v),result.ineqlin.marginals))
            assert all(v>=0 for v in x+y)
            assert all(sum(F(a)*v for a,v in zip(row,x) if a)<=bound for row,bound in zip(A,b))
            assert all(sum(F(A[i][k])*y[i] for i in range(len(b)) if y[i] and A[i][k])>=(-sign if k==j else 0) for k in range(n))
            value=sum(a*v for a,v in zip(b,y))
            assert value==-sign*x[j]
            ends.append(x[j]);certs.append({'rep':rep,'sign':sign,'bound':str(x[j]),'primal':list(map(str,x)), 'dual':[[i,str(v)] for i,v in enumerate(y) if v]})
        ranges.append([rep,*map(str,ends)]);print(ranges[-1],flush=True)
    data={'description':'Graph symmetric8/5 face with one linear common-information auxiliary','source':'entropy/graph_ci_certificate.json','ranges':ranges,'certificates':certs}
    Path(__file__).with_name('graph_endpoint_face.json').write_text(json.dumps(data,separators=(',',':'))+'\n')

if __name__=='__main__':main()
