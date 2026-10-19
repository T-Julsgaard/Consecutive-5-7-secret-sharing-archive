"""Exact closed face estimates, independently transcribed from certificate rows.

Uses the previously proved four-stage face identity only through G_0 <= 4 delta.
No probability laws are constructed and no new lower bound is claimed.
"""
from fractions import Fraction as Q
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
REPS = [1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127]
A = Q(50,33)
B = Q(89,11)

def auth(p):
    return any(all(p & (1 << ((s+j)%7)) for j in range(5)) for s in range(7))

def canon(p):
    return min(sum(1 << ((s+d*i)%7) for i in range(7) if p & (1 << i))
               for s in range(7) for d in (-1,1))

def ent(p):
    v = [Q(0)] * 18
    if p & 127:
        v[REPS.index(canon(p & 127))] = 1
    if p & 128 and not auth(p & 127):
        v[-1] = 1
    return v

def combine(terms):
    return [sum(Q(c)*ent(p)[j] for c,p in terms) for j in range(18)]

def lift(p):
    return (p & 255) | (22 if p & 256 else 0)

def make_rows():
    cert = json.loads((ROOT/'robust_round4/entropy/sharpened_k_4.json').read_text())
    delta = combine([(1,1),(-A,128)])
    rows, labels, weights = [delta], ['delta'], [None]
    for label, weight in cert['dual']:
        if label[0] == 'H':
            row = combine([(1,lift(511)),(-1,lift(511 ^ (1<<label[1])))])
        elif label[0] == 'I':
            _,i,j,k = label
            row = combine([(1,lift((1<<i)|k)),(1,lift((1<<j)|k)),
                           (-1,lift(k)),(-1,lift((1<<i)|(1<<j)|k))])
        else:
            continue
        if any(row):
            rows.append(row); labels.append(label); weights.append(Q(weight))
    return rows, labels, weights

def representation(rows, target):
    """Rational row basis with provenance, then an independent row identity check."""
    n = len(rows)
    basis = {}
    for i,row in enumerate(rows):
        v = row[:]
        provenance = [Q(int(j == i)) for j in range(n)]
        for j in sorted(basis):
            f = v[j]
            if f:
                b,p = basis[j]
                v = [x-f*y for x,y in zip(v,b)]
                provenance = [x-f*y for x,y in zip(provenance,p)]
        if any(v):
            j = next(j for j,x in enumerate(v) if x)
            f = v[j]
            v = [x/f for x in v]
            provenance = [x/f for x in provenance]
            basis[j] = v,provenance
    v = target[:]
    answer = [Q(0)] * n
    for j in sorted(basis):
        f = v[j]
        b,p = basis[j]
        v = [x-f*y for x,y in zip(v,b)]
        answer = [x+f*y for x,y in zip(answer,p)]
    assert not any(v), v
    reconstructed = [sum(c*r[j] for c,r in zip(answer,rows)) for j in range(18)]
    assert reconstructed == target
    return answer, len(basis)

def main():
    rows, labels, weights = make_rows()
    results = {}
    for p in REPS:
        face = json.loads((ROOT/'research_sprint2/theory/original_face.json').read_text())
        value = Q(face['profile'][str(p)])
        target = combine([(1,p),(-value,128)])
        coeff, rank = representation(rows,target)
        quotients = [c/w for c,w in zip(coeff[1:],weights[1:])]
        lower = coeff[0] + 4*min([Q(0)] + quotients)
        upper = coeff[0] + 4*max([Q(0)] + quotients)
        results[str(p)] = dict(endpoint=str(value),delta_coefficient=str(coeff[0]),
            lower=str(lower),upper=str(upper),identity_coefficients=list(map(str,coeff)))
    full = results['127']
    component_constant = Q(full['upper']) - min(Q(full['lower']),Q(0))
    out = dict(verified=True,scope='Closed entropy estimates conditional on proved face identity F',
        rank=rank,rows=[[str(x) for x in row] for row in rows],labels=labels,
        weights=[None]+list(map(str,weights[1:])),estimates=results,
        component_entropy_constant=str(component_constant),
        caveat='This calculation alone treats exact common labels; the separate lifted-privacy checker proves an approximate-label bound. No endpoint infeasibility follows.')
    output = Path(__file__).with_suffix('.json')
    output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(dict(verified=True,rank=rank,full_entropy=full,
                         component_constant=str(component_constant)),indent=2))

if __name__ == '__main__':
    main()
