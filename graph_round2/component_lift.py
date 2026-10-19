"""Independent component-offset 8/5 lift; no construction-side rank imports.

The random row space is {w in F^14:sum w=0}. Vertex i uses the subspace
vanishing on its five incident atoms. Local secret maps use a vector constant
on each connected component of the cycle avoiding an atom's incident vertices.
"""
import argparse
import itertools
import json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from verify_scheme import validate,rank

ATOMS=[{i,(i+2)%7,(i+4)%7} for i in range(7)]+[{i,(i+3)%7} for i in range(7)]

def components(forbidden):
    remaining=set(range(7))-set(forbidden);result=[]
    while remaining:
        first=min(remaining);stack=[first];component=set();remaining.remove(first)
        while stack:
            v=stack.pop();component.add(v)
            for nxt in ((v-1)%7,(v+1)%7):
                if nxt in remaining:remaining.remove(nxt);stack.append(nxt)
        result.append(component)
    return result

def build(prime=101,nodes=None):
    nodes=nodes or list(range(1,15));parts=[components(atom) for atom in ATOMS]
    assert [len(x) for x in parts]==[3]*7+[2]*7
    labels=[{v:c for c,component in enumerate(groups) for v in component} for groups in parts]
    gamma=[[[(c*pow(nodes[a],k+1,prime))%prime for k in range(5)] for c in range(len(parts[a]))] for a in range(14)]
    shares=[]
    for v in range(7):
        allowed=[a for a in range(14) if v not in ATOMS[a]];pivot=allowed[-1]
        rows=[]
        for a in allowed[:-1]:
            secret=[(gamma[a][labels[a][v]][k]-gamma[pivot][labels[pivot][v]][k])%prime for k in range(5)]
            random=[(int(a==b)-int(pivot==b))%prime for b in range(13)]
            rows.append(secret+random)
        shares.append(rows)
    return {'name':'Independent component/Vandermonde lift for complement(C7)','field':prime,
            'secret_dim':5,'random_dim':13,'shares':shares,
            'minimal_authorized':[(1<<i)|(1<<j) for i in range(7) for j in range(i+1,7) if min(j-i,7-j+i)>1],
            'construction_metadata':{'atoms':[sorted(x) for x in ATOMS],
                 'components':[[sorted(c) for c in groups] for groups in parts],
                 'nodes':nodes,'component_vector_formula':'gamma_(a,c)=c*(x_a,x_a^2,x_a^3,x_a^4,x_a^5)',
                 'random_row_space':'sum of14 coordinates=0; use first13 coordinates as a basis chart'}}

def integer_determinant(matrix):
    """Fraction-free Bareiss elimination, independent of modular rank checks."""
    a=[list(row) for row in matrix];n=len(a);sign=1;previous=1
    if not n:return 1
    for k in range(n-1):
        if not a[k][k]:
            pivot=next((i for i in range(k+1,n) if a[i][k]),None)
            if pivot is None:return 0
            a[k],a[pivot]=a[pivot],a[k];sign=-sign
        pivot=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                numerator=a[i][j]*pivot-a[i][k]*a[k][j]
                assert numerator%previous==0
                a[i][j]=numerator//previous
        for i in range(k+1,n):a[i][k]=0
        previous=pivot
    return sign*a[-1][-1]

def certificate(scheme):
    p=scheme['field'];nodes=scheme['construction_metadata']['nodes'];parts=[components(a) for a in ATOMS]
    labels=[{v:c for c,component in enumerate(groups) for v in component} for groups in parts]
    pairs=[]
    for i,j in itertools.combinations(range(7),2):
        allowed=[a for a in range(14) if i not in ATOMS[a] and j not in ATOMS[a]]
        differences=[[(labels[a][i]-labels[a][j])*nodes[a]**(k+1) for k in range(5)] for a in allowed]
        restricted=[[x-y for x,y in zip(vector,differences[-1])] for vector in differences[:-1]]
        determinant=integer_determinant(restricted) if len(restricted)==5 else None
        pairs.append({'pair':[i,j],'distance':min(j-i,7-j+i),'common_allowed_atoms':allowed,
                      'component_differences':[labels[a][i]-labels[a][j] for a in allowed],
                      'same_component_atoms':[a for a in allowed if labels[a][i]==labels[a][j]],
                      'difference_rank':rank(restricted,p),
                      'integer_difference_determinant':determinant,
                      'determinant_mod_field':determinant%p if determinant is not None else None})
    return pairs

def run(prime=101):
    scheme=build(prime);result=validate(scheme);pairs=certificate(scheme)
    base=Path(__file__).parent
    product=1
    for entry in pairs:
        if entry['determinant_mod_field'] is not None:product=product*entry['determinant_mod_field']%prime
    record={'scheme_valid':result['valid'],'field':prime,'coalitions_checked':128,'pairs':pairs,
            'authorized_determinant_product_mod_field':product,
            'weighted_rank_conjecture_counterexample':{'share_cost':56,'pair_totals':[0,35,35],
              'integer_dual_violation':7,'formula':'6*(a2-a1)+7*(a3-a1)-8*cost'},
            'scope':'Direct deterministic component labels and nodes1,...,14; no random coefficient search.'}
    (base/f'component_lift_F{prime}_certificate.json').write_text(json.dumps(record,indent=2)+'\n')
    if result['valid']:(base/f'component_lift_F{prime}.json').write_text(json.dumps(scheme,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='leakage_profile'},indent=2))
    print('Authorized determinants:',[(entry['pair'],entry['determinant_mod_field']) for entry in pairs if entry['distance']>1])

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--field',type=int,default=101);args=parser.parse_args();run(args.field)
