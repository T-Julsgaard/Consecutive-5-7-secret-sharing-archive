"""Ahlswede--Koerner pair extension LP for arbitrary almost-entropic schemes.

Source: AK1/AK2 in Definition3.7, Optimizing extension techniques for discovering
non-algebraic matroids, doi:10.1007/s10801-025-01462-y. Every X' subset X is used.
"""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import argparse,json,time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from shannon import entropy,frac,transform

def build(left,right):
    fixed={s for s in range(256) if s&left==left or s|left==left}
    free=[s for s in range(256) if s not in fixed];index={s:17+i for i,s in enumerate(free)};n=17+len(free)
    hleft,bl=entropy(left);hright,br=entropy(right);hunion,bu=entropy(left|right)
    affine=[]
    for mask in range(512):
        s=mask&255
        if not mask&256 or s&left==left:
            a,b=entropy(s);affine.append((np.array(a+[0]*len(free),dtype=np.int64),b))
        elif s|left==left:
            a,b=entropy(s|right)
            affine.append((np.array([u+v-w for u,v,w in zip(hleft,a,hunion)]+[0]*len(free),dtype=np.int64),bl+b-bu))
        else:
            row=np.zeros(n,dtype=np.int64);row[index[s]]=1;affine.append((row,0))
    constraints={}
    def add(terms,label):
        row=np.zeros(n,dtype=np.int64);bound=0
        for mult,mask in terms:
            a,b=affine[mask];row-=mult*a;bound+=mult*b
        if np.any(row) or bound<0:constraints.setdefault((tuple(map(int,row)),bound),label)
    for i in range(9):add([(1,511),(-1,511^(1<<i))],f'H({i}|rest)')
    for i,j in combinations(range(9),2):
        rest=511^(1<<i)^(1<<j);k=rest
        while True:
            add([(1,k|1<<i),(1,k|1<<j),(-1,k),(-1,k|1<<i|1<<j)],f'I({i};{j}|{k})')
            if k==0:break
            k=(k-1)&rest
    items=list(constraints)
    return [list(v[0]) for v in items],[v[1] for v in items],[constraints[v] for v in items],free

def solve(left,right,output=None,fixed_base=None):
    A,b,labels,free=build(left,right);n=len(A[0]);c=[1]+[0]*(n-1)
    bounds=(0,None) if fixed_base is None else [(float(v),float(v)) for v in fixed_base]+[(0,None)]*len(free)
    sol=linprog(c,A_ub=csr_matrix(np.array(A)),b_ub=b,bounds=bounds,method='highs')
    if not sol.success:raise RuntimeError(sol.message)
    x=list(map(frac,sol.x));y=list(map(lambda v:frac(-v),sol.ineqlin.marginals))
    assert all(v>=0 for v in x+y)
    assert all(sum(F(a)*v for a,v in zip(row,x) if a)<=bound for row,bound in zip(A,b))
    if fixed_base is None:
        assert all(sum(F(A[i][j])*y[i] for i in range(len(b)) if A[i][j] and y[i])>=-c[j] for j in range(n))
        assert sum(F(a)*v for a,v in zip(b,y) if v)==-x[0]
    else:assert x[:17]==fixed_base
    data={'description':'AK pair extension (valid for almost-entropic polymatroids)',
        'left':left,'right':right,'lower_bound':str(x[0]),'variables':n,'constraints':len(b),'free_auxiliary_sets':free,
        'primal':list(map(str,x)),'dual':[[i,str(v)] for i,v in enumerate(y) if v],
        'active_source_inequalities':[[labels[i],str(v)] for i,v in enumerate(y) if v]}
    if fixed_base is not None:
        data['certificate_kind']='feasible_extension_with_fixed_base'
        del data['dual'];del data['active_source_inequalities']
    if output:Path(output).write_text(json.dumps(data,indent=2)+'\n')
    return data

def unify(source,output):
    data=json.loads(Path(source).read_text());base=list(map(F,json.loads(Path(__file__).with_name('shannon_certificate.json').read_text())['primal']))
    records=[]
    for i,entry in enumerate(data['records']):
        if list(map(F,entry['primal'][:17]))!=base:entry=solve(entry['left'],entry['right'],fixed_base=base)
        records.append(entry)
        if (i+1)%25==0 or i+1==len(data['records']):print(f'uniform witness {i+1}/{len(data["records"])}',flush=True)
    Path(output).write_text(json.dumps({'scope':data['scope'],'total_pairs':data['total_pairs'],'common_base_point':list(map(str,base)),'records':records},indent=2)+'\n')

def candidates():
    seen=set()
    for left in range(1,256):
        if left.bit_count()<2:continue
        for right in range(1,256):
            if left&right:continue
            if (left,right) in seen:continue
            seen.update((transform(left&127,s,r)|(left&128),transform(right&127,s,r)|(right&128)) for s in range(7) for r in (-1,1))
            yield left,right

def scan(seconds,output):
    start=time.monotonic();records=[]
    if Path(output).exists():records=json.loads(Path(output).read_text())['records']
    # Large/more-correlated left groups are tried first.
    pairs=sorted(candidates(),key=lambda p:(-p[0].bit_count(),-p[1].bit_count(),p))
    completed={(d['left'],d['right']) for d in records}
    for left,right in pairs:
        if (left,right) in completed:continue
        if time.monotonic()-start>seconds:break
        data=solve(left,right)
        records.append(data)
        print(f'{len(records)}/{len(pairs)}: AK({left},{right})={data["lower_bound"]} elapsed={time.monotonic()-start:.1f}',flush=True)
        Path(output).write_text(json.dumps({'scope':'disjoint nonempty pairs; left size>=2 modulo D7','total_pairs':len(pairs),'records':records},separators=(',',':'))+'\n')
        if F(data['lower_bound'])>F(3,2):break

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--left',type=int,default=43);p.add_argument('--right',type=int,default=212)
    p.add_argument('--scan-seconds',type=float);p.add_argument('--output',default=str(Path(__file__).with_name('ak_result.json')))
    p.add_argument('--unify')
    args=p.parse_args()
    if args.unify:unify(args.unify,args.output)
    elif args.scan_seconds:scan(args.scan_seconds,args.output)
    else:print(solve(args.left,args.right,args.output))
