"""Exact private heat-bath spectrum of the verified F17 construction.

The proof uses Fourier characters of a finite vector space; no state-space
enumeration or floating point eigenvalue computation is performed.
"""
from itertools import combinations
from pathlib import Path
import json
import time

ROOT=Path(__file__).resolve().parents[2]


def echelon(rows,p):
    basis={}
    for row in rows:
        v=[x%p for x in row]
        for pivot in sorted(basis):
            factor=v[pivot]
            if factor:
                other=basis[pivot]
                v=[(a-factor*b)%p for a,b in zip(v,other)]
        pivot=next((j for j,x in enumerate(v) if x),None)
        if pivot is not None:
            inverse=pow(v[pivot],-1,p)
            basis[pivot]=[(x*inverse)%p for x in v]
    return basis


def null_basis(rows,width,p):
    b=echelon(rows,p)
    answer=[]
    for free in range(width):
        if free in b:
            continue
        v=[0]*width;v[free]=1
        for pivot in sorted(b,reverse=True):
            v[pivot]=-sum(b[pivot][j]*v[j] for j in range(pivot+1,width))%p
        assert all(sum(a*x for a,x in zip(row,v))%p==0 for row in rows)
        answer.append(v)
    return answer


def main():
    start=time.monotonic()
    scheme=json.loads((ROOT/'constructions/cyclic_5_7_8_5.json').read_text())
    p=scheme['field'];d=scheme['secret_dim'];width=d+scheme['random_dim']
    assert p==17 and width==43 and d==5
    blocks=scheme['shares']
    assert len(echelon([v for block in blocks for v in block],p))==width
    masks=[127^((1<<i)|(1<<j)) for i,j in combinations(range(7),2)
           if (j-i)%7 not in (1,6)]
    kernels=[]
    for u in masks:
        rows=[v for i,block in enumerate(blocks) if u>>i&1 for v in block]
        kernel=null_basis(rows,width,p)
        assert len(kernel)==5
        kernels.append(kernel)
    tests=[];maximum_preserved=None;example=None
    for size in range(14,0,-1):
        checked=0
        for chosen in combinations(range(14),size):
            assert time.monotonic()-start<30,'Explicit 30-second bounded audit exceeded'
            vectors=[v for i in chosen for v in kernels[i]]
            rank=len(echelon(vectors,p));checked+=1
            if rank<width:
                character=null_basis(vectors,width,p)[0]
                preserved=[u for u,kernel in zip(masks,kernels)
                           if all(sum(a*x for a,x in zip(character,v))%p==0 for v in kernel)]
                assert len(preserved)==size
                maximum_preserved=size
                example=dict(character=character,preserved_private_masks=preserved,
                             annihilated_kernel_span_rank=rank)
                break
        tests.append(dict(included_bases=size,subsets_checked=checked,
                          all_spans_full=(maximum_preserved is None)))
        if maximum_preserved is not None:
            break
        assert time.monotonic()-start<30,'Explicit 30-second bounded audit exceeded'
    assert maximum_preserved is not None
    # Mutation control: zero is stationary and must not enter lambda_2.
    assert any(example['character'])
    result=dict(verified=True,field=p,input_dimension=width,private_masks=masks,
        kernel_dimensions=[len(k) for k in kernels],kernel_bases=kernels,
        rank_tests=tests,maximum_preserved_private_bases=maximum_preserved,
        second_eigenvalue=f'{maximum_preserved}/14',
        spectral_gap=f'{14-maximum_preserved}/14',positive_character=example,
        tensor_power_statement='Every positive tensor power has the same maximum nontrivial eigenvalue: preserving a block tuple requires preserving each block character.',
        seconds=time.monotonic()-start,
        scope='Actual verified 8/5 F17 scheme and tensor powers; not the 50/33 numerical endpoint, no unrestricted lower bound.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('kernel_bases','positive_character')},indent=2))


if __name__=='__main__':
    main()
