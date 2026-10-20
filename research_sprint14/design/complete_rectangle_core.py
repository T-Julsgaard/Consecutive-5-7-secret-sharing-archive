"""Exact W-palette construction for one specified 72-row rectangle core."""
from itertools import combinations, product
from collections import defaultdict
from pathlib import Path
import json,time

HERE=Path(__file__).resolve().parent
data=json.loads((HERE/'build_rectangle_core.json').read_text())
rows=data['rows']
start=time.monotonic()


def generate(n):
    # A W fiber has the same U,V,T palettes and exactly one row for every
    # secret at every palette symbol, plus distinct UV pairs across secrets.
    classes=[]
    for s in range(3):
        groups=defaultdict(list)
        source=[i for i,row in enumerate(rows) if row[0]==s]
        for choice in combinations(source,n):
            palettes=tuple(tuple(sorted({rows[i][j] for i in choice})) for j in (1,2,3))
            if any(len(p)!=n for p in palettes):continue
            groups[palettes].append(choice)
        classes.append(groups)
    common=set(classes[0])&set(classes[1])&set(classes[2])
    candidates=[]
    for key in sorted(common):
        for a,b,c in product(*(group[key] for group in classes)):
            indices=tuple(sorted(a+b+c))
            uv=[tuple(rows[i][1:3]) for i in indices]
            if len(set(uv))!=len(uv):continue
            candidates.append(indices)
    return candidates, [len(g) for g in classes],len(common)


def exact_cover(candidates):
    masks=[sum(1<<i for i in c) for c in candidates]
    byrow=[[] for _ in rows]
    for j,c in enumerate(candidates):
        for i in c:byrow[i].append(j)
    full=(1<<len(rows))-1
    nodes=0
    def recurse(covered,path):
        nonlocal nodes
        nodes+=1
        if time.monotonic()-start>55:return None
        if covered==full:return path
        options=None
        for i in range(len(rows)):
            if covered>>i&1:continue
            available=[j for j in byrow[i] if not masks[j]&covered]
            if not available:return None
            if options is None or len(available)<len(options):options=available
            if len(options)==1:break
        for j in options:
            result=recurse(covered|masks[j],path+[j])
            if result is not None:return result
        return None
    solution=recurse(0,[])
    return solution,nodes


def main():
    candidates,counts,common=generate(4)
    print('n4 palettes',len(candidates),'palette_keys',counts,common,flush=True)
    by_size={4:len(candidates)}
    if not candidates:
        for n in (5,6):
            additional,_,_=generate(n)
            print('n',n,'palettes',len(additional),flush=True)
            by_size[n]=len(additional)
            candidates.extend(additional)
    solution,nodes=exact_cover(candidates)
    result={"core":"build_rectangle_core.json","initial_target_palette_size":4,
            "candidate_palettes":len(candidates),"matching_palette_key_counts":counts,
            "common_palette_keys":common,"exact_cover_nodes":nodes,
            "candidate_palettes_by_size":by_size,
            "elapsed_seconds":time.monotonic()-start,
            "solution":None if solution is None else [list(candidates[j]) for j in solution]}
    if solution is not None:
        labels=[None]*72
        for w,j in enumerate(solution):
            for i in candidates[j]:labels[i]=w
        result['rows_with_W']=[row+[labels[i]] for i,row in enumerate(rows)]
    (HERE/'complete_rectangle_core.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:result[k] for k in ('candidate_palettes','exact_cover_nodes','elapsed_seconds')}))
    print('solution',solution)


if __name__=='__main__':main()
