"""Exact finite audits of endpoint deductions and a local-gluing control.

The universal uniformity argument is proved in the notes, not by sampling.
No model generator, optimizer, or nonstandard package is imported.
"""
from fractions import Fraction as F
from itertools import product,combinations
from collections import Counter
from pathlib import Path
from math import gcd
import json

ROOT=Path(__file__).resolve().parents[2]

def auth(t):return any(all(t>>((i+j)%7)&1 for j in range(5))for i in range(7))
def canon(t):return min(sum(1<<((s+d*i)%7)for i in range(7)if t>>i&1)for s in range(7)for d in(-1,1))

def check():
    profile=json.loads((ROOT/'research_sprint2/theory/original_face.json').read_text())['profile']
    def h(t):return F(profile[str(canon(t))])if t else F(0)
    authorized=[t for t in range(128)if t.bit_count()==5 and auth(t)]
    private=[t for t in range(128)if t.bit_count()==5 and not auth(t)]
    assert len(authorized)==7 and len(private)==14
    for t in private:assert h(127)-h(t)==1
    for t in authorized:assert h(t)==sum(h(1<<i)for i in range(7)if t>>i&1)
    for i in range(7):assert h(127)==h(127^(1<<i))
    covered=[t for t in range(128)if t.bit_count()==4 and any(t&a==t for a in authorized)]
    exceptional=[t for t in range(128)if t.bit_count()==4 and t not in covered]
    assert len(covered)==28 and len(exceptional)==7
    assert all(h(t)==F(200,33)for t in covered)
    assert all(h(t)==F(192,33)for t in exceptional)
    for t in exceptional:
        assert all(t|(1<<i)in private for i in range(7)if not t>>i&1)
    # Uniform-support entropy endpoint: D^11=m^78. Alphabet endpoint:
    # q_i^33=m^50, combined prime valuations force the stated powers.
    assert gcd(11,78)==1 and gcd(33,50)==1
    for exponent in range(1,500):
        assert (78*exponent)%11==0 if exponent%11==0 else (78*exponent)%11!=0
        assert (50*exponent)%33==0 if exponent%33==0 else (50*exponent)%33!=0
    assert F(50,33)*33==50 and F(78,11)*33==234 and F(89,11)*33==267
    # A conditional-entropy/normalization gap is not a small guessing error:
    # S contains k^2 independent bits and an unobserved independent W k bits.
    normalization_control=[]
    for k in (4,16,64):
        normalization_control.append(dict(secret_bits=k*k,missing_bits=k,
                                         normalized_missing_entropy=str(F(1,k)),
                                         best_guess_success=str(F(1,2**k))))
    # Locally perfect parity trades on all seven authorized 5-sets.
    # Every proper marginal is uniform and all overlapping marginals agree.
    local={}
    for s in (0,1):
        for a in authorized:
            ids=[i for i in range(7)if a>>i&1]
            local[s,a]=[dict(zip(ids,bits))for bits in product((0,1),repeat=5)if sum(bits)%2==s]
            assert len(local[s,a])==16
        for a,b in combinations(authorized,2):
            ids=[i for i in range(7)if(a&b)>>i&1]
            ca=Counter(tuple(row[i]for i in ids)for row in local[s,a])
            cb=Counter(tuple(row[i]for i in ids)for row in local[s,b])
            assert ca==cb and len(set(ca.values()))==1
    # Any global law with those supports must satisfy all decoder equations.
    global_support={s:[row for row in product((0,1),repeat=7)
                       if all(sum(row[i]for i in range(7)if a>>i&1)%2==s for a in authorized)]for s in(0,1)}
    assert global_support=={0:[(0,)*7],1:[(1,)*7]}
    # Such a law fails privacy even for a singleton, and cannot have the
    # prescribed 16-point authorized marginals. It is not a Gamma scheme.
    assert global_support[0][0][0]!=global_support[1][0][0]
    out=dict(verified=True,private_endpoint_completions=14,independent_authorized_fives=7,
             six_share_completion_equations=7,covered_fours=28,exceptional_fours=7,
             entropy_endpoint_powers=dict(secret=11,private_support=78,full_support=89),
             alphabet_endpoint_powers=dict(secret=33,share=50,private_support=234,full_support=267),
             normalized_entropy_control=normalization_control,
             parity_local_marginals_compatible=True,parity_global_gluing_impossible=True,
             scope='Necessary finite endpoint conditions and controls only; no endpoint exclusion or infimum improvement')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))

if __name__=='__main__':check()
