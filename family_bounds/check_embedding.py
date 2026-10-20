"""Independent finite controls for the all-parameter contraction proof.

The infinite claim is proved by the cyclic gap argument in the accompanying
note, rather than inferred from these bounded tests. All access tests below
use literal k-consecutive runs and do not use graph duality.
"""
from itertools import combinations
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from verify_scheme import rank


def path_access(a):
    missing = [i for i in range(6) if not a >> i & 1]
    return len(missing) < 2 or (len(missing) == 2 and missing[1] == missing[0] + 1)


def cycle_access(coalition, k, n):
    return any(all((start+t) % n in coalition for t in range(k))
               for start in range(n))


def audit_embedding(j, k):
    n = k+j
    selected = [0, 1, j, j+1, 2*j, 2*j+1]
    assert len(set(selected)) == 6 and max(selected) < n
    public = set(range(n)) - set(selected)
    outcomes = []
    for a in range(64):
        coalition = public | {selected[i] for i in range(6) if a >> i & 1}
        outcomes.append(cycle_access(coalition, k, n) == path_access(a))
    return outcomes


def linear_control():
    root = Path(__file__).resolve().parents[1]
    scheme = json.loads((root/'constructions/cyclic_5_7_8_5.json').read_text())
    field, d = scheme['field'], scheme['secret_dim']
    shares = scheme['shares']
    # Reveal participant 6. All remaining 64 coalitions must have exactly the
    # path-dual access rule after conditioning. Entropies are exact ranks.
    public = shares[6]
    public_rank = rank(public, field)
    for a in range(64):
        rows = public + [row for i in range(6) if a >> i & 1 for row in shares[i]]
        leaked = rank(rows, field) - rank([row[d:] for row in rows], field)
        assert leaked == (d if path_access(a) else 0)
    h = [rank(public + shares[i], field) - public_rank for i in range(6)]
    lhs = 25*(h[0]+h[5])+8*(h[2]+h[3])
    assert lhs >= 100*d
    return {'field': field, 'conditioned_coalitions': 64,
            'conditional_share_entropies_in_field_units': h,
            'weighted_lhs': lhs, 'weighted_rhs': 100*d}


def main():
    cases = 0
    for j in range(2, 21):
        for k in range(2*j+1, 2*j+9):
            assert all(audit_embedding(j, k)), (j, k)
            cases += 1
        # At the excluded boundary an extra authorized four-set appears.
        assert not all(audit_embedding(j, 2*j))
    # Six-point geometry proof: five internal gaps alternate 1,j-1. Each
    # two consecutive gaps sum to j, and the outer gap is >=j exactly when
    # k>=2j+1. These affine inequalities prove the embedding for all sizes.
    result = {'parameter_pairs_checked': cases, 'coalitions_checked': 64*cases,
              'excluded_boundary_controls': 19,
              'all_parameter_proof': 'internal gaps 1,j-1,1,j-1,1; outer gap k-j-1 >= j',
              'linear_positive_control': linear_control()}
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
