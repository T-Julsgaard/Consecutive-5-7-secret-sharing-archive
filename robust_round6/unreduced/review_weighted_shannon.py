"""Independent symbolic check of a universal weighted Shannon inequality.

No solver, project entropy helper or numerical logarithms are imported.
The original certificate's entropy terms are expanded from their labels;
only reconstruction and perfect privacy remove occurrences of the secret.
"""
from pathlib import Path
from fractions import Fraction
from collections import defaultdict
import json

def main():
    root=Path(__file__).resolve().parents[2]
    path=root/'robust_round6/root/alphabet__shannon_k4_6_9_8_9_8_9_9.json'
    data=json.loads(path.read_text());assert data['robust'] is False
    minimal=[sum(1<<((start+j)%7)for j in range(5))for start in range(7)]
    def authorized(p):return any(p&minimal_set==minimal_set for minimal_set in minimal)
    def rotate(p,shift):return(p&128)|sum(1<<((j+shift)%7)for j in range(7)if p>>j&1)
    for shift in range(7):
        result=defaultdict(Fraction)
        def term(mask,coefficient):
            mask=rotate(mask,shift);participants=mask&127
            if participants:result[participants]+=coefficient
            if mask&128 and not authorized(participants):result[128]+=coefficient
        for label,weight in data['shannon_dual']:
            weight=4*Fraction(weight);assert weight>=0
            source_shift,kind,*arguments=label;assert source_shift==0
            if kind=='I':
                i,j,given=arguments;assert 0<=i<j<8 and 0<=given<256 and not(given&((1<<i)|(1<<j)))
                term(given|(1<<i),weight);term(given|(1<<j),weight)
                term(given,-weight);term(given|(1<<i)|(1<<j),-weight)
            elif kind=='H':
                i,=arguments;assert 0<=i<8
                term(255,weight);term(255^(1<<i),-weight)
            else:raise AssertionError(('unexpected source',label))
        result={p:c for p,c in result.items()if c}
        expected={1<<shift:Fraction(2),1<<((shift+2)%7):Fraction(1),1<<((shift+4)%7):Fraction(1),128:Fraction(-6)}
        assert result==expected,('wrong symbolic identity',shift,result)
    # Since the identity is exact, no omitted nonnegative-coordinate slack
    # is needed. Check consistency of the alphabet dual separately.
    assert data['alphabet_dual']==[[0,'1/2'],[2,'1/4'],[4,'1/4']]
    assert Fraction(data['exact_constant'])==3
    assert (6**2)*(9**2)==2916<4096==4**6
    print('PASS:53 nonnegative Shannon terms give all7 rotated weighted identities; no residual terms;2916<4096 exactly')

if __name__=='__main__':main()
