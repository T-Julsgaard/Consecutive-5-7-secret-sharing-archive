"""Exact integer check of all represented distinct-atomic mixed ZY rows.

Independent enumeration uses four ordered atom TYPES, with repeated source
types assigned distinct canonical labels. Every original-only conditioner
and every count of remaining V/W labels is considered. A common entropy
denominator makes all signs exact Python integer comparisons. Duplicates
are harmless; the row count need not equal a screen's quotient count.
"""
from fractions import Fraction as Q
from itertools import product
from math import lcm
from pathlib import Path
import argparse,json,time


def main(path,seconds=30):
    started = time.monotonic()
    data = json.loads(Path(path).read_text())
    m,n = data['copies']
    h = {(t,k,l):Q(v) for t,k,l,v in data['profile']}
    denominator = lcm(*(v.denominator for v in h.values()))
    normalized = {key:int(value*denominator) for key,value in h.items()}
    literal = [normalized[t&255,((t>>8)&((1<<m)-1)).bit_count(),
                          (t>>(8+m)).bit_count()] for t in range(1<<(8+m+n))]
    tested = 0
    minimum = None
    for types in product(range(10),repeat=4):
        if 8 not in types or 9 not in types:
            continue
        originals = [i for i in types if i<8]
        nv,nw = types.count(8),types.count(9)
        if len(set(originals)) != len(originals) or nv>m or nw>n:
            continue
        vi,wi = 8,8+m
        atoms = []
        for typ in types:
            if typ == 8:
                atoms.append(1<<vi);vi+=1
            elif typ == 9:
                atoms.append(1<<wi);wi+=1
            else:
                atoms.append(1<<typ)
        a,b,c,d = atoms
        terms = {}
        def info(x,y,z=0,weight=1):
            for mask,coefficient in ((x|z,1),(y|z,1),(z,-1),(x|y|z,-1)):
                terms[mask] = terms.get(mask,0)+weight*coefficient
        info(a,b,c,2);info(a,b,d);info(c,d);info(a,b,weight=-1);info(a,c,b);info(b,c,a)
        terms = [(mask,coefficient) for mask,coefficient in terms.items() if coefficient]
        remaining = [i for i in range(8) if i not in originals]
        for subset in range(1<<len(remaining)):
            original_conditioner = sum(1<<i for j,i in enumerate(remaining) if subset>>j&1)
            for kv in range(m-nv+1):
                for kw in range(n-nw+1):
                    z = original_conditioner|(((1<<kv)-1)<<vi)|(((1<<kw)-1)<<wi)
                    value = sum(coefficient*literal[mask|z] for mask,coefficient in terms)
                    assert value >= 0, ('mixed_ZY',types,z,str(Q(value,denominator)))
                    minimum = value if minimum is None else min(minimum,value)
                    tested += 1
        if time.monotonic()-started > seconds:
            raise RuntimeError('Exact mixed-ZY check exceeded explicit time budget')
    out = dict(source=str(path),all_distinct_atomic_mixed_ZY_exact=True,
               ordered_type_rows_with_duplicates=tested,
               minimum_slack=str(Q(minimum,denominator)),
               common_denominator=str(denominator),seconds=time.monotonic()-started,
               scope='Both families represented among four distinct atoms; every disjoint original/count conditioner')
    print(json.dumps(out,indent=2))
    Path(__file__).with_name('check_all_mixed_'+Path(path).stem+'.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file')
    parser.add_argument('--seconds',type=float,default=30)
    args = parser.parse_args()
    main(args.file,args.seconds)
