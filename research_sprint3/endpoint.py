"""Scaled coupled endpoint LP with explicit proved face equations.

Discovery only; every claimed rational point requires an independent check.
Variables are 33 times normalized entropies, so all constants are integers.
"""
from pathlib import Path
import sys, json, argparse, time
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'research_sprint2'))
from coupled_sources import build,rotate,np,linprog,coo_matrix

FACE=(50,100,100,150,100,150,200,150,150,200,200,250,192,234,234,267,267)

def model(rotations,m):
    md=build(rotations,m,True); n=md['n'];zero=(0,)*len(rotations)
    eq=[];labels=[]
    def expr(terms):
        row=defaultdict(int);const=0
        for v,t,k in terms:
            rr,cc=md['affine'][t,tuple(k)];const+=v*cc*33
            for j,w in rr.items():row[j]+=v*w
        return tuple(sorted((j,v)for j,v in row.items()if v)),const
    def add(terms,value,label):
        rr,cc=expr(terms);eq.append((rr,value-cc));labels.append(label)
    for j,v in enumerate(FACE):eq.append((((j,1),),v));labels.append(['original',j])
    # Opposite inequality rows encode exact source recurrences.
    ub=[];ubl=[]
    for item,label in zip(md['items'],md['labels']):
        row,b=item
        if label[0]in('copy+','copy-'):eq.append((row,33*b));labels.append(label)
        else:ub.append((row,33*b));ubl.append(label)
    cert=json.loads((ROOT/'robust_round4/entropy/sharpened_k_4.json').read_text())
    for f,shift in enumerate(rotations):
        for k in range(1,min(m,4)+1):
            counts=list(zero);counts[f]=k
            for mask,value,name in ((22,150+k*(10-k),'U'),(23,200+k,'B'),(54,200+k,'C')):
                add([(1,rotate(mask,shift),counts)],value,['scalar',f,k,name])
            if k<=3:
                add([(1,rotate(86,shift),counts)],192+8*k-k*k,['scalar',f,k,'A'])
                def hh(mask):
                    return rotate(mask&255,shift)|(rotate(22,shift)if mask&256 else 0),counts if mask&256 else zero
                for lab,weight in cert['dual']:
                    if F(weight)<=0:continue
                    if lab[0]=='H':terms=[(1,*hh(511)),(-1,*hh(511^(1<<lab[1])))]
                    elif lab[0]=='I':
                        _,i,j,c=lab;terms=[(1,*hh(c|1<<i)),(1,*hh(c|1<<j)),(-1,*hh(c)),(-1,*hh(c|1<<i|1<<j))]
                    else:continue
                    add(terms,0,['dual_zero',f,k,lab])
    # Duplicates are harmless but removing them aids presolve.
    unique={}
    for (row,b),lab in zip(eq,labels):
        if row and row[0][1]<0:row=tuple((j,-v)for j,v in row);b=-b
        unique[(row,b)]=lab
    eq=list(unique);labels=[unique[x]for x in eq]
    def sparse(items):
        rr=[];cc=[];vv=[]
        for i,(row,b)in enumerate(items):
            for j,v in row:rr.append(i);cc.append(j);vv.append(v)
        return coo_matrix((vv,(rr,cc)),shape=(len(items),n)).tocsr(),np.array([b for row,b in items],dtype=float)
    A,b=sparse(ub);E,e=sparse(eq)
    return md,ub,ubl,eq,labels,A,b,E,e

def exact_ok(x,ub,eq):
    return all(v>=0 for v in x)and all(sum(v*x[j]for j,v in row)<=b for row,b in ub)and all(sum(v*x[j]for j,v in row)==b for row,b in eq)

def save_profile(out,x,md,rots,m):
    out.update(primal_scaled=list(map(str,x)),profile=[[t,*k,str(sum(F(v)*x[j]/33 for j,v in md['affine'][t,k][0].items())+md['affine'][t,k][1])]for t in range(256)for k in product(range(m+1),repeat=len(rots))])

def main(args):
    start=time.monotonic();rots=list(map(int,args.rotations.split(',')));md,ub,ubl,eq,eql,A,b,E,e=model(rots,args.copies)
    c=np.ones(md['n'])if args.objective=='sum'else np.zeros(md['n'])
    if args.objective=='random':c=np.random.default_rng(173).uniform(.5,1.5,size=md['n'])
    print('Endpoint',md['n'],len(ub),len(eq),flush=True)
    sol=linprog(c,A_ub=A,b_ub=b,A_eq=E,b_eq=e,bounds=(0,None),method=args.method,options={'time_limit':args.time_limit,'threads':1,'dual_feasibility_tolerance':1e-9,'primal_feasibility_tolerance':1e-9})
    out=dict(rotations=rots,copies=args.copies,scale=33,explicit_endpoint_face=True,status=int(sol.status),message=sol.message,method=args.method,objective=args.objective,free=md['free'],added_information_rows=md['cuts'],equations=[[label,str(v)]for label,(row,v)in zip(eql,eq)],exact=False)
    if sol.success:
        out['float_primal_scaled']=sol.x.tolist()
        for den in (1,2,6,33,1000,100000,10000000):
            x=[F(float(v)).limit_denominator(den)for v in sol.x]
            if exact_ok(x,ub,eq):out['exact']=True;out['max_denominator']=den;break
        save_profile(out,x,md,rots,args.copies)
        out['minimum_inequality_slack']=str(min(F(b)-sum(v*x[j]for j,v in row)for row,b in ub))
        out['nonzero_equality_residuals']=sum(sum(v*x[j]for j,v in row)!=b for row,b in eq)
        print('Success; rational exact',out['exact'],'minslack',out['minimum_inequality_slack'],'bad equalities',out['nonzero_equality_residuals'],flush=True)
    else:print(sol.message,flush=True)
    out['seconds']=time.monotonic()-start
    path=Path(__file__).with_name('endpoint_'+'_'.join(map(str,rots))+f'_m{args.copies}_{args.method}_{args.objective}.json');path.write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--rotations',default='0,3');p.add_argument('--copies',type=int,default=3);p.add_argument('--method',default='highs-ipm');p.add_argument('--objective',choices=['zero','sum','random'],default='sum');p.add_argument('--time-limit',type=float,default=45);main(p.parse_args())
