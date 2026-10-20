"""Exact scalar two-word compatibility at the reported alphabet endpoint.

This is a feasible collision/ANOVA table, NOT an actual support code.
Uniform exceptional-four projections are an extra candidate ansatz.
"""
from collections import defaultdict
from fractions import Fraction
from math import comb
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[2]
FULL=127


def authorized(mask):
    return any(all(mask & (1 << ((s+j)%7)) for j in range(5)) for s in range(7))


def canonical(mask):
    images=[]
    for direction in (-1,1):
        for shift in range(7):
            images.append(sum(1 << ((shift+direction*i)%7)
                              for i in range(7) if mask>>i&1))
    return min(images)


def add_terms(terms):
    out=defaultdict(int)
    for coefficient,exponent in terms:
        assert exponent>=0
        out[exponent]+=coefficient
    return {exponent:coefficient for exponent,coefficient in out.items() if coefficient}


def difference(a,b):
    return add_terms([(v,k) for k,v in a.items()]+[(-v,k) for k,v in b.items()])


def value(poly,b=2):
    return sum(coefficient*b**exponent for exponent,coefficient in poly.items())


def nonnegative_for_all_b_ge_2(poly):
    # b=t+2, t>=0. Nonnegative integer coefficients give a finite exact proof.
    if not poly:
        return
    shifted=[sum(coefficient*comb(exponent,k)*2**(exponent-k)
                 for exponent,coefficient in poly.items() if exponent>=k)
             for k in range(max(poly)+1)]
    assert all(coefficient>=0 for coefficient in shifted), ('shifted polynomial',poly)


def main():
    saved=json.loads((ROOT/'research_sprint2/theory/original_face.json').read_text())['profile']
    entropy={0:0}
    for mask in range(1,128):
        scaled=33*Fraction(saved[str(canonical(mask))])
        assert scaled.denominator==1
        entropy[mask]=int(scaled)
    assert entropy[FULL]==267
    tables={name:{} for name in ('full_agreement','same_secret_agreement',
             'different_secret_agreement','full_ANOVA','same_secret_ANOVA',
             'secret_variation_ANOVA')}
    for mask in range(128):
        full_terms=[];same_terms=[]
        for sup in range(128):
            if sup & mask != mask:
                continue
            sign=(-1)**(sup.bit_count()-mask.bit_count())
            full_terms.append((sign,267-entropy[sup]))
            same_terms.append((sign,234-entropy[sup]+33*authorized(sup)))
        full=add_terms(full_terms);same=add_terms(same_terms)
        tables['full_agreement'][mask]=full
        tables['same_secret_agreement'][mask]=same
        tables['different_secret_agreement'][mask]=difference(full,same)
        full_terms=[];same_terms=[]
        for sub in range(128):
            if sub & mask != sub:
                continue
            sign=(-1)**(mask.bit_count()-sub.bit_count())
            full_terms.append((sign,50*sub.bit_count()-entropy[sub]))
            same_terms.append((sign,50*sub.bit_count()-entropy[sub]+33*authorized(sub)))
        full=add_terms(full_terms);same=add_terms(same_terms)
        tables['full_ANOVA'][mask]=full
        tables['same_secret_ANOVA'][mask]=same
        tables['secret_variation_ANOVA'][mask]=difference(same,full)

    for name,table in tables.items():
        for mask,poly in table.items():
            assert value(poly)>=0,(name,mask)
            nonnegative_for_all_b_ge_2(poly)
    assert sum(value(p) for p in tables['full_agreement'].values())==2**267
    assert sum(value(p) for p in tables['same_secret_agreement'].values())==2**234
    assert sum(value(p) for p in tables['different_secret_agreement'].values())==2**267-2**234
    assert tables['full_agreement'][FULL]=={0:1}
    assert tables['same_secret_agreement'][FULL]=={0:1}
    assert tables['different_secret_agreement'][FULL]=={}
    for mask in range(128):
        if not authorized(mask):
            assert tables['secret_variation_ANOVA'][mask]=={}
        if any(mask & five == mask for five in range(128)
               if five.bit_count()==5 and authorized(five)) and mask:
            assert tables['full_ANOVA'][mask]=={}
        if mask.bit_count()==6:
            assert tables['full_agreement'][mask]=={}
        if mask.bit_count()==5:
            if authorized(mask):
                assert tables['full_agreement'][mask]=={17:1,0:-1}
                assert tables['same_secret_agreement'][mask]=={17:1,0:-1}
                assert tables['different_secret_agreement'][mask]=={}
            else:
                assert tables['full_agreement'][mask]=={33:1,0:-1}
                assert tables['same_secret_agreement'][mask]=={}
                assert tables['different_secret_agreement'][mask]=={33:1,0:-1}
    record=dict(verified=True,parameter='Every integer b>=2; alphabet per share b^50',
        extra_ansatz='Every exceptional-four projection is uniform on b^192 tuples; this is NOT forced by the entropy theorem.',
        normalization='Agreement tables count partner rows per source row; same-secret partners total b^234, all partners b^267. Ordered-pair totals multiply these by b^267.',
        agreement_rows_checked=3*128,ANOVA_rows_checked=3*128,
        polynomial_sign_certificate='For every listed polynomial, substitute b=t+2; all coefficients are nonnegative integers.',
        tables={name:{str(mask):{str(e):c for e,c in sorted(poly.items())}
                      for mask,poly in table.items()} for name,table in tables.items()},
        scope='Feasibility of the explicitly listed scalar collision and squared-Fourier-energy constraints only. No actual code, scheme, entropy distribution, or multiword feasibility established.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps({k:v for k,v in record.items() if k!='tables'},indent=2))


if __name__=='__main__':
    main()
