"""Independent standard-library check; imports no discovery-side code."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]

def rank(rows,p):
 basis={}
 for row in rows:
  v=[x%p for x in row]
  for k in sorted(basis):
   if v[k]:
    c=v[k]; v=[(a-c*b)%p for a,b in zip(v,basis[k])]
  if any(v):
   k=next(i for i,x in enumerate(v)if x); c=pow(v[k],-1,p)
   basis[k]=[x*c%p for x in v]
 return len(basis)

def main():
 c=json.loads((ROOT/'research_sprint1/nonlinear/fixed_encoder_certificate.json').read_text());s=json.loads((ROOT/c['scheme']).read_text());p=c['field'];d=c['secret_dim'];r=c['random_dim'];n=d+r
 assert (p,d,r)==(17,5,38)
 assert s['field']==p and s['secret_dim']==d and s['random_dim']==r
 mins=[127^((1<<i)|(1<<((i+1)%7)))for i in range(7)]
 assert sorted(mins)==sorted(s['minimal_authorized'])
 count=0
 assert len(c['local_certificates'])==7
 for i,entry in enumerate(c['local_certificates']):
  assert entry['participant']==i
  assert sorted(x['coalition']for x in entry['maps'])==sorted(m for m in mins if m>>i&1)
  stack=[]
  for item in entry['maps']:
   m=item['coalition'];order=item['order'];coeff=item['reconstruction']
   assert order[0]==i and len(order)==5 and set(order)=={j for j in range(7)if m>>j&1}
   rows=[row for j in order for row in s['shares'][j]]
   assert len(rows)==40 and rank(rows,p)==40
   assert len(coeff)==5 and all(len(row)==40 for row in coeff)
   for j in range(5):
    for col in range(n):assert sum(coeff[j][k]*rows[k][col]for k in range(40))%p==int(j==col)
   stack.extend(row[:8]for row in coeff);count+=1
  assert rank(stack,p)==8
 def auth(m):return any(m&a==a for a in mins)
 expected=[m for m in range(128)if not auth(m)and all(auth(m|1<<i)for i in range(7)if not m>>i&1)]
 entries=c['privacy_certificates'];assert sorted(x['coalition']for x in entries)==expected
 for e in entries:
  rows=[row for i,b in enumerate(s['shares'])if e['coalition']>>i&1 for row in b];t=e['shift']
  assert rank([row[d:]for row in rows],p)==r
  assert len(t)==r and all(len(row)==d for row in t)
  for row in rows:
   for k in range(d):assert sum(row[d+j]*t[j][k]for j in range(r))%p==row[k]
 base=entries[0]['shift']
 vectors=[[(e['shift'][j][k]-base[j][k])%p for j in range(r)]for e in entries[1:]for k in range(d)]
 assert rank(vectors,p)==r==c['translation_rank']
 print(json.dumps(dict(verified=True,source_equations=len(entries),reconstruction_equations=count,local_complete_graphs=7,translation_rank=r)))
if __name__=='__main__':main()
