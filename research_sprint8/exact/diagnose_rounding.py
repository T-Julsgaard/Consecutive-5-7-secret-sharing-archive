"""Exact comparison of saved coordinate rounding with coherent reconstruction."""
from fractions import Fraction
from pathlib import Path
import importlib.util
import json

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('refresh_builder', ROOT / 'research_sprint7/refresh/shared_secret.py')
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)


def main():
    original = json.loads((ROOT / 'research_sprint7/refresh/two_bases_ipm.json').read_text())
    exact = json.loads((HERE / 'two_bases_exact.json').read_text())
    n,maps,closures,fixed,free,rows = builder.build(exact['pairs'])
    x = [Fraction(original['profile_scaled'][z]) for z in free]
    y = [Fraction(exact['profile_scaled'][z]) for z in free]
    violations = []
    for i,(row,b) in enumerate(rows):
        slack = b-sum(a*x[j] for j,a in row)
        if slack < 0:
            violations.append((i,slack))
    worst,minimum = min(violations,key=lambda pair:pair[1])
    row,b = rows[worst]
    corrected = b-sum(a*y[j] for j,a in row)
    assert corrected >= 0
    out = dict(rounded_candidate_violations=len(violations),
               rounded_minimum_slack=str(minimum),
               exact_distinct_free_values=len(set(y)),
               exact_max_coordinate_denominator=max(q.denominator for q in y),
               rounding_denominator_bound=1000000000,
               example=dict(compressed_row=worst,coefficients=list(row),rhs=b,
                            rounded_slack=str(minimum),corrected_slack=str(corrected)),
               scope='Failure of coordinate-wise reconstruction, not model infeasibility')
    (HERE / 'rounding_diagnosis.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__ == '__main__':
    main()
