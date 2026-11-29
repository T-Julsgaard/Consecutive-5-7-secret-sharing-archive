"""Standard-library exact check of optimal-face and common-information certificates."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json
import re

HERE=Path(__file__).parent

def face():
    base=json.loads((HERE/'shannon_certificate.json').read_text())
    data=json.loads((HERE/'optimal_face_certificates.json').read_text())
    A=base['A']+[[1]+[0]*16,[-1]+[0]*16];b=list(map(F,base['b']))+[F(3,2),-F(3,2)]
    for cert in data['certificates']:
        x=list(map(F,cert['primal']));y={i:F(v) for i,v in cert['dual']}
        c=[0]*17;c[base['representatives'].index(cert['representative'])]=cert['sign']
        assert all(v>=0 for v in x+list(y.values()))
        assert all(sum(F(a)*v for a,v in zip(row,x))<=bound for row,bound in zip(A,b))
        assert all(sum(F(A[i][j])*v for i,v in y.items())>=c[j] for j in range(17))
        assert sum(b[i]*v for i,v in y.items())==sum(F(a)*v for a,v in zip(c,x))==F(cert['bound'])
    print(f'PASS: {len(data["certificates"])} exact coordinate bounds on optimal face.')

def ci(path):
    data=json.loads(Path(path).read_text());left,right=data['left'],data['right'];reps=data['representatives']
    free=data['free_auxiliary_sets'];n=17+len(free)
    def base(mask):
        s=mask&127;row=[0]*n
        if s:
            orbit=min(sum(1<<((shift+sign*i)%7) for i in range(7) if s>>i&1) for shift in range(7) for sign in (-1,1))
            row[reps.index(orbit)]=1
        auth=any(s>>i&1 and s>>j&1 and (j-i)%7 not in (1,6) for i,j in combinations(range(7),2))
        if data['access']=='original':auth=any(s & (127^(1<<i)^(1<<((i+1)%7))) == (127^(1<<i)^(1<<((i+1)%7))) for i in range(7))
        return row,int(bool(mask&128) and not auth)
    affine=[]
    for mask in range(512):
        s=mask&255
        if not mask&256 or s&left==left or s&right==right:affine.append(base(s))
        elif s==0:
            a,p=base(left);b,q=base(right);c,r=base(left|right)
            affine.append(([u+v-w for u,v,w in zip(a,b,c)],p+q-r))
        else:
            row=[0]*n;row[17+free.index(s)]=1;affine.append((row,0))
    def labeled(label):
        if label.startswith('H('):
            i=int(re.fullmatch(r'H\((\d+)\|rest\)',label)[1]);terms=[(1,511),(-1,511^(1<<i))]
        else:
            i,j,k=map(int,re.fullmatch(r'I\((\d+);(\d+)\|(\d+)\)',label).groups())
            assert not k&((1<<i)|(1<<j))
            terms=[(1,k|1<<i),(1,k|1<<j),(-1,k),(-1,k|1<<i|1<<j)]
        row=[0]*n;bound=0
        for mult,mask in terms:
            a,b=affine[mask];row=[u-mult*v for u,v in zip(row,a)];bound+=mult*b
        return row,bound
    A=data['A'];b=data['b'];x=list(map(F,data['primal']));y={i:F(v) for i,v in data['dual']}
    for row,bound,label in zip(A,b,data['labels']):assert (row,bound)==labeled(label)
    assert all(v>=0 for v in x+list(y.values()))
    assert all(sum(F(a)*v for a,v in zip(row,x))<=bound for row,bound in zip(A,b))
    assert all(sum(F(A[i][j])*v for i,v in y.items())>=(-1 if j==0 else 0) for j in range(n))
    assert sum(F(b[i])*v for i,v in y.items())==-x[0]==-F(data['linear_lower_bound'])
    h=[sum(F(a)*v for a,v in zip(row,x))+bound for row,bound in affine]
    # Check the auxiliary really is common information in this extension.
    assert h[256|left]==h[left] and h[256|right]==h[right]
    assert h[256]==h[left]+h[right]-h[left|right]
    print(f'PASS: exact {data["access"]} common-information linear bound {x[0]}, {len(y)} dual terms.')

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--ci');args=p.parse_args()
    if args.ci:ci(args.ci)
    else:face()
