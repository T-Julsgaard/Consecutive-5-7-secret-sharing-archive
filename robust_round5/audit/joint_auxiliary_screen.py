"""Bounded joint (U,original-singleton) copy tests at the new 50/33 witness.

The two copied labels preserve their joint conditional marginal, rather than
being replaced by one aggregate. All eleven-variable Shannon inequalities
are imposed. Feasible records have exact integer primal verification.
"""
from copy_auxiliary_screen import ROOT,h,scale,closure,np,linprog,csr_matrix,F,lcm,combinations,Path,argparse,json,time

def main(args):
    closed=sorted({closure(m)for m in range(512)});index={m:i for i,m in enumerate(closed)}
    width=len(closed);n=3*width;rows={}
    def affine(mask):
        c=mask>>9
        return ({(c-1)*width+index[closure(mask&511)]:1},0)if c else({},h[mask])
    def add(terms):
        row={};offset=0
        for a,m in terms:
            r,c=affine(m);offset+=a*c
            for j,v in r.items():row[j]=row.get(j,0)+a*v
        key=(tuple(sorted((j,-v)for j,v in row.items()if v)),offset)
        if key[0] or key[1]<0:rows[key]=None
    for i in range(11):add([(1,2047),(-1,2047^(1<<i))])
    for i,j in combinations(range(11),2):
        rest=2047^(1<<i)^(1<<j);z=rest
        while True:
            add([(1,z|1<<i),(1,z|1<<j),(-1,z),(-1,z|1<<i|1<<j)])
            if z==0:break
            z=(z-1)&rest
    entries=list(rows);rr=[];cc=[];vv=[]
    for i,(row,_)in enumerate(entries):
        for j,v in row:rr.append(i);cc.append(j);vv.append(v)
    A=csr_matrix((np.array(vv,dtype=np.int64),(rr,cc)),shape=(len(entries),n))
    b=np.array([v for _,v in entries],dtype=np.int64)
    cases=[]
    for i in range(8):
        rest=255^(1<<i);k=rest
        while True:
            cases.append(([256,1<<i],k))
            if k==0:break
            k=(k-1)&rest
    cases.sort(key=lambda p:(-p[1].bit_count(),p[0][1],p[1]))
    if args.novel_four:
        # U is equivalent to E22 at this fixed witness. If K meets E, or
        # copied singleton lies in E, the copy coarsens <=3 original labels.
        # The old endpoint's complete3-copy family already covers those.
        cases=[(groups,k)for groups,k in cases if not(groups[1]&22)and not(k&22)]
    if args.offset:cases=cases[args.offset:]
    records=[];start=time.monotonic()
    for groups,k in cases:
        if len(records)>=args.max_cases or time.monotonic()-start>=args.seconds:break
        fixed={}
        def bind(c,mask,v):
            j=(c-1)*width+index[closure(mask)]
            if j in fixed:assert fixed[j]==v
            fixed[j]=v
        for subset in range(1,4):
            original=0
            for i,g in enumerate(groups):
                if subset>>i&1:original|=g
            z=k
            while True:
                bind(subset,z,h[original|z])
                if not z:break
                z=(z-1)&k
        union=groups[0]|groups[1]|k
        bind(3,511,h[511]+h[union]-h[k])
        bounds=[(fixed[j],fixed[j])if j in fixed else(0,None)for j in range(n)]
        sol=linprog(np.ones(n),A_ub=A,b_ub=b,bounds=bounds,method='highs',options={'time_limit':5,'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
        rec={'groups':groups,'K':k,'status':int(sol.status),'message':sol.message}
        if sol.success:
            for maxden in(1,2,4,8,16,33,66,132,264,1024,4096):
                values=[F(float(v)).limit_denominator(maxden)for v in sol.x];denom=lcm(*(v.denominator for v in values))
                if denom>10**10:continue
                nums=np.array([int(v*denom)for v in values],dtype=np.int64)
                assert int(np.abs(nums).max())<2**48 and int(np.abs(b).max())*denom<2**48
                exact=bool((A@nums<=b*denom).all())and all(nums[j]==v*denom for j,v in fixed.items())and bool((nums>=0).all())
                if exact:
                    rec.update(exact=True,denominator=denom,numerators=list(map(int,nums)))
                    break
            else:rec['exact']=False
        records.append(rec)
        if len(records)%10==0 or not sol.success:
            print('jointcopy',len(records),'/',len(cases),'groups',groups,'K',k,'status',sol.status,'seconds',round(time.monotonic()-start,2),flush=True)
            Path(args.output).write_text(json.dumps({'scale':scale,'closed_masks':closed,'rows':len(entries),'offset':args.offset,'records':records,'seconds':time.monotonic()-start},indent=2)+'\n')
        if sol.status==2:
            print('INFEASIBLE: exact dual and full variable-base model needed',flush=True)
            break
    Path(args.output).write_text(json.dumps({'description':__doc__,'scale':scale,'closed_masks':closed,'rows':len(entries),'candidate_count':len(cases),'offset':args.offset,'records':records,'seconds':time.monotonic()-start},indent=2)+'\n')
    print('DONE',len(records),'seconds',round(time.monotonic()-start,2),'statuses',{s:sum(r['status']==s for r in records)for s in range(5)},'exact',sum(r.get('exact',False)for r in records),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--seconds',type=int,default=300);p.add_argument('--max-cases',type=int,default=1024);p.add_argument('--offset',type=int,default=0);p.add_argument('--novel-four',action='store_true');p.add_argument('--output',default=str(Path(__file__).with_suffix('.json')));main(p.parse_args())
