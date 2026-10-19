"""Independent standard-library verification of full source-count profiles.

Input has families [{support,target,copies}], and entropy_profile entries
[original_mask, [source_counts], "rational_entropy"]. No model generator,
affine elimination, LP solver, NumPy, or project entropy helper is imported.
Checks a rational feasible profile, not a solver's dual certificate.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import argparse
import json


def authorized(mask):
    return any(all(mask >> ((start + j) % 7) & 1 for j in range(5))
               for start in range(7))


def main(path):
    data = json.loads(Path(path).read_text())
    if 'families' in data:
        families = data['families']
    else:
        def rotate(t,s):
            return sum(1 << ((i+s)%7) for i in range(7) if t>>i&1)
        families = [dict(support=rotate(55,r),target=rotate(64,r),copies=data['copies'])
                    for r in data['rotations']]
    copies = [f['copies'] for f in families]
    z = (0,) * len(families)
    full_profile = data.get('entropy_profile')
    if full_profile is None:
        full_profile = [[row[0],row[1:-1],row[-1]] for row in data['profile']]
    coordinates = {(int(t), tuple(k)): Q(v) for t,k,v in full_profile}
    grid = list(product(*(range(m+1) for m in copies)))
    expected = {(t,k) for t in range(256) for k in grid}
    assert set(coordinates) == expected
    assert len(coordinates) == len(full_profile)
    assert all(v >= 0 for v in coordinates.values())
    def h(t,k=z):
        return coordinates[t,tuple(k)]
    def plus(k,i,j=None):
        result = list(k)
        result[i] += 1
        if j is not None:
            result[j] += 1
        return tuple(result)
    rows = 0
    def require(value, label):
        nonlocal rows
        rows += 1
        assert value >= 0, (label,str(value))
    assert h(0) == 0 and h(128) == 1
    # Original marginal: exact perfectness and legitimate dihedral symmetry.
    for t in range(128):
        assert h(t|128)-h(t) == (0 if authorized(t) else 1)
        for sign in (-1,1):
            for shift in range(7):
                u = sum(1 << ((sign*i+shift)%7) for i in range(7) if t>>i&1)
                assert h(t) == h(u)
    # Functional support equations in every cross-family context.
    functions = 0
    for t in range(256):
        for k in grid:
            for i,f in enumerate(families):
                if t & f['support'] == f['support']:
                    kk = list(k)
                    kk[i] = 0
                    assert h(t,k) == h(t,kk)
                    functions += 1
    # Every elemental Shannon row, in the independent source-count quotient.
    for i in range(8):
        require(h(255,copies)-h(255^(1<<i),copies),('H',i))
    for i,j in combinations(range(8),2):
        for t in range(256):
            if t & ((1<<i)|(1<<j)):
                continue
            for k in grid:
                require(h(t|1<<i,k)+h(t|1<<j,k)-h(t,k)-h(t|1<<i|1<<j,k),('oo',i,j,t,k))
    for i in range(8):
        for t in range(256):
            if t>>i&1:
                continue
            for k in grid:
                for j,m in enumerate(copies):
                    if k[j] == m:
                        continue
                    kk = plus(k,j)
                    require(h(t|1<<i,k)+h(t,kk)-h(t,k)-h(t|1<<i,kk),('ov',i,j,t,k))
    for t in range(256):
        for k in grid:
            for i,m in enumerate(copies):
                if k[i]+2 <= m:
                    require(2*h(t,plus(k,i))-h(t,k)-h(t,plus(k,i,i)),('vv',i,t,k))
            for i,j in combinations(range(len(copies)),2):
                if k[i] < copies[i] and k[j] < copies[j]:
                    require(h(t,plus(k,i))+h(t,plus(k,j))-h(t,k)-h(t,plus(k,i,j)),('cross',i,j,t,k))
    # Source-target exchangeability is imposed on each own-base marginal.
    recurrences = 0
    for i,f in enumerate(families):
        c = h(f['support']|f['target'])-h(f['support'])
        for t in range(128):
            if t & f['support'] != t:
                continue
            for k in range(1,copies[i]+1):
                this = list(z)
                prev = list(z)
                this[i] = k
                prev[i] = k-1
                assert h(t,this)-h(t|f['target'],prev)+c == 0
                recurrences += 1
    # Reconstruct the optional conditioned information rows using literal
    # labels, rather than copying the generator's count-expression builder.
    def literal_h(mask):
        kk = []
        offset = 8
        for m in copies:
            kk.append(((mask>>offset)&((1<<m)-1)).bit_count())
            offset += m
        return h(mask&255,kk)
    information_slacks = []
    for label in data.get('added_information_rows',[]):
        typ,f,cut,other = label
        assert typ == 'information'
        own_source_ids = sorted({v for v in cut['atoms'] if v >= 8})
        offset = 8 + sum(copies[:f])
        translated = {v:offset+j for j,v in enumerate(own_source_ids)}
        shift = data['rotations'][f]
        atoms = [1 << ((v+shift)%7) if v < 7 else
                 (128 if v == 7 else 1 << translated[v]) for v in cut['atoms']]
        conditioner = sum(1 << ((i+shift)%7) for i in range(7)
                          if cut['conditioner_original']>>i&1)
        if cut['conditioner_original'] & 128:
            conditioner |= 128
        assert cut['conditioner_copies'] + len(own_source_ids) <= copies[f]
        for j in range(cut['conditioner_copies']):
            conditioner |= 1 << (offset+len(own_source_ids)+j)
        offset = 8
        for j,m in enumerate(copies):
            assert other[j] <= m
            if j != f:
                for v in range(other[j]):
                    conditioner |= 1 << (offset+v)
            else:
                assert other[j] == 0
            offset += m
        assert all(not (a&conditioner) for a in atoms)
        def mi(a,b,c=0):
            c |= conditioner
            return literal_h(a|c)+literal_h(b|c)-literal_h(c)-literal_h(a|b|c)
        if not cut.get('family'):
            a,b,c,d = atoms
            slack = 2*mi(a,b,c)+mi(a,b,d)+mi(c,d)-mi(a,b)+mi(a,c,b)+mi(b,c,a)
        else:
            a,b,c,d,e = atoms
            q = cut['k']
            assert isinstance(q,int) and q >= 1
            ing = mi(c,d,a)+mi(c,d,b)+mi(a,b)-mi(c,d)
            if cut['family'] == 'i':
                extra,small,defect = mi(a,c,e)+mi(a,e,c),mi(c,e,a),mi(a,d,c)+mi(a,c,d)
            elif cut['family'] == 'ii':
                extra,small,defect = mi(b,c,e)+mi(c,e,b),mi(b,e,c),mi(b,c,d)+mi(c,d,b)
            else:
                assert cut['family'] == 'iii'
                extra,small,defect = mi(c,d,e)+mi(c,e,d),mi(d,e,c),mi(b,c,d)+mi(c,d,b)
            slack = 2*q*(ing+extra)+2*small+q*(q-1)*defect
        assert slack >= 0, (label,str(slack))
        information_slacks.append(slack)
    out = dict(source=str(path),profile_entries=len(coordinates),families=families,
               bound=str(h(1)),elemental_Shannon_rows=rows,
               support_function_equations=functions,copy_equations=recurrences,
               information_rows=len(information_slacks),
               minimum_information_slack=str(min(information_slacks)) if information_slacks else None,
               rational_primal_exact=True,dual_checked=False)
    print(json.dumps(out,indent=2))
    Path(__file__).with_name('check_'+Path(path).stem+'.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file')
    main(parser.parse_args().file)
