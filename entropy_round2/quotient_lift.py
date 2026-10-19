"""Test a coordinate quotient model suggested by the rigid linear8/5 endpoint.

Seven triple atoms T_i={i,i+2,i+4}, seven distance3 edge atoms E_i={i,i+3}.
Q_i spans its five incident atoms in F^14 modulo one full-support relation.
The test computes the maximal possible secret difference ranks of ANY lifts
agreeing on adjacent Wi intersections; no random failure is used as a proof.
"""
from pathlib import Path
import json,sys,random
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from linalg import rref,nullspace

def rank(a,p,width=None):return len(rref(a,p,width)[1])

def run(p,make_scheme=False):
    atoms=[{i,(i+2)%7,(i+4)%7} for i in range(7)]+[{i,(i+3)%7} for i in range(7)]
    vectors=[[int(i==j) for j in range(13)] for i in range(13)]+[[-1]*13]
    q=[[vectors[j] for j,incident in enumerate(atoms) if i in incident] for i in range(7)]
    w=[nullspace(space,p,13) for space in q]
    constraints=[]
    for i in range(7):
        j=(i+1)%7
        for v in nullspace(q[i]+q[j],p,13):
            row=[0]*91
            for k,a in enumerate(v):row[13*i+k]=a;row[13*j+k]=-a%p
            constraints.append(row)
    compatible=nullspace(constraints,p,91)
    results=[]
    for i in range(7):
        for j in range(i+1,7):
            intersection=nullspace(q[i]+q[j],p,13)
            difference=[[sum(v[k]*(g[13*i+k]-g[13*j+k]) for k in range(13))%p for g in compatible] for v in intersection]
            results.append({'pair':[i,j],'quotient_intersection':len(intersection),'max_difference_rank':rank(difference,p,len(compatible))})
    data={'description':'Exact coordinate-atom quotient lift test (restricted model)','field':p,
        'quotient_dimension':13,'q_dimensions':[rank(a,p,13) for a in q],'w_dimensions':[len(a) for a in w],
        'compatibility_constraint_rank':rank(constraints,p,91),'compatible_functionals':len(compatible),'pairs':results}
    Path(__file__).with_name(f'quotient_lift_F{p}.json').write_text(json.dumps(data,indent=2)+'\n')
    print('Quotient/lift capacities:',[(r['pair'],r['max_difference_rank']) for r in results],flush=True)
    if make_scheme:
        rng=random.Random(174291)
        for trial in range(100):
            gs=[]
            for _ in range(5):
                coeffs=[rng.randrange(p) for _ in compatible]
                gs.append([sum(a*g[k] for a,g in zip(coeffs,compatible))%p for k in range(91)])
            shares=[[[sum(v[k]*g[13*i+k] for k in range(13))%p for g in gs]+list(v) for v in w[i]] for i in range(7)]
            # Verify pair information exactly, using rank(M)-rank(M_random).
            leaks=[]
            for i in range(7):
                for j in range(i+1,7):
                    rows=shares[i]+shares[j]
                    leaks.append(rank(rows,p,18)-rank([row[5:] for row in rows],p,13))
            expected=[0 if (j-i)%7 in(1,6) else 5 for i in range(7) for j in range(i+1,7)]
            if leaks==expected:
                scheme={'name':'Quotient-atom lift for complement(C7)','field':p,'secret_dim':5,'random_dim':13,
                    'shares':shares,'minimal_authorized':[(1<<i)|(1<<j) for i in range(7) for j in range(i+1,7) if (j-i)%7 not in(1,6)],
                    'construction_metadata':{'seed':174291,'trial':trial,'atoms':[sorted(a) for a in atoms],'quotient_relation':'sum of14 atom generators=0','scalar_compatible_functionals':gs}}
                path=Path(__file__).with_name(f'graph_8_5_F{p}.json');path.write_text(json.dumps(scheme,indent=2)+'\n')
                print('FOUND candidate8/5 scheme',path,'trial',trial,flush=True)
                return scheme
        print('No full-recovery lift found in100trials',flush=True)

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument('--field',type=int,default=101);parser.add_argument('--make-scheme',action='store_true')
    args=parser.parse_args();run(args.field,args.make_scheme)
