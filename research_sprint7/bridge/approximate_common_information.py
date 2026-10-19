"""Lift the certified face identity to explicit privacy-error coordinates.

This is an exact symbolic certificate, not an optimizer. Recovery remains
exact. Privacy need not hold for the conditioned entropy profile. The
conditional source construction does not assume privacy.
"""
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
CERT = json.loads((ROOT/'robust_round4/entropy/sharpened_k_4.json').read_text())
FACE = json.loads((Path(__file__).parent/'face_stability.json').read_text())
REPS = [1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127]

def auth(p):
    return any(all(p & (1 << ((s+j)%7)) for j in range(5)) for s in range(7))

def canonical(p):
    return min(sum(1 << ((s+d*i)%7) for i in range(7) if p & (1 << i))
               for s in range(7) for d in (-1,1))

def add(*parts):
    out = defaultdict(F)
    for factor, row in parts:
        for k,v in row.items():
            out[k] += factor*v
    return {k:v for k,v in out.items() if v}

def close(mask):
    while True:
        before = mask
        if auth(mask & 127): mask |= 128
        if mask & 3840: mask |= 22
        if mask & 55 == 55: mask |= 3840
        if mask == before: return mask

def h(mask):
    mask = close(mask)
    p = mask & 255
    if not (mask & 3840) or p & 55 == 55:
        shares = p & 127
        answer = {('share',canonical(shares)):F(1)} if shares else {}
        if p & 128 and not auth(shares):
            answer[('secret',0)] = F(1)
            if shares: answer[('privacy',canonical(shares))] = F(-1)
        return answer
    return {('aux',mask):F(1)}

def I(a,b,c=0):
    return add((1,h(a|c)),(1,h(b|c)),(-1,h(c)),(-1,h(a|b|c)))

def H(a,c=0):
    return add((1,h(a|c)),(-1,h(c)))

def replace(mask,w): return (mask & 255) | (w if mask & 256 else 0)

def shannon(label,w):
    if label[0] == 'H':
        return add((1,h(replace(511,w))),(-1,h(replace(511^(1<<label[1]),w))))
    _,i,j,c = label
    return I(replace(1<<i,w),replace(1<<j,w),replace(c,w))

def privacy_only(row):
    assert all(k[0] == 'privacy' for k in row), row
    return row

def serialized(row):
    return {f'{kind}:{mask}':str(v) for (kind,mask),v in sorted(row.items())}

def main():
    delta = add((1,h(1)),(-F(50,33),h(128)))
    d = add((1,I(86,23,54)),(1,I(86,54,23)))
    j0 = I(23,54,22)
    remainders = []
    gs = []
    for w in [22,256,512,1024]:
        g = add(*[(F(weight),shannon(label,w)) for label,weight in CERT['dual']
                  if label[0] in ('H','I')])
        v = add((F(5,2),d),(F(1,4),j0),(-1,I(86,55,w)),
                (-1,H(w,23)),(-1,H(w,54)))
        remainder = privacy_only(add((1,delta),(-1,g),(-F(4,33),v)))
        remainders.append(remainder); gs.append(g)
    assert all(r == remainders[0] for r in remainders)
    r = remainders[0]
    # Consequently the old nonnegative face sum is 33*(delta-r), and
    # G0 <= 4*(delta-r), without privacy but retaining exact recovery.
    coeff = list(map(F,FACE['estimates']['127']['identity_coefficients']))
    target = add((1,h(127)),(-F(89,11),h(128)))
    rows = [delta] + [shannon(label,22) for label in FACE['labels'][1:]]
    assert len(rows) == len(coeff)
    t = privacy_only(add((1,target),*[(-c,row) for c,row in zip(coeff,rows)]))
    # q_min=-6, q_max=33/4 from the independent face checker.
    lower_correction = add((1,t),(24,r))
    upper_correction = add((1,t),(-33,r))
    negative_lower = -sum(min(F(0),v) for v in lower_correction.values())
    positive_upper = sum(max(F(0),v) for v in upper_correction.values())
    # For a perfect original scheme conditioned on Z, every privacy
    # defect is <= eta=max_U H(Z|X_U), and I(S;Z)<=eta.
    secret_information_coefficient = negative_lower-F(89,11)-18*F(50,33)
    assert secret_information_coefficient == 21
    out = dict(verified=True,
        scope='Exact recovery; dihedral entropy average; arbitrary private leakage',
        source_budget='G0 <= 4*(delta-R)',R=serialized(r),
        full_entropy_remainder_T=serialized(t),
        lower='Hfull >= (89/11)HS - 18 delta + lower_privacy_correction',
        upper='Hfull <= (89/11)HS + 39 delta + upper_privacy_correction',
        lower_privacy_correction=serialized(lower_correction),
        upper_privacy_correction=serialized(upper_correction),
        negative_lower_total=str(negative_lower),positive_upper_total=str(positive_upper),
        approximate_common_information_constant=str(negative_lower),
        secret_information_coefficient=str(secret_information_coefficient),
        conclusion='I(X_P;Z)+18 average_i I(X_i;Z)+21 I(S;Z) <=57 delta + (620/11) max_private_U H(Z|X_U)',
        caveat='If Z is a function of all shares, the first left-hand term is H(Z); no endpoint exclusion.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))

if __name__ == '__main__': main()
