"""Generate an explicit linear 13/8 scheme for complement(C7) over F_23.

21 ideal blocks share MDS encodings of an eight-coordinate secret.  Seven
K_{2,3} blocks and fourteen K_{1,1,2} blocks cover each graph edge exactly eight
times, with each vertex receiving thirteen coordinates.
"""
import json
from pathlib import Path
from multipartite import EDGES, rotate

def generate():
    prime, d = 23, 8
    blocks = []
    for parts, multiplicity in [(((0,1),(3,4,5)),1), (((0,),(2,),(4,5)),2)]:
        for shift in range(7):
            for _ in range(multiplicity):
                blocks.append(rotate(parts,shift))
    shares = [[] for _ in range(7)]
    for j,parts in enumerate(blocks):
        encoded = [pow(j+1,k,prime) for k in range(d)]
        for part_number,part in enumerate(parts,1):
            row = [(part_number*x)%prime for x in encoded]+[int(i==j) for i in range(len(blocks))]
            for vertex in part:
                shares[vertex].append(row)
    assert len(blocks)==21 and all(len(s)==13 for s in shares)
    for u,v in EDGES:
        assert sum(any(u in a and v in b for a in parts for b in parts if a!=b) for parts in blocks)==8
    result = dict(name='complement-C7-MDS-multipartite-13-over-8',field=prime,secret_dim=d,
                  random_dim=len(blocks),shares=shares,
                  minimal_authorized=[(1<<u)|(1<<v) for u,v in EDGES],
                  construction={'blocks':blocks,'encoded_secret_nodes':list(range(1,22)),
                                'description':'Block j shares sum_k (j+1)^k*S_k using r_j+a*t_j for part a.'})
    path=Path(__file__).with_name('baseline_graph_13_8.json')
    path.write_text(json.dumps(result,indent=2)+'\n')
    print(f'Wrote {path.name}: F_{prime}, secret {d}, randomness {len(blocks)}, shares {[len(x) for x in shares]}')

if __name__=='__main__': generate()
