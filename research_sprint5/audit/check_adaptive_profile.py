"""Independent standard-library verification of sequential adaptive profiles.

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
    assert data.get('adaptive') is True, 'Expected a sequential adaptive extension'
    if 'families' in data:
        families = data['families']
    else:
        def rotate(t,s):
            return sum(1 << ((i+s)%7) for i in range(7) if t>>i&1)
        families = [dict(support=rotate(55,r),target=rotate(64,r),copies=data['copies'][j])
                    for j,r in enumerate(data['rotations'])]
    copies = [f['copies'] for f in families]
    assert len(families) == 2 and all(m >= 1 for m in copies)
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
    # V is a function of M0 in every context. W is a function of
    # (M1, ALL V); W need not be a function of M1 alone.
    functions = 0
    for t in range(256):
        for k in grid:
            for i,f in enumerate(families):
                if (t & f['support'] == f['support'] and
                    (i == 0 or k[0] == copies[0])):
                    kk = list(k)
                    kk[i] = 0
                    assert h(t,k) == h(t,kk)
                    functions += 1
    # Every elemental Shannon row, in the independent source-count quotient.
    for i in range(8):
        require(h(255,copies)-h(255^(1<<i),copies),('H',i))
    for j in range(2):
        previous = list(copies)
        previous[j] -= 1
        require(h(255,copies)-h(255,previous),('Hsource',j))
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
    # Earlier copy equations only at W count zero; later equations may
    # retain ANY subset of V, since every V belongs to the later base.
    recurrences = 0
    for i,f in enumerate(families):
        base_counts = (0,0) if i == 0 else (copies[0],0)
        c = h(f['support']|f['target'],base_counts)-h(f['support'],base_counts)
        assert c >= 0
        for t in range(128):
            if t & f['support'] != t:
                continue
            for k in range(1,copies[i]+1):
                for earlier in ([0] if i == 0 else range(copies[0]+1)):
                    this = [earlier,0] if i else [0,0]
                    prev = this.copy()
                    this[i] = k
                    prev[i] = k-1
                    assert h(t,this)-h(t|f['target'],prev)+c == 0, ('copy',i,t,this)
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
    actual_manifest = []
    for label in data.get('added_information_rows',[]):
        typ,f,cut,other = label
        assert typ == 'information'
        if isinstance(other,int):
            other = (0,other) if f == 0 else (other,0)
        actual_manifest.append((f,json.dumps(cut,sort_keys=True),tuple(other)))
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
    if data.get('added_information_rows') is not None:
        old_path = Path(__file__).resolve().parents[2]/'research_sprint1/cuts_joint_matus5.json'
        old_cuts = json.loads(old_path.read_text())['cuts']
        expected_manifest = []
        for f in range(2):
            for cut in old_cuts:
                needed = cut['conditioner_copies']+len({a for a in cut['atoms'] if a >= 8})
                if needed > copies[f]:
                    continue
                for other_count in range(copies[1-f]+1):
                    other = (0,other_count) if f == 0 else (other_count,0)
                    expected_manifest.append((f,json.dumps(cut,sort_keys=True),other))
        assert sorted(actual_manifest) == sorted(expected_manifest), 'Information manifest incomplete or changed'
    mixed_slacks = []
    for cut in data.get('mixed_ZY_cuts',[]):
        atoms = cut['atoms']
        assert len(atoms) == 4 and len(set(atoms)) == 4
        assert all(isinstance(i,int) and 0 <= i < 8+sum(copies) for i in atoms)
        conditioner = cut['conditioner']
        assert isinstance(conditioner,int) and 0 <= conditioner < 1<<(8+sum(copies))
        a,b,c,d = (1<<i for i in atoms)
        assert not (conditioner&(a|b|c|d))
        def mi(a,b,c=0):
            c |= conditioner
            return literal_h(a|c)+literal_h(b|c)-literal_h(c)-literal_h(a|b|c)
        slack = 2*mi(a,b,c)+mi(a,b,d)+mi(c,d)-mi(a,b)+mi(a,c,b)+mi(b,c,a)
        assert slack >= 0, ('mixed_ZY',cut,str(slack))
        mixed_slacks.append(slack)
    # Independently evaluate the previously proved endpoint first-family
    # face equations. Do not apply the old M1 face to the ADAPTIVE W base.
    face_rows = 0
    if data.get('endpoint'):
        assert h(1) == Q(50,33)
        masks = (1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127)
        numerators = (50,100,100,150,100,150,200,150,150,200,200,250,192,234,234,267,267)
        for t,numerator in zip(masks,numerators):
            assert h(t) == Q(numerator,33), ('original_face',t)
            face_rows += 1
        cert_path = Path(__file__).resolve().parents[2]/'robust_round4/entropy/sharpened_k_4.json'
        cert = json.loads(cert_path.read_text())
        for k in range(1,min(copies[0],4)+1):
            for t,numerator in ((22,150+k*(10-k)),(23,200+k),(54,200+k)):
                assert h(t,(k,0)) == Q(numerator,33), ('face_scalar',t,k)
                face_rows += 1
            if k >= 4:
                continue
            assert h(86,(k,0)) == Q(192+8*k-k*k,33)
            face_rows += 1
            def ui_h(t):
                return h((t&255)|(22 if t&256 else 0),(k if t&256 else 0,0))
            for lab,w in cert['dual']:
                if Q(w) <= 0:
                    continue
                if lab[0] == 'H':
                    value = ui_h(511)-ui_h(511^(1<<lab[1]))
                elif lab[0] == 'I':
                    _,i,j,t = lab
                    value = ui_h(t|1<<i)+ui_h(t|1<<j)-ui_h(t)-ui_h(t|1<<i|1<<j)
                else:
                    continue
                assert value == 0, ('face_zero',k,lab,str(value))
                face_rows += 1
    out = dict(source=str(path),profile_entries=len(coordinates),families=families,
               bound=str(h(1)),adaptive=True,elemental_Shannon_rows=rows,
               support_function_equations=functions,copy_equations=recurrences,
               information_rows=len(information_slacks),
               mixed_ZY_rows=len(mixed_slacks),
               endpoint_face_rows=face_rows,
               minimum_information_slack=str(min(information_slacks)) if information_slacks else None,
               rational_primal_exact=True,dual_checked=False)
    print(json.dumps(out,indent=2))
    Path(__file__).with_name('check_'+Path(path).stem+'.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file')
    main(parser.parse_args().file)
