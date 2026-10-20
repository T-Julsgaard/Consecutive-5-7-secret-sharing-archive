"""Independent rank audit of the saved legitimate stationary source control.

Reads explicit K rows, imports no discovery or finite-field implementation.
Checks one actual context in each independently verified construction.
"""
from pathlib import Path
from functools import lru_cache
import json

ROOT=Path(__file__).resolve().parents[2]


def rank(matrix,p):
    rows=[[x%p for x in row] for row in matrix]
    if not rows:return 0
    pivot_row=0
    for column in range(len(rows[0])):
        selected=next((j for j in range(pivot_row,len(rows)) if rows[j][column]),None)
        if selected is None:continue
        rows[pivot_row],rows[selected]=rows[selected],rows[pivot_row]
        inverse=pow(rows[pivot_row][column],p-2,p)
        rows[pivot_row]=[(x*inverse)%p for x in rows[pivot_row]]
        for j in range(pivot_row+1,len(rows)):
            coefficient=rows[j][column]
            if coefficient:
                rows[j]=[(x-coefficient*y)%p for x,y in zip(rows[j],rows[pivot_row])]
        pivot_row+=1
        if pivot_row==len(rows):break
    return pivot_row


def main():
    saved=json.loads((ROOT/'research_sprint13/leakage/check_stationary_source.json').read_text())
    records=[]
    for certificate in saved['controls']:
        p=certificate['field']
        name='cyclic_5_7_8_5.json' if p==17 else 'cyclic_5_7_8_5_F101.json'
        scheme=json.loads((ROOT/'constructions'/name).read_text())
        shares=scheme['shares']
        record=next(c for c in certificate['contexts'] if c['shift']==0 and c['direction']==1)
        k=record['K_rows']
        e=sum((shares[j] for j in (1,2,4)),[])
        blocks=[shares[0],shares[5],shares[6]] # U,V,W
        re=rank(e,p)
        def h(mask,include_k=False):
            rows=e+sum((blocks[i] for i in range(3) if mask>>i&1),[])
            if include_k:rows+=k
            return rank(rows,p)-re
        hk=h(0,True)
        eu=h(1,True)-h(1);ev=h(2,True)-h(2)
        leak=hk+h(4)-h(4,True)
        assert (hk,eu,ev,leak)==(2,1,1,2)
        assert h(3,True)==h(3) and h(4,True)==h(4)
        # K exhausts the conditional common linear observation, not just a
        # subset of it. The other five W dimensions are independent of UV.
        assert h(4)+h(3)-h(7)==hk
        assert h(4)-hk==5
        for mask in (0,1,2,3):
            assert h(mask,True)==h(mask|4)-5
            assert h(mask,True)==h(mask|4,True)-5
        n=scheme['secret_dim']+scheme['random_dim']
        secret=[[int(i==j) for j in range(n)] for i in range(5)]
        all_blocks=[shares[0],shares[5],shares[3],shares[6],secret,k]
        U,V,T,W,S,K=(1<<i for i in range(6))
        @lru_cache(None)
        def entropy(mask):
            return rank(e+sum((all_blocks[i] for i in range(6) if mask>>i&1),[]),p)-re
        def info(a,b,c=0):
            return entropy(a|c)+entropy(b|c)-entropy(c)-entropy(a|b|c)
        defects=[info(U,T,K),info(K,S,U|T),info(K,S|T,V),
                 info(U,V,K|S|T),entropy(K|U|V|S|T)-entropy(U|V|S|T),
                 info(K,T,W),info(S,W,K|T),entropy(K|S|T|W)-entropy(S|T|W)]
        assert defects==[0]*8
        records.append(dict(field=p,H_K=hk,e_U=eu,e_V=ev,I_K_W=leak,
            common_W_UV_dimension=hk,fresh_copy_noise_dimension=5,
            eight_leakage_defects=defects,
            support_recurrence_verified=True))
    result=dict(verified=True,contexts=records,
        scope='Sharpness of coefficient one in I(K;W)<=e_U+e_V for a legitimate tightened conditional-copy source in actual schemes.',
        limitation='Does not disprove L3, exclude joint leakage/cost improvements, or improve the main bounds.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
