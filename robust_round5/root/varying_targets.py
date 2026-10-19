"""Bounded entropy experiments with exact successive conditional AK recurrences.

At stage i copy a distinct original aggregate A_i over (M,z_(i-1)), then
reduce z_i over all original labels. With z0=E determined by M, this gives
H(T,U_i)=H(T,A_i,U_(i-1))-H(A_i|M), simultaneously for every T subset M.
The same formula follows from the proof of the source construction even
when the original target aggregate varies with i. No nesting is assumed.
"""
from pathlib import Path
from fractions import Fraction as Q
import sys,json,argparse,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'.deps'))
sys.path.insert(0,str(ROOT/'robust_round5/entropy'))
from aggregate_scan import model
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix


def run(targets,output,M=55,E=22):
    started=time.monotonic()
    # Only the union and functional intersection enter this model builder.
    # Keep the existing B,C presentation when M55/E22 are used.
    assert M==55 and E==22
    m=model(23,54);local=m['n']-17;n=17+len(targets)*local
    rows=[];bs=[];labels=[]
    def idx(j,stage):return j if j<17 else 17+(stage-1)*local+j-17
    def mapped(terms,stage):
        if stage==0:terms=[(v,(s&255)|E if s&256 else s) for v,s in terms]
        row,c=m['expr'](terms)
        return {idx(j,stage):Q(v) for j,v in row.items()},Q(c)
    def add(row,c,label):rows.append(row);bs.append(-Q(c));labels.append(label)
    for stage,a in enumerate(targets,1):
        for row,b,label in zip(m['rows'],m['b'],m['labels']):
            add({idx(j,stage):Q(v) for j,v in row.items()},-b,[stage]+label)
        contexts=[s for s in range(256) if s&M==s]
        for t in contexts:
            l,lc=mapped([(1,t|256)],stage)
            r,rc=mapped([(1,t|a|256),(-1,a|M),(1,M)],stage-1)
            row=dict(l)
            for j,v in r.items():row[j]=row.get(j,Q(0))-v
            row={j:v for j,v in row.items() if v};c=lc-rc
            add(row,c,[stage,'recurrence+',t]);add({j:-v for j,v in row.items()},-c,[stage,'recurrence-',t])
    rr=[];cc=[];vv=[]
    for i,row in enumerate(rows):
        for j,v in row.items():rr.append(i);cc.append(j);vv.append(float(v))
    A=coo_matrix((vv,(rr,cc)),shape=(len(rows),n)).tocsr()
    objective=np.zeros(n);objective[0]=1
    sol=linprog(objective,A_ub=A,b_ub=list(map(float,bs)),bounds=(0,None),method='highs',options={'time_limit':90})
    if not sol.success:raise RuntimeError(sol.message)
    x=[Q(float(v)).limit_denominator(10000000) for v in sol.x]
    y=[Q(float(-v)).limit_denominator(10000000) for v in sol.ineqlin.marginals]
    exact=all(v>=0 for v in x+y) and all(sum(v*x[j] for j,v in row.items())<=b for row,b in zip(rows,bs))
    dual=[Q(0)]*n
    for row,v in zip(rows,y):
        if v:
            for j,a in row.items():dual[j]+=a*v
    exact &= all(v>=(-1 if j==0 else 0) for j,v in enumerate(dual)) and sum(b*v for b,v in zip(bs,y))==-x[0]
    data=dict(description=__doc__,targets=targets,M=M,E=E,free=m['free'],bound=str(x[0]),exact=bool(exact),
              primal=list(map(str,x)),dual=[[labels[i],str(v)] for i,v in enumerate(y) if v],seconds=time.monotonic()-started)
    Path(output).write_text(json.dumps(data,indent=2)+'\n')
    print(targets,'bound',x[0],float(x[0]),'exact',exact,'terms',len(data['dual']),'seconds',round(data['seconds'],2),flush=True)
    return data


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--targets',default='86,30,86,30');args=p.parse_args()
    targets=list(map(int,args.targets.split(',')))
    run(targets,Path(__file__).with_name('targets_'+'_'.join(map(str,targets))+'.json'))
