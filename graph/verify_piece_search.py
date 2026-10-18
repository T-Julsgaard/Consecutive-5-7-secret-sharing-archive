"""Independent rank verification of stored stochastic-search witnesses."""
import itertools
import json
from pathlib import Path
from known_pieces import rank

def verify(path):
    obj=json.loads(path.read_text());p=obj.get('field',2);d=obj.get('secret_dim',1);n=obj['ambient']
    shares=[[[code//p**i%p for i in range(n)] for code in rows] for rows in obj['rows']]
    assert all(rank(a,p)==len(a) for a in shares)
    assert all(rank(a,p)==rank([r[d:] for r in a],p) for a in shares)
    counts=[0,0,0]
    for i,j in itertools.combinations(range(7),2):
        rows=shares[i]+shares[j]
        value=rank(rows,p)-rank([r[d:] for r in rows],p)
        dist=min(j-i,7-j+i);counts[dist-1]+=value
    cost=sum(map(len,shares));score=6*(counts[1]-counts[0])+7*(counts[2]-counts[0])-8*cost
    assert counts==obj['counts'] and cost==obj['cost']
    assert score==obj['best_dual_violation_numerator']
    return {'file':path.name,'field':p,'secret_dim':d,'cost':cost,'counts':counts,'score':score,'independent_rank_verified':True}

if __name__=='__main__':
    paths=sorted(set(Path(__file__).parent.glob('*search_F*.json')))
    print(json.dumps([verify(path) for path in paths],indent=2))
