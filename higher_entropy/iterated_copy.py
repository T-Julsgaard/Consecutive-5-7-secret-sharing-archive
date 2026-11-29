"""Bounded two-stage joint-pair copies (four auxiliary variables).

The second step may copy or condition on first-stage auxiliary components.
Each step is conditional-independent of ALL variables preceding that step;
the first step is not incorrectly made independent of future auxiliaries.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse
import json
import time
from joint_copy import Model, ROOT


def designs():
    # Cyclic pair distances and the unique nontrivial four-orbit entropy
    # suggest consecutive and separated anchors. All cases are explicit,
    # bounded designs, not an exhaustive iterated-copy search.
    seen = set()
    for first_pair in [(1, 2), (1, 4), (1, 8), (1, 128)]:
        source = first_pair[0] | first_pair[1]
        for k1 in [255 ^ source, (255 ^ source) & ~128,
                   (255 ^ source) & 43, (255 ^ source) & 85]:
            if not k1:
                continue
            for second_pair in [(256, 4), (256, 8), (256, 128), (256, 512)]:
                source2 = second_pair[0] | second_pair[1]
                for k2 in [1023 ^ source2,
                           (1023 ^ source2) & (k1 | 512),
                           (1023 ^ source2) & (source | 512 | 128)]:
                    if not k2:
                        continue
                    steps = [dict(groups=list(first_pair), conditioner=k1, first_aux=8),
                             dict(groups=list(second_pair), conditioner=k2, first_aux=10)]
                    key = json.dumps(steps, sort_keys=True)
                    if key not in seen:
                        seen.add(key)
                        yield steps


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--seconds', type=float, default=120)
    p.add_argument('--per-case-seconds', type=float, default=15)
    p.add_argument('--max-cases', type=int, default=16)
    p.add_argument('--output', type=Path, default=Path(__file__).with_name('iterated_pair_results.json'))
    args = p.parse_args()
    cert = json.loads((ROOT/'entropy/shannon_certificate.json').read_text())
    fixed = list(map(F, cert['primal']))
    model = Model(4)
    cases = list(designs())
    data = dict(description=__doc__, copies=4, mode='iterated',
                fixed_base=list(map(str, fixed)), candidate_designs=len(cases),
                variables=model.variables, shannon_rows=len(model.rows), cases=[])
    if args.output.exists():
        data['cases'] = json.loads(args.output.read_text())['cases']
    tested = {json.dumps(c['copy_steps'], sort_keys=True) for c in data['cases']}
    start = time.monotonic()
    for steps in cases:
        key = json.dumps(steps, sort_keys=True)
        if key in tested:
            continue
        if len(tested) >= args.max_cases or time.monotonic()-start > args.seconds:
            break
        record = model.solve([], 0, fixed, args.per_case_seconds, 'highs-ipm', steps)
        data['cases'].append(record)
        tested.add(key)
        data['seconds_this_run'] = time.monotonic()-start
        args.output.write_text(json.dumps(data, separators=(',', ':'))+'\n')
        print(f'{len(tested)}/{len(cases)} designs, status={record["status"]},'
              f'elapsed={data["seconds_this_run"]:.1f}s', flush=True)
        if record['status'] == 2:
            print('Candidate obstruction: unrestricted lifting and exact audit required.', flush=True)
            break


if __name__ == '__main__':
    main()
