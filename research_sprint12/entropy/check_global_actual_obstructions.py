"""Exact global controls: actual linear statistics and the endpoint budget.

No construction/checking module is imported. This is not an unrestricted
lower bound or an endpoint-realizability certificate.
"""
from fractions import Fraction as F
from pathlib import Path
import json


def echelon(rows,p):
    basis={}
    for original in rows:
        row=[x%p for x in original]
        for col in sorted(basis):
            if row[col]:
                mult=row[col]
                row=[(a-mult*b)%p for a,b in zip(row,basis[col])]
        pivot=next((i for i,x in enumerate(row) if x),None)
        if pivot is not None:
            inv=pow(row[pivot],-1,p)
            basis[pivot]=[x*inv%p for x in row]
    return basis


def rank(rows,p):
    return len(echelon(rows,p))


def coefficients(rows,targets,p):
    basis={};n=len(rows)
    for j,original in enumerate(rows):
        row=[x%p for x in original]; coef=[int(k==j) for k in range(n)]
        for col in sorted(basis):
            if row[col]:
                mult=row[col]; b,c=basis[col]
                row=[(x-mult*y)%p for x,y in zip(row,b)]
                coef=[(x-mult*y)%p for x,y in zip(coef,c)]
        pivot=next((i for i,x in enumerate(row) if x),None)
        assert pivot is not None
        inv=pow(row[pivot],-1,p)
        basis[pivot]=([x*inv%p for x in row],[x*inv%p for x in coef])
    answer=[]
    for target in targets:
        remainder=target[:];coef=[0]*n
        for col in sorted(basis):
            if remainder[col]:
                mult=remainder[col];b,c=basis[col]
                remainder=[(x-mult*y)%p for x,y in zip(remainder,b)]
                coef=[(x+mult*y)%p for x,y in zip(coef,c)]
        assert not any(remainder)
        assert all(sum(coef[k]*rows[k][j] for k in range(n))%p==target[j] for j in range(len(target)))
        answer.append(coef)
    return answer


def check_actual(path):
    scheme=json.loads(path.read_text());p=scheme['field'];width=scheme['secret_dim']+scheme['random_dim']
    blocks=scheme['shares'];secret=[[int(i==j) for j in range(width)] for i in range(5)]
    def rows(mask):
        return [row for i in range(7) if mask>>i&1 for row in blocks[i]]
    contexts=[]
    for shift in range(7):
        for direction in [-1,1]:
            vtx=lambda j:(shift+direction*j)%7
            E=sum(1<<vtx(j) for j in [1,2,4]);U=1<<vtx(0);V=1<<vtx(5);T=1<<vtx(3)
            er=rows(E);ur=rows(U);vr=rows(V);tr=rows(T)
            statistics=[]
            for given in [U,V]:
                mask=E|given|T;rr=rows(mask)
                cc=coefficients(rr,secret,p)
                positions=[];start=0
                for vertex in range(7):
                    if mask>>vertex&1:
                        if given>>vertex&1:
                            positions.extend(range(start,start+len(blocks[vertex])))
                        start+=len(blocks[vertex])
                stat=[[sum(c[j]*rr[j][k] for j in positions)%p for k in range(width)] for c in cc]
                hA=rank(er+stat,p)-rank(er,p)
                recovery=rank(er+tr+stat+secret,p)-rank(er+tr+stat,p)
                cmi=rank(er+stat+ur,p)+rank(er+stat+vr,p)-rank(er+stat,p)-rank(er+stat+ur+vr,p)
                assert hA==5 and recovery==cmi==0
                statistics.append(dict(input_mask=given,H_A_given_E=hA,
                    H_secret_given_E_T_A=recovery,I_U_V_given_E_A=cmi))
            j=rank(er+ur,p)+rank(er+vr,p)-rank(er,p)-rank(er+ur+vr,p)
            markov=rank(er+secret+tr+ur,p)+rank(er+secret+tr+vr,p)-rank(er+secret+tr,p)-rank(er+secret+tr+ur+vr,p)
            assert j==2 and markov==0
            contexts.append(dict(E=E,U=U,V=V,T=T,conditional_linear_common_dimension=j,
                I_U_V_given_S_E_T=markov,statistics=statistics,
                ribbon_counterexample=dict(I_K_UV=2,I_K_U=2,I_K_V=2,
                    proposed_RHS='7/3',violates=True)))
    return dict(field=p,contexts=contexts,scope='Actual 8/5 scheme only; all 14 contexts have a 5-unit statistic '
        'and a nonzero linear common part disproving the proposed strong ribbon there.')


def endpoint_budgets(root):
    face=json.loads((root/'research_sprint2/theory/original_face.json').read_text())['profile']
    def canon(m):
        return min(sum(1<<((s+d*i)%7) for i in range(7) if m>>i&1) for s in range(7) for d in [-1,1])
    def auth(m):
        return any(m&a==a for a in [127^((1<<i)|(1<<((i+1)%7))) for i in range(7)])
    def h(m):
        return (F(face[str(canon(m&127))]) if m&127 else F(0))+(int(bool(m&128) and not auth(m&127)))
    def hc(a,b):return h(a|b)-h(b)
    def info(a,b,c):return h(a|c)+h(b|c)-h(c)-h(a|b|c)
    E,U,V,T,W,S=22,1,32,8,64,128
    vals={a:hc(a,E)-1+hc(S,E|a|T)+info(S,T|W,E)+info(U,V,E|a)+hc(a,E|U) for a in range(256)}
    mn=min(vals.values());minimizers=[a for a,x in vals.items() if x==mn]
    deterministic=[a for a in range(256) if hc(a,E|U)==0]
    decode=[a for a in deterministic if hc(S,E|a|T)==0]
    assert mn==F(16,33)
    assert len(deterministic)==16 and len(decode)==8
    assert all(hc(a,E)==F(50,33) for a in decode)
    return dict(coordinate_auxiliaries_checked=256,minimum_budget=str(mn),minimizing_masks=minimizers,
        endpoint_interaction_information='7/33',literal_U_functions=len(deterministic),
        literal_decoding_U_functions=len(decode),their_entropy='50/33',
        scope='All auxiliaries consisting of literal groups of the eight original variables only; '
              'does not exclude non-coordinate functions, randomized auxiliaries, or a global theorem producing them.')


def main():
    root=Path(__file__).resolve().parents[2]
    actual=[check_actual(root/'constructions'/file) for file in ['cyclic_5_7_8_5.json','cyclic_5_7_8_5_F101.json']]
    result=dict(verified=True,actual_scheme_controls=actual,endpoint_coordinate_budgets=endpoint_budgets(root))
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(verified=True,fields=[r['field'] for r in actual],contexts_per_field=14,
        statistic_entropy=5,secret_entropy=5,common_dimension=2,
        endpoint_coordinate_budgets=result['endpoint_coordinate_budgets']),indent=2))


if __name__=='__main__':main()
