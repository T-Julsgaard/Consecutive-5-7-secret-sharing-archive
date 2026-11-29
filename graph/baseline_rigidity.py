"""Exact linear-algebra certificates for two baseline compression obstructions.

Scope is deliberately narrow: fixed-source local linear postprocessing, OR
a global quotient of the entire baseline source row space with all share
images retained. Simultaneously changing both is not ruled out.
"""
import itertools
import json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from linalg import rref, nullspace

def rank(rows,p,width):return len(rref(rows,p,width)[1])

def coefficients(rows,target,p):
    # Solve transpose(rows)*c = target by exact elimination.
    n=len(rows);equations=[[rows[j][i] for j in range(n)]+[target[i]] for i in range(len(target))]
    reduced,pivots=rref(equations,p,n+1)
    assert n not in pivots and list(range(n))==pivots
    return [reduced[i][-1] for i in range(n)]

def verify():
    path=Path(__file__).with_name('baseline_graph_13_8.json')
    scheme=json.loads(path.read_text());p=scheme['field'];d=scheme['secret_dim'];width=d+scheme['random_dim']
    shares=scheme['shares'];secret=[[int(i==j) for i in range(width)] for j in range(d)]
    projections=[[] for _ in range(7)];edge_ranks={};forbidden=[];orthogonal_sum=[]
    for i,j in itertools.combinations(range(7),2):
        rows=shares[i]+shares[j];dim=rank(rows,p,width)
        distance=min(j-i,7-j+i)
        if distance>1:
            edge_ranks[f'{i}{j}']=dim
            assert dim=={2:25,3:26}[distance]
            if distance==3:
                for target in secret:
                    coefs=coefficients(rows,target,p)
                    projections[i].append(coefs[:13]);projections[j].append(coefs[13:])
        else:
            joined=rank(rows+secret,p,width)
            assert dim==21 and joined==29
            forbidden.append({'pair':[i,j],'share_sum_rank':dim,'sum_with_secret_rank':joined})
            orthogonal_sum.extend(nullspace(rows,p,width))
    projection_dims=[rank(block,p,13) for block in projections]
    assert projection_dims==[13]*7
    intersection_dim=width-rank(orthogonal_sum,p,width)
    assert intersection_dim==0
    result={'field':p,'ambient_dimension':width,'secret_dimension':d,
            'authorized_pair_share_sum_ranks':edge_ranks,
            'local_necessary_projection_span_dimensions':projection_dims,
            'forbidden_pair_sum_data':forbidden,
            'intersection_of_forbidden_pair_share_sums_dimension':intersection_dim,
            'scope':'Rules out fixed-source local linear postprocessing alone and secret-injective global quotient alone; no claim about their simultaneous combination.'}
    Path(__file__).with_name('baseline_rigidity_certificate.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__':verify()
