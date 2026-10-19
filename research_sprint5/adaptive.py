"""Sequential source families: second base contains every first-family source.

The second functionality and noise rate differ from simultaneous sources.
All discovery is exploratory until independently verified with exact arithmetic.
"""
from pathlib import Path
import os,sys,json,time,argparse
os.environ['OMP_NUM_THREADS']='1';os.environ['OPENBLAS_NUM_THREADS']='1'
from fractions import Fraction as F
from collections import defaultdict
from itertools import product,combinations
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT/'.deps'),str(ROOT/'entropy')]
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from shannon import NONEMPTY,canonical,authorized

def rot(t,s):return(t&128)|sum(1<<((i+s)%7)for i in range(7)if t>>i&1)
FACE=(50,100,100,150,100,150,200,150,150,200,200,250,192,234,234,267,267)

def build(m=4,n=2,shift=3,endpoint=True,extra_cuts=None):
    M0=55;a0=64;M1=rot(55,shift);a1=rot(64,shift)
    counts=list(product(range(m+1),range(n+1)))
    def close(t,k,l):
        if authorized(t&127):t|=128
        if t&M1==M1 and(k==m or t&M0==M0):l=0
        if t&M0==M0:k=0
        return t,k,l
    known={}
    for t in range(256):
        p=t&127;known[close(t,0,0)]=({NONEMPTY.index(canonical(p)):1}if p else{},int(bool(t&128)and not authorized(p))*33)
    free=sorted({close(t,k,l)for t in range(256)for k,l in counts}-set(known));index={key:17+i for i,key in enumerate(free)};nv=17+len(free)
    aff={}
    for t in range(256):
        for k,l in counts:
            key=close(t,k,l);aff[t,k,l]=known[key]if key in known else({index[key]:1},0)
    def expression(terms):
        rr=defaultdict(int);cc=0
        for coef,t,k,l in terms:
            row,c=aff[t,k,l];cc+=coef*c
            for j,v in row.items():rr[j]+=coef*v
        return tuple(sorted((j,v)for j,v in rr.items()if v)),cc
    ub={};eq={}
    def add(terms,label,value=0,equality=False):
        row,c=expression(terms)
        if equality:
            rhs=value-c
            if row and row[0][1]<0:row=tuple((j,-v)for j,v in row);rhs=-rhs
            eq[(row,rhs)]=label
        else:
            row=tuple((j,-v)for j,v in row)
            if row or c<0:ub.setdefault((row,c-value),label)
    for i in range(8):add([(1,255,m,n),(-1,255^(1<<i),m,n)],['H',i])
    for i,j in combinations(range(8),2):
        for t in range(256):
            if t&((1<<i)|(1<<j)):continue
            for k,l in counts:add([(1,t|1<<i,k,l),(1,t|1<<j,k,l),(-1,t,k,l),(-1,t|1<<i|1<<j,k,l)],['oo',i,j,t,k,l])
    for k,l in counts:
        for f,cap in enumerate((m,n)):
            this=(k,l);v=this[f]
            if v>=cap:continue
            kk=k+(f==0);ll=l+(f==1)
            for i in range(8):
                for t in range(256):
                    if t>>i&1:continue
                    add([(1,t|1<<i,k,l),(1,t,kk,ll),(-1,t,k,l),(-1,t|1<<i,kk,ll)],['ov',f,i,t,k,l])
            if v+2<=cap:
                for t in range(256):add([(2,t,kk,ll),(-1,t,k,l),(-1,t,k+2*(f==0),l+2*(f==1))],['vv',f,t,k,l])
        if k<m and l<n:
            for t in range(256):add([(1,t,k+1,l),(1,t,k,l+1),(-1,t,k,l),(-1,t,k+1,l+1)],['cross',t,k,l])
    for t in range(128):
        if t&M0==t:
            for k in range(1,m+1):add([(1,t,k,0),(-1,t|a0,k-1,0),(1,M0|a0,0,0),(-1,M0,0,0)],['copy0',t,k],equality=True)
        if t&M1==t:
            for k in range(m+1):
                for l in range(1,n+1):add([(1,t,k,l),(-1,t|a1,k,l-1),(1,M1|a1,m,0),(-1,M1,m,0)],['adaptive_copy',t,k,l],equality=True)
    if endpoint:
        for j,v in enumerate(FACE):eq[(((j,1),),v)]=['original',j]
        cert=json.loads((ROOT/'robust_round4/entropy/sharpened_k_4.json').read_text())
        for k in range(1,min(m,4)+1):
            for t,value,name in ((22,150+k*(10-k),'U'),(23,200+k,'B'),(54,200+k,'C')):add([(1,t,k,0)],['scalar',k,name],value,True)
            if k>3:continue
            add([(1,86,k,0)],['scalar',k,'A'],192+8*k-k*k,True)
            def hh(t):return(t&255)|(22 if t&256 else 0),k if t&256 else 0,0
            for lab,w in cert['dual']:
                if F(w)<=0:continue
                if lab[0]=='H':terms=[(1,*hh(511)),(-1,*hh(511^(1<<lab[1])))]
                elif lab[0]=='I':
                    _,i,j,t=lab;terms=[(1,*hh(t|1<<i)),(1,*hh(t|1<<j)),(-1,*hh(t)),(-1,*hh(t|1<<i|1<<j))]
                else:continue
                add(terms,['face_zero',k,lab],equality=True)
    cut_records=[]
    old=json.loads((ROOT/'research_sprint1/cuts_joint_matus5.json').read_text())['cuts']
    for f,shift_f in enumerate((0,shift)):
        for cut in old:
            nc=len({i for i in cut['atoms']if i>=8});own=cut['conditioner_copies']
            if own+nc>(m,n)[f]:continue
            z=rot(cut['conditioner_original'],shift_f)
            def atom(i):return(rot(1<<i,shift_f),0)if i<8 else(0,1<<(i-8))
            def join(*args):
                t=v=0
                for x,y in args:t|=x;v|=y
                return t,v
            for other in range((n,m)[f]+1):
                def hh(coef,pair):
                    t,v=pair;k,l=(own+v.bit_count(),other)if f==0 else(other,own+v.bit_count());return coef,t|z,k,l
                def mi(a,b,c=(0,0)):return[hh(1,join(a,c)),hh(1,join(b,c)),hh(-1,c),hh(-1,join(a,b,c))]
                def scale(coef,terms):return[(coef*v,t,k,l)for v,t,k,l in terms]
                if cut.get('family'):
                    a,b,c,d,e=map(atom,cut['atoms']);q=cut['k'];family=cut['family'];ing=mi(c,d,a)+mi(c,d,b)+mi(a,b)+scale(-1,mi(c,d))
                    if family=='i':extra=mi(a,c,e)+mi(a,e,c);small=mi(c,e,a);defect=mi(a,d,c)+mi(a,c,d)
                    elif family=='ii':extra=mi(b,c,e)+mi(c,e,b);small=mi(b,e,c);defect=mi(b,c,d)+mi(c,d,b)
                    else:extra=mi(c,d,e)+mi(c,e,d);small=mi(d,e,c);defect=mi(b,c,d)+mi(c,d,b)
                    terms=scale(2*q,ing+extra)+scale(2,small)+scale(q*(q-1),defect)
                else:
                    a,b,c,d=map(atom,cut['atoms']);terms=scale(2,mi(a,b,c))+mi(a,b,d)+mi(c,d)+scale(-1,mi(a,b))+mi(a,c,b)+mi(b,c,a)
                label=['information',f,cut,other];add(terms,label);cut_records.append(label)
    for cut in extra_cuts or []:
        row=defaultdict(int);z=cut['conditioner']
        def mi(a,b,c=0,w=1):
            for v,t in((1,a|c|z),(1,b|c|z),(-1,c|z),(-1,a|b|c|z)):row[t]+=w*v
        a,b,c,d=[1<<i for i in cut['atoms']]
        mi(a,b,c,2);mi(a,b,d);mi(c,d);mi(a,b,w=-1);mi(a,c,b);mi(b,c,a)
        terms=[(v,t&255,((t>>8)&((1<<m)-1)).bit_count(),(t>>(8+m)).bit_count())for t,v in row.items()if v]
        add(terms,['mixed_ZY',cut]);
    def matrix(rows):
        rr=[];cc=[];vv=[]
        for i,(row,b)in enumerate(rows):
            for j,v in row:rr.append(i);cc.append(j);vv.append(v)
        return coo_matrix((vv,(rr,cc)),shape=(len(rows),nv)).tocsr(),np.array([b for row,b in rows],dtype=float)
    ui=list(ub);ei=list(eq);A,b=matrix(ui);E,e=matrix(ei)
    return dict(n=nv,free=free,affine=aff,ub=ui,eq=ei,ub_labels=list(ub.values()),eq_labels=list(eq.values()),A=A,b=b,E=E,e=e,cuts=cut_records)

