"""Independent exact endpoint rows; no LP/model generator is imported.

The rows follow from the source theorem and nonnegative identity F, rather
than from selected zeros of a numerical witness. This is an audit/export
tool, not a proof that all rows are consistent or inconsistent.
"""
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
import argparse
import json

ROOT = Path(__file__).resolve().parents[2]


def rotate(t, s):
    return (t & 128) | sum(1 << ((i+s) % 7) for i in range(7) if t >> i & 1)


def generate(rotations, copies):
    d = len(rotations)
    zero = (0,) * d
    certificate = json.loads((ROOT/'robust_round4/entropy/sharpened_k_4.json').read_text())
    rows = []

    def make(terms, rhs, label):
        row = defaultdict(Q)
        for coefficient, t, k in terms:
            row[t, tuple(k)] += Q(coefficient)
        row = {key: value for key, value in row.items() if value}
        rows.append(dict(label=label, rhs=str(rhs),
                         terms=[[t, list(k), str(v)] for (t,k),v in sorted(row.items())]))

    def with_stage(mask, family, stage):
        shift = rotations[family]
        k = [0] * d
        if mask & 256:
            mask = (mask & 255) | 22
            k[family] = stage
        return rotate(mask, shift), tuple(k)

    def stage_mi(a, b, c, f, i):
        return [(coefficient, *with_stage(mask, f, i)) for coefficient,mask in
                ((1,a|c),(1,b|c),(-1,c),(-1,a|b|c))]

    for f, shift in enumerate(rotations):
        for i in range(min(copies, 4)+1):
            u = 256
            hu = [(1,*with_stage(u,f,i))]
            make(hu, Q(150+i*(10-i),33), ['H_U',f,i])
            for mask, name in ((23,'B'),(54,'C')):
                make([(1,*with_stage(mask|u,f,i)),(-1,*with_stage(mask,f,i))],
                     Q(i,33), ['directional_leakage',f,i,name])
            make(stage_mi(23,54,u,f,i), Q((4-i)**2,33), ['J',f,i])
            if i > 3:
                continue  # D_4=D has NOT been proved.
            for mask, name in ((23,'B'),(54,'C')):
                make(stage_mi(86,u,mask,f,i), Q(0), ['target_source_CI',f,i,name])
            for label, weight in certificate['dual']:
                if label[0] not in ('H','I'):
                    continue
                assert Q(weight) > 0
                if label[0] == 'H':
                    terms = [(1,*with_stage(511,f,i)),
                             (-1,*with_stage(511^(1<<label[1]),f,i))]
                else:
                    _,a,b,c = label
                    terms = stage_mi(1<<a,1<<b,c,f,i)
                make(terms,Q(0),['positive_dual_zero',f,i,label])

    # This cross CI is a Shannon/functionality consequence of the preceding
    # target/source CI, but exporting it makes the coupled pattern explicit.
    for f, shift in enumerate(rotations):
        for g, other in enumerate(rotations):
            if (shift+4) % 7 != other % 7:
                continue
            c = rotate(54,shift)
            assert rotate(55,other) == c | rotate(64,shift)
            for i in range(min(copies,3)+1):
                for j in range(copies+1):
                    k = [0]*d; k[f]=i
                    ell = [0]*d; ell[g]=j
                    both = [a+b for a,b in zip(k,ell)]
                    e = rotate(22,shift); ee = rotate(22,other)
                    make([(1,c|e,tuple(k)),(1,c|ee,tuple(ell)),
                          (-1,c,zero),(-1,c|e|ee,tuple(both))],
                         Q(0),['cross_CI',f,i,g,j])
    return rows


def main(args):
    rotations = list(map(int,args.rotations.split(',')))
    rows = generate(rotations,args.copies)
    result = dict(scope='Necessary closed endpoint equations; no feasibility claim',
                  rotations=rotations,copies=args.copies,rows=rows)
    if args.profile:
        data=json.loads(Path(args.profile).read_text())
        assert data['rotations']==rotations and data['copies']==args.copies
        raw=data.get('entropy_profile')
        if raw is None:
            raw=[[r[0],r[1:-1],r[-1]] for r in data['profile']]
        h={(int(t),tuple(k)):Q(v) for t,k,v in raw}
        failures=[]
        for row in rows:
            residual=sum(Q(v)*h[t,tuple(k)] for t,k,v in row['terms'])-Q(row['rhs'])
            if residual:
                failures.append(dict(label=row['label'],residual=str(residual),
                                     absolute_float=float(abs(residual))))
        failures.sort(key=lambda row:row['absolute_float'],reverse=True)
        result['audit']=dict(profile=str(args.profile),total_equations=len(rows),
                             failed=len(failures),largest_failures=failures[:30])
        print(json.dumps(result['audit'],indent=2))
    output=Path(args.output) if args.output else Path(__file__).with_name('endpoint_rows.json')
    output.write_text(json.dumps(result,indent=2)+'\n')
    print('Exported',len(rows),'necessary endpoint equations to',output)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--rotations',default='0,3')
    parser.add_argument('--copies',type=int,default=3)
    parser.add_argument('--profile')
    parser.add_argument('--output')
    main(parser.parse_args())
