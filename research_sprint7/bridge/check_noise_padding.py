"""Exact control for why normalized face stability need not uniformize a law.

The general scheme transformation is proved in the accompanying note.
This checks its rational noise arithmetic and a tiny perfect-sharing model.
It does not construct a cyclic scheme near 50/33.
"""
from fractions import Fraction as F
from collections import defaultdict
from pathlib import Path
import json

def main():
    results=[]
    for k in range(1,11):
        n=2**k
        noise={0:F(1,2),**{j:F(1,2*n) for j in range(1,n+1)}}
        assert sum(noise.values()) == 1
        variation=sum(abs(p-F(1,n+1)) for p in noise.values())/2
        assert variation == F(1,2)-F(1,n+1)
        assert sum(p*(-p.denominator.bit_length()+1) for p in noise.values()) == -1-F(k,2)
        # S,R are independent uniform bits; (R,W), R xor S are shares.
        conditional=[defaultdict(F),defaultdict(F)]
        x_marginal=[defaultdict(F),defaultdict(F)]
        y_marginal=[defaultdict(F),defaultdict(F)]
        for s in (0,1):
            for r in (0,1):
                for w,p in noise.items():
                    x=(r,w);y=r^s
                    conditional[s][x,y]+=p/2
                    x_marginal[s][x]+=p/2;y_marginal[s][y]+=p/2
                    assert x[0]^y == s
        assert x_marginal[0] == x_marginal[1]
        assert y_marginal[0] == y_marginal[1]
        results.append(dict(k=k,noise_alphabet=n+1,noise_entropy_bits=str(1+F(k,2)),
                            distance_from_uniform_noise=str(variation),
                            actual_F17_k_squared_blocks_ratio_overhead_upper=str(F(k+1,20*k*k))))
    out=dict(verified=True,controls=results,
             general_transformation='Append independent W_k to one share; privacy and recovery remain exact.',
             scope='Actual perfect cyclic schemes approaching8/5 follow from verified F17 tensor blocks; approaching50/33 is a conditional statement only.',
             caution='Does not rule out removing padding or finding an equivalent uniform scheme.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(dict(verified=True,noise_parameters_checked=len(results),
                         last_distance=results[-1]['distance_from_uniform_noise']),indent=2))

if __name__ == '__main__':main()
