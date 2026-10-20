"""Independent finite W completions and exhaustive m=2 color-class audit.

Each block's original source is uniform. W is deterministic on that source,
as required by private-pair completion. No other construction code imported.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import json


def source(m,decoder_rich=False):
    rows=[]
    for s,c,k,i,j in product(range(m),range(m),range(2),range(2),range(2)):
        if decoder_rich:
            assert m==4
            a=(s-c-i*k)%4
            b=(s-c-(2+j)*k)%4
        else:
            a=(s-c)%m
            b=(a-k*(1+j if m==4 else 1))%m
        w=((s+(i^k)+2*(j^k))%4 if m==4 else (i^k^s,j^k))
        rows.append(((a,i),(b,j),(c,k),w,s))
    return rows


def counts(rows,mask):
    return Counter(tuple(row[i] for i in range(5) if mask>>i&1) for row in rows)


def independent(rows,left,right):
    l,r,joint=counts(rows,left),counts(rows,right),counts(rows,left|right)
    # Privacy tests use disjoint masks, and preserve original coordinate order.
    return all(joint[tuple(row[i] for i in range(5) if (left|right)>>i&1)]*len(rows)
               == l[tuple(row[i] for i in range(5) if left>>i&1)]
                  *r[tuple(row[i] for i in range(5) if right>>i&1)] for row in rows)


def determines(rows,given,target):
    mapping={}
    for row in rows:
        a=tuple(row[i] for i in range(5) if given>>i&1)
        b=tuple(row[i] for i in range(5) if target>>i&1)
        if a in mapping and mapping[a]!=b:
            return False
        mapping[a]=b
    return True


def check_block(m,decoder_rich=False):
    rows=source(m,decoder_rich)
    assert len(set(rows))==len(rows)
    h=[]
    for mask in range(32):
        projected=counts(rows,mask)
        assert len(set(projected.values()))==1, ('projection not uniform',m,mask)
        n=len(projected)
        assert n & (n-1)==0
        h.append(n.bit_length()-1)
    # Share order U,V,T,W; secret bit16. Minimal auth UT,VT,UVW.
    for mask in range(16):
        auth=mask&5==5 or mask&6==6 or mask&11==11
        if auth:
            assert determines(rows,mask,16),(m,'recovery',mask)
        else:
            assert independent(rows,mask,16),(m,'privacy',mask)
    # All four maximal private pairs complete the whole old source with S.
    for private in (3,9,10,12):
        assert determines(rows,private|16,31),(m,'private completion',private)
    return dict(outcomes=len(rows),profile_bits=h,W_bits=h[8],
                D_bits=h[9]+h[3]-h[1]-h[11]+h[10]+h[3]-h[2]-h[11],
                J_bits=h[1]+h[2]-h[3],r_bits=h[8]+h[3]-h[11])


def color_classes_m2():
    # Any deterministic W fiber has n rows under each secret, where n is
    # the common number of U,V,T palette values; each coordinate is injective
    # within a fixed-secret fiber by private completion. Thus 1<=n<=4.
    rows=source(2)
    by_secret=[[i for i,row in enumerate(rows) if row[4]==s] for s in (0,1)]
    result={}
    examples={}
    for n in range(1,5):
        indexed=[]
        for s in (0,1):
            groups=defaultdict(list)
            for subset in combinations(by_secret[s],n):
                palettes=tuple(frozenset(rows[i][j] for i in subset) for j in range(3))
                if all(len(p)==n for p in palettes):
                    groups[palettes].append(subset)
            indexed.append(groups)
        found=[]
        for palettes,first_sets in indexed[0].items():
            for first in first_sets:
                first_uv={(rows[i][0],rows[i][1]) for i in first}
                for second in indexed[1].get(palettes,[]):
                    # UVW must decode S, so different secrets cannot share UV
                    # within the same W fiber.
                    if first_uv.isdisjoint((rows[i][0],rows[i][1]) for i in second):
                        found.append(first+second)
        result[str(2*n)]=len(found)
        if found:
            examples[str(2*n)]=list(found[0])
    return dict(admissible_fibers_by_size=result,example_row_indices=examples,
                source_rows=len(rows),exhaustive=True)


def main():
    result=dict(verified=True,blocks={str(m):check_block(m) for m in (2,4)},
                m2_all_color_classes=color_classes_m2(),
                scope='Actual local four-share completions only; no cyclic scheme or universal lower bound.')
    result['alternative_decoder_rich_m4_completion']=check_block(4,True)
    assert result['alternative_decoder_rich_m4_completion']==result['blocks']['4']
    assert result['m2_all_color_classes']['admissible_fibers_by_size']=={
        '2':0,'4':0,'6':0,'8':112}
    assert all(result['blocks'][str(m)]['W_bits']==2 for m in (2,4))
    combined=[16*a+b for a,b in zip(result['blocks']['4']['profile_bits'],
                                    result['blocks']['2']['profile_bits'])]
    endpoint=[0,50,50,84,50,100,100,117,42,84,84,117,84,117,117,117,
              33,83,83,117,83,100,100,117,75,117,117,117,117,117,117,117]
    differences={str(i):dict(completion=combined[i],endpoint=endpoint[i])
                 for i in range(32) if combined[i]!=endpoint[i]}
    assert differences=={'8':dict(completion=34,endpoint=42),
                         '24':dict(completion=67,endpoint=75)}
    result['independent_product']=dict(profile_bits=combined,
        endpoint_coordinate_differences=differences,D_bits=2,J_bits=16,r_bits=1,
        limitation='This finite checker constructs blockwise W only; separate statistic and hypercontractivity proofs bound all joint W encodings.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
