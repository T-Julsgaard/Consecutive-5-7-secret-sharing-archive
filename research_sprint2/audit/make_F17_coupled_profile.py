"""Create a small actual-scheme regression input for the independent checker."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import json
from check_cross_context import intersection, echelon

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
scheme = json.loads((ROOT/'constructions/cyclic_5_7_8_5.json').read_text())
p = scheme['field']
d = scheme['secret_dim']
width = d + scheme['random_dim']
secret = [[int(i == j) for i in range(width)] for j in range(d)]
blocks = scheme['shares'] + [secret]
def rows(t):
    return [r for i,b in enumerate(blocks) if t>>i&1 for r in b]
families = [dict(support=55,target=64,copies=2),dict(support=118,target=8,copies=2)]
sources = [intersection(rows(f['support']),rows(f['target']),p,width) for f in families]
profile = []
for t in range(256):
    for k in product(range(3),repeat=2):
        r = rows(t) + sum((source for count,source in zip(k,sources) if count),[])
        profile.append([t,list(k),str(Q(len(echelon(r,p,width)[0]),d))])
out = dict(description=__doc__,families=families,entropy_profile=profile)
target = HERE/'F17_coupled_profile.json'
target.write_text(json.dumps(out,indent=2)+'\n')
print(target)
