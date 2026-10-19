"""Local Shannon time-chain with exact Csirmaz entropy recurrences.

The construction premise, audited separately, is
H(T,U_(i+1))=H(T,A,U_i)-H(A|M), for every literal subtuple T of M.
U0=E, A=86, M=55, E=22. All original labels remain spectators.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,time
from aggregate_scan import model
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

def run(stages,mode,output,stationary=False):
    started=time.monotonic();m=model(23,54);local=m['n']-17;n=17+stages*local
    entries=[];bounds=[];sources=[]
    def idx(j,stage):return j if j<17 else 17+(stage-1)*local+j-17
    def mapped(terms,stage):
        if stage==0:terms=[(v,(s&255)|22 if s&256 else s) for v,s in terms]
        row,c=m['expr'](terms)
        return {idx(j,stage):v for j,v in row.items()},c
    def add(row,c,label):entries.append(row);bounds.append(-c);sources.append(label)
    for stage in range(1,stages+1):
        for row,b,label in zip(m['rows'],m['b'],m['labels']):add({idx(j,stage):v for j,v in row.items()},-b,[stage]+label)
        contexts=[0,23,54,55] if mode=='four' else [s for s in range(56) if s&55==s]
        for t in contexts:
            left,lc=mapped([(1,t|256)],stage)
            right,rc=mapped([(1,t|86|256),(-1,86|55),(1,55)],stage-1)
            row=dict(left)
            for j,v in right.items():row[j]=row.get(j,F(0))-v
            row={j:v for j,v in row.items() if v};c=lc-rc
            add(row,c,[stage,'exact+',t]);add({j:-v for j,v in row.items()},-c,[stage,'exact-',t])
    if stationary:
        assert stages>=2
        for mask in m['free']:
            left,lc=mapped([(1,mask)],stages);right,rc=mapped([(1,mask)],stages-1)
            row=dict(left)
            for j,v in right.items():row[j]=row.get(j,F(0))-v
            add(row,lc-rc,[stages,'fixed+',mask]);add({j:-v for j,v in row.items()},rc-lc,[stages,'fixed-',mask])
    rr=[];cc=[];vv=[]
    for i,row in enumerate(entries):
        for j,v in row.items():rr.append(i);cc.append(j);vv.append(float(v))
    A=coo_matrix((vv,(rr,cc)),shape=(len(entries),n)).tocsr();objective=np.zeros(n);objective[0]=1
    sol=linprog(objective,A_ub=A,b_ub=list(map(float,bounds)),bounds=(0,None),method='highs',options={'time_limit':90})
    if not sol.success:raise RuntimeError(sol.message)
    x=[F(float(v)).limit_denominator(10000000) for v in sol.x];y=[F(float(-v)).limit_denominator(10000000) for v in sol.ineqlin.marginals]
    exact=all(v>=0 for v in x+y) and all(sum(v*x[j] for j,v in row.items())<=bb for row,bb in zip(entries,bounds))
    aty=[F(0)]*n
    for row,v in zip(entries,y):
        if v:
            for j,a in row.items():aty[j]+=a*v
    exact &= all(v>=(-1 if j==0 else 0) for j,v in enumerate(aty)) and sum(a*v for a,v in zip(bounds,y))==-x[0]
    data=dict(description=__doc__,stages=stages,mode=mode,stationary=stationary,local_auxiliary_coordinates=local,free_auxiliary_sets=m['free'],bound=str(x[0]),exact=bool(exact),
        primal=list(map(str,x)),dual=[[sources[i],str(v)] for i,v in enumerate(y) if v],seconds=time.monotonic()-started)
    Path(output).write_text(json.dumps(data,indent=2)+'\n');print('exactchain',stages,mode,'bound',x[0],float(x[0]),'exact',exact,'terms',len(data['dual']),'seconds',round(data['seconds'],2),flush=True)
    return data

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--stages',type=int,nargs='+',default=[2,3,4,5,6,8]);p.add_argument('--mode',choices=['four','all'],default='all');p.add_argument('--stationary',action='store_true');args=p.parse_args()
    for stage in args.stages:run(stage,args.mode,Path(__file__).with_name(f'exact_{args.mode}_{stage}{"_stationary" if args.stationary else ""}.json'),args.stationary)
