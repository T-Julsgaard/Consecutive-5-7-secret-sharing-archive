"""Exact rank audit of a sharp Delta=D control for the robust linear target.

One independent field symbol is appended to U,V,W of the known equality
control. This tests a local source and does not improve a cyclic bound.
"""
import json
from pathlib import Path


def rank(rows,p):
    pivots={}
    for original in rows:
        row=[x%p for x in original]
        for col in sorted(pivots):
            a=row[col]
            row=[(x-a*y)%p for x,y in zip(row,pivots[col])]
        col=next((i for i,x in enumerate(row) if x),None)
        if col is not None:
            inv=pow(row[col],-1,p)
            pivots[col]=[x*inv%p for x in row]
    return len(pivots)


def check(path):
    x=json.loads(path.read_text());p=x['field'];n=x['secret_dim']+x['random_dim']
    blocks=[[[*row,0] for row in block] for block in x['shares']]
    E=sum([blocks[i] for i in (1,2,4)],[])
    secret=[[int(i==j) for j in range(n+1)] for i in range(5)]
    noise=[[0]*n+[1]]
    S,U,V,T,W=[1<<i for i in range(5)]
    labels=[secret,blocks[0]+noise,blocks[5]+noise,blocks[3],blocks[6]+noise]
    def h(mask):
        rr=E+[row for i,block in enumerate(labels) if mask>>i&1 for row in block]
        return rank(rr,p)-rank(E,p)
    def info(a,b,c=0):
        return h(a|c)+h(b|c)-h(c)-h(a|b|c)
    for pair in (U|V,U|W,V|W,T|W):
        assert info(S,pair)==0 and h(S|pair)==h(31)
    for auth in (U|T,V|T,U|V|W):
        assert h(auth|S)==h(auth)
    a=info(U,T);b=info(V,T);c=info(U,V,S|T)
    delta=info(U,V)-info(U,V,W)
    robust_weight=h(T)+h(T|W)-h(W)-3*h(S)
    assert (a,b,c,delta,robust_weight)==(0,0,1,1,0)
    return dict(field=p,a=a,b=b,c=c,Delta=delta,D=a+b+c,
                robust_weighted_inequality_slack=robust_weight,
                all_privacy_recovery_completion_verified=True)


def main():
    root=Path(__file__).resolve().parents[2]
    controls=[check(root/'constructions'/f) for f in
              ('cyclic_5_7_8_5.json','cyclic_5_7_8_5_F101.json')]
    result=dict(verified=True,controls=controls,
        scope='Sharpness of coefficient one for all-law robust target; not a connected-component sharpness claim or universal nonlinear proof.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
