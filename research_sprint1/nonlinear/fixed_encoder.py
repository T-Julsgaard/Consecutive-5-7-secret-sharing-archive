"""Exact certificate for compression and source reweighting of the F17 scheme."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]

def eliminate(a,p):
 a=[list(map(lambda x:x%p,r)) for r in a]; piv=[]; k=0
 for j in range(len(a[0]) if a else 0):
  z=next((z for z in range(k,len(a)) if a[z][j]),None)
  if z is None: continue
  a[k],a[z]=a[z],a[k]; v=pow(a[k][j],-1,p); a[k]=[x*v%p for x in a[k]]
  for z in range(len(a)):
   if z!=k and a[z][j]:
    v=a[z][j]; a[z]=[(x-v*y)%p for x,y in zip(a[z],a[k])]
  piv.append(j); k+=1
  if k==len(a):break
 return a,piv

def rank(a,p):return len(eliminate(a,p)[1])
def solve(a,b,p):
 n=len(a[0]); k=len(b[0]); c,piv=eliminate([u+v for u,v in zip(a,b)],p)
 assert all(j<n for j in piv)
 out=[[0]*k for _ in range(n)]
 for r,j in enumerate(piv):out[j]=c[r][n:]
 assert all(sum(a[i][t]*out[t][j]for t in range(n))%p==b[i][j]%p for i in range(len(a))for j in range(k))
 return out

def trans(a):return list(map(list,zip(*a)))
def main():
 s=json.loads((ROOT/'constructions/cyclic_5_7_8_5.json').read_text()); p=s['field']; d=s['secret_dim']; n=d+s['random_dim']; blocks=s['shares']; mins=s['minimal_authorized']
 secret=[[int(i==j)for j in range(n)]for i in range(d)]
 coal=lambda m:[r for i,b in enumerate(blocks)if m>>i&1 for r in b]
 local=[]
 for i in range(7):
  maps=[]
  for m in mins:
   if not(m>>i&1):continue
   order=[i]+[j for j in range(7)if j!=i and m>>j&1]
   rows=[r for j in order for r in blocks[j]]
   coeff=trans(solve(trans(rows),trans(secret),p))
   assert rank(rows,p)==40
   maps.append(dict(coalition=m,order=order,reconstruction=coeff))
  assert rank([r[:8]for a in maps for r in a['reconstruction']],p)==8
  local.append(dict(participant=i,maps=maps))
 auth=lambda m:any(m&a==a for a in mins)
 priv=[m for m in range(128)if not auth(m)and all(auth(m|1<<i)for i in range(7)if not(m>>i&1))]
 ts=[]
 for m in priv:
  rows=coal(m); a=[r[d:]for r in rows]; b=[r[:d]for r in rows]
  assert rank(a,p)==38
  ts.append(dict(coalition=m,shift=solve(a,b,p)))
 base=ts[0]['shift']
 span=[[(a['shift'][j][k]-base[j][k])%p for j in range(38)]for a in ts[1:]for k in range(d)]
 spanrank=rank(span,p)
 print(json.dumps(dict(local_maps=35,complete_confusability_graphs=7,max_private_coalitions=len(priv),translation_span_rank=spanrank,random_dim=38)))
 out=dict(field=p,secret_dim=d,random_dim=38,scheme='constructions/cyclic_5_7_8_5.json',local_certificates=local,privacy_certificates=ts,translation_rank=spanrank)
 (ROOT/'research_sprint1/nonlinear/fixed_encoder_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
