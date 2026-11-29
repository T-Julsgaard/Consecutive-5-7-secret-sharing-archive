"""Audit every stored member of the explicit iterated-AK dictionary."""
from contextlib import redirect_stdout
from pathlib import Path
import io,json
from check_joint_ak import check

folder=Path(__file__).with_name('iterated');data=json.loads((folder/'index.json').read_text())
seen=set();count=0
for record in data['records']:
    key=json.dumps(record['pairs']);assert key not in seen;seen.add(key)
    assert record['pairs'][0]==[43,212]
    assert (record['pairs'][1][0]|record['pairs'][1][1])&256
    saved=json.loads((folder/record['file']).read_text());assert saved['pairs']==record['pairs']
    if record['status']==0 and record['exact']:
        with redirect_stdout(io.StringIO()):check(folder/record['file'])
        count+=1
assert count==len(data['records'])==data['candidate_designs']==112
print(f'PASS: all{count} stored two-stage AK designs, including exact10-variable Shannon and all subset identities.')
