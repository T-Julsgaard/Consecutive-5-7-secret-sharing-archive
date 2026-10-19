"""Find a coherent common-grid rounding; check any result exactly.

The integer solver only discovers a candidate. The exact row evaluation
and the independent literal-label checker supply the feasibility proof.
"""
from endpoint import *
from scipy.optimize import milp,Bounds,LinearConstraint
from scipy.sparse import vstack

def main():
    p=argparse.ArgumentParser();p.add_argument('--denominator',type=int,default=1);p.add_argument('--time-limit',type=float,default=45);a=p.parse_args()
    rots=[0,3];m=3;md,ub,ubl,eq,eql,A,b,E,e=model(rots,m)
    old=json.loads(Path(__file__).with_name('endpoint_0_3_m3_highs-ipm_sum.json').read_text())
    d=a.denominator;raw=np.array(old['float_primal_scaled'])*d
    lower=np.maximum(0,np.floor(raw+1e-6));upper=np.ceil(raw-1e-6)
    # First attempt stays in each float coordinate's containing grid cell.
    C=vstack((A,E)).tocsr();lo=np.concatenate((np.full(len(b),-np.inf),e*d));hi=np.concatenate((b*d,e*d))
    print('Coherent grid',d,'unfixed',int(np.sum(lower!=upper)),md['n'],flush=True)
    start=time.monotonic()
    sol=milp(np.zeros(md['n']),integrality=np.ones(md['n']),bounds=Bounds(lower,upper),constraints=LinearConstraint(C,lo,hi),options={'time_limit':a.time_limit,'threads':1,'node_limit':10000,'mip_rel_gap':0})
    out=dict(rotations=rots,copies=m,denominator=d,status=int(sol.status),message=sol.message,free=md['free'],added_information_rows=md['cuts'],explicit_endpoint_face=True,exact=False,seconds=time.monotonic()-start)
    if sol.x is not None:
        x=[F(round(v),d)for v in sol.x];out['exact']=exact_ok(x,ub,eq);save_profile(out,x,md,rots,m)
        print('Point exact:',out['exact'],flush=True)
    else:print(sol.message,flush=True)
    Path(__file__).with_name(f'coherent_grid_{d}.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':main()
