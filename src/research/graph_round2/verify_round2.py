"""Independent standard-library rank review of round-two saved matrices."""
import itertools
import json
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from verify_scheme import rank,validate

def partial(path):
    obj=json.loads(path.read_text());p=obj['field'];d=obj['secret_dim'];r=obj['random_dim'];shares=obj['shares']
    assert all(all(len(row)==d+r for row in block) for block in shares)
    assert all(rank(block,p)==len(block) for block in shares)
    assert all(rank(block,p)==rank([row[d:] for row in block],p) for block in shares)
    counts=[0,0,0]
    for i,j in itertools.combinations(range(7),2):
        joined=shares[i]+shares[j];information=rank(joined,p)-rank([row[d:] for row in joined],p)
        counts[min(j-i,7-j+i)-1]+=information
    cost=sum(map(len,shares));score=6*(counts[1]-counts[0])+7*(counts[2]-counts[0])-8*cost
    assert cost==obj['cost'] and counts==obj['counts'] and score==obj['best_dual_violation_numerator']
    return {'file':path.name,'singleton_private':True,'share_ranks':list(map(len,shares)),
            'pair_totals':counts,'cost':cost,'integer_dual_violation':score,'verified':True}

def run():
    directory=Path(__file__).parent
    pieces=[partial(path) for path in sorted(directory.glob('vector_d*.json'))]
    complete=[]
    for path in [directory/'sat_test_candidate.json',directory/'component_lift_F17.json',directory/'component_lift_F101.json',
                 ROOT/'entropy_round2'/'graph_8_5_F101.json',ROOT/'constructions'/'cyclic_5_7_8_5.json']:
        if path.exists():
            result=validate(json.loads(path.read_text()));assert result['valid']
            result.pop('leakage_profile');result['file']=path.relative_to(ROOT).as_posix();complete.append(result)
    result={'weighted_piece_witnesses':pieces,'perfect_schemes':complete}
    (directory/'independent_round2_verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__':run()
