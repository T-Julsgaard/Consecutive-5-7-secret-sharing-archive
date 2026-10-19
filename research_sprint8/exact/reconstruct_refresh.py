"""Bounded exact active-equation reconstruction, without an optimizer.

Only an independently checked rational point counts as a certificate.
Integer elimination enforces whole equations, rather than rounding entries.
"""
from collections import Counter
from fractions import Fraction
from functools import reduce
from math import gcd
from pathlib import Path
import argparse
import importlib.util
import json
import time

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('refresh_builder', ROOT / 'research_sprint7/refresh/shared_secret.py')
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--tolerance', type=float, default=1e-8)
    parser.add_argument('--seconds', type=float, default=45)
    parser.add_argument('--denominator', type=int, default=1000000)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    data = json.loads((ROOT / 'research_sprint7/refresh/two_bases_ipm.json').read_text())
    n, maps, closures, fixed, free, rows = builder.build(data['pairs'])
    assert free == data['free_entropies']
    x = data['float_free_scaled']
    slacks = [b-sum(v*x[j] for j,v in row) for row,b in rows]
    selected = sorted((len(row),i) for i,((row,b),slack) in enumerate(zip(rows,slacks)) if abs(slack) <= args.tolerance)
    report = dict(tolerance=args.tolerance, variables=len(free), rows=len(rows),
                  float_minimum_slack=min(slacks), selected_equations=len(selected),
                  denominator_limit=args.denominator, exact=False)
    pivots = {}
    start = time.monotonic()
    maximum_width = 0
    status = 'reduced'
    processed = 0
    for _, idx in selected:
        if time.monotonic()-start > args.seconds:
            status = 'bounded_elimination_timeout'
            break
        row,b = rows[idx]
        a = dict(row)
        while a:
            p = max(a)
            if p not in pivots:
                break
            old,c = pivots[p]
            av,bv = a[p],old[p]
            common = gcd(av,bv)
            mul,sub = bv//common,av//common
            a = {j:v*mul for j,v in a.items()}
            for j,v in old.items():
                val = a.get(j,0)-sub*v
                if val:
                    a[j] = val
                else:
                    a.pop(j,None)
            b = b*mul-sub*c
            div = reduce(gcd, a.values(), abs(b))
            if div > 1:
                a = {j:v//div for j,v in a.items()}
                b //= div
            if time.monotonic()-start > args.seconds:
                status = 'bounded_elimination_timeout'
                break
        if status != 'reduced':
            break
        if not a:
            if b:
                report['inconsistent_selected_equation'] = idx
                status = 'inconsistent_near_active_equations'
                break
        else:
            p = max(a)
            if a[p] < 0:
                a = {j:-v for j,v in a.items()}
                b = -b
            pivots[p] = a,b
            maximum_width = max(maximum_width,len(a))
        processed += 1
    report.update(status=status, rank=len(pivots), processed_equations=processed,
                  maximum_pivot_width=maximum_width, elimination_seconds=time.monotonic()-start)
    if status == 'reduced':
        y = [Fraction(v).limit_denominator(args.denominator) for v in x]
        for p in sorted(pivots):
            a,b = pivots[p]
            y[p] = (Fraction(b)-sum((v*y[j] for j,v in a.items() if j!=p),Fraction(0)))/a[p]
        assert all(isinstance(v,Fraction) for v in y)
        violations = []
        for idx,(row,b) in enumerate(rows):
            slack = b-sum(v*y[j] for j,v in row)
            if slack < 0:
                violations.append((idx,slack))
        negative = [j for j,v in enumerate(y) if v<0]
        report.update(violations=len(violations), negative_entropies=len(negative),
                      minimum_exact_slack=str(min((v for i,v in violations),default=Fraction(0))),
                      free_parameters=len(y)-len(pivots),
                      maximum_displacement=max(abs(float(v)-x[j]) for j,v in enumerate(y)))
        if violations:
            report['first_violations'] = [(i,str(v)) for i,v in violations[:10]]
        if not violations and not negative:
            index = {c:j for j,c in enumerate(free)}
            data.update(exact=True, reconstruction='integer active-equation elimination',
                        profile_scaled=[str(fixed[c]) if c in fixed else str(y[index[c]]) for c in closures])
            Path(args.output).write_text(json.dumps(data,indent=2)+'\n')
            report['exact'] = True
    Path(args.output).with_suffix('.report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2),flush=True)


if __name__ == '__main__':
    main()
