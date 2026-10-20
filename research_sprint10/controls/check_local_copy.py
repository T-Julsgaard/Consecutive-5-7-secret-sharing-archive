"""Independent exact audit of the root seven-variable copy certificate.

No discovery or LP implementation is imported. Labels: U,V,T,W,S,U',V'.
The profile is a Shannon-relaxation point, not a probability distribution.
"""
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import argparse
import json

ROOT = Path(__file__).resolve().parents[2]


def check(profile, original):
    assert set(profile) == set(range(128)), 'missing entropy coordinates'
    assert profile[0] == 0, 'empty entropy'
    original_count = 0
    for mask in range(1,32):
        assert profile[mask] == 33*original[mask], ('original marginal',mask)
        original_count += 1

    # All joint distributions of (S,T,U',V') must match their counterparts
    # in (S,T,U,V), including arbitrary subsets of the copied pair.
    context = (1 << 4) | (1 << 2)
    new_pair = (1 << 5) | (1 << 6)
    copy_count = 0
    for mask in range(128):
        if mask & ~(context | new_pair) or not mask & new_pair:
            continue
        old_mask = mask & context
        if mask & (1 << 5):
            old_mask |= 1
        if mask & (1 << 6):
            old_mask |= 2
        assert profile[mask] == profile[old_mask], ('copy marginal',mask,old_mask)
        copy_count += 1

    # Conditional independence of the JOINT copied pair and the old U,V,W.
    old_outside = 1 | 2 | 8
    independence = (profile[context|new_pair] + profile[context|old_outside]
                    -profile[context]-profile[context|new_pair|old_outside])
    assert independence == 0, 'copy conditional independence'

    slacks = []
    full = 127
    for i in range(7):
        slack = profile[full] - profile[full ^ (1 << i)]
        assert slack >= 0, ('conditional entropy',i,slack)
        slacks.append(slack)
    for i,j in combinations(range(7),2):
        a,b = 1 << i, 1 << j
        available = full ^ a ^ b
        conditioning = available
        while True:
            slack = (profile[conditioning|a]+profile[conditioning|b]
                     -profile[conditioning]-profile[conditioning|a|b])
            assert slack >= 0, ('conditional mutual information',i,j,conditioning,slack)
            slacks.append(slack)
            if conditioning == 0:
                break
            conditioning = (conditioning-1) & available
    assert original_count == 31 and copy_count == 12 and len(slacks) == 679

    # Four DISTINCT atomic labels, all remaining-label conditioners.
    # A,B symmetry only: C(7,2)*5*4*2^3 = 3360 Zhang--Yeung rows.
    def info(a,b,z):
        return profile[a|z]+profile[b|z]-profile[z]-profile[a|b|z]
    zy_slacks = []
    for ai,bi in combinations(range(7),2):
        a,b = 1 << ai, 1 << bi
        for ci in range(7):
            if ci in (ai,bi):
                continue
            c = 1 << ci
            for di in range(7):
                if di in (ai,bi,ci):
                    continue
                d = 1 << di
                available = full ^ a ^ b ^ c ^ d
                z = available
                while True:
                    slack = (2*info(a,b,c|z)+info(a,b,d|z)+info(c,d,z)
                             -info(a,b,z)+info(a,c,b|z)+info(b,c,a|z))
                    assert slack >= 0, ('conditioned atomic Zhang--Yeung',
                                        ai,bi,ci,di,z,slack)
                    zy_slacks.append(slack)
                    if z == 0:
                        break
                    z = (z-1) & available
    assert len(zy_slacks) == 3360
    return dict(original_equalities=original_count,copy_marginal_equalities=copy_count,
                copy_independence_equalities=1,elemental_shannon_rows=len(slacks),
                minimum_shannon_slack=str(min(slacks)),
                conditioned_atomic_zhang_yeung_rows=len(zy_slacks),
                minimum_zhang_yeung_slack=str(min(zy_slacks)))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('certificate',nargs='?',
        default=str(ROOT/'research_sprint10/root/copy_challenge.json'))
    args = parser.parse_args()
    saved = json.loads(Path(args.certificate).read_text())
    h = {int(k):Fraction(v) for k,v in saved['profile'].items()}
    original_saved = json.loads((ROOT/'research_sprint10/candidates/local_profile.json').read_text())
    original = {int(k):Fraction(v) for k,v in original_saved['profile'].items()}
    result = check(h,original)
    # An accidental all-zero profile or a silent marginal omission cannot pass.
    mutated = dict(h)
    mutated[1] += Fraction(1,1000003)
    try:
        check(mutated,original)
    except AssertionError:
        mutation_rejected = True
    else:
        raise AssertionError('mutation was not rejected')
    result.update(verified=True,mutation_rejected=mutation_rejected,
        variables=['U','V','T','W','S',"U'","V'"],
        scope='Necessary copy, Shannon, and conditioned atomic Zhang--Yeung constraints; neither almost-entropic realization nor actual secret-sharing existence established.')
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