def exact_ok(x,md):return all(v>=0 for v in x)and all(sum(v*x[j]for j,v in row)<=b for row,b in md['ub'])and all(sum(v*x[j]for j,v in row)==b for row,b in md['eq'])
def save_profile(out,x,md,m,n):out['profile']=[[t,k,l,str(sum(F(v)*x[j]/33 for j,v in md['affine'][t,k,l][0].items())+F(md['affine'][t,k,l][1],33))]for t in range(256)for k in range(m+1)for l in range(n+1)]

def main(a):
    start=time.monotonic();extra=json.loads(Path(a.cuts).read_text())['violated_substitutions']if a.cuts else[];md=build(a.first,a.second,a.shift,not a.global_bound,extra)
    c=np.ones(md['n'])if not a.global_bound else np.array([1]+[0]*(md['n']-1))
    print('Adaptive model',md['n'],len(md['ub']),len(md['eq']),flush=True)
    sol=linprog(c,A_ub=md['A'],b_ub=md['b'],A_eq=md['E'],b_eq=md['e'],bounds=(0,None),method='highs-ipm',options={'threads':1,'time_limit':a.time_limit,'dual_feasibility_tolerance':1e-9,'primal_feasibility_tolerance':1e-9})
    out=dict(adaptive=True,rotations=[0,a.shift],copies=[a.first,a.second],scale=33,endpoint=not a.global_bound,status=int(sol.status),message=sol.message,free=md['free'],added_information_rows=md['cuts'],mixed_ZY_cuts=extra,exact=False)
    if sol.success:
        out['float_primal_scaled']=sol.x.tolist()
        for d in(1000,1000000,1000000000):
            x=[F(float(v)).limit_denominator(d)for v in sol.x]
            if exact_ok(x,md):out['exact']=True;break
        save_profile(out,x,md,a.first,a.second);out['bound']=str(x[0]/33)
        print('Numerical success bound',float(sol.x[0]/33),'rounded exact',out['exact'],flush=True)
    else:print(sol.message,flush=True)
    out['seconds']=time.monotonic()-start
    Path(__file__).with_name(f'adaptive_s{a.shift}_{a.first}_{a.second}'+('_global'if a.global_bound else'')+('_cuts'if a.cuts else'')+'.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--first',type=int,default=4);p.add_argument('--second',type=int,default=2);p.add_argument('--shift',type=int,default=3);p.add_argument('--time-limit',type=float,default=45);p.add_argument('--global-bound',action='store_true');p.add_argument('--cuts');main(p.parse_args())
