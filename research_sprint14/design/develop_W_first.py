"""One capped W-first C6 development test, with secret shifted modulo three."""
from itertools import permutations, combinations, product
from collections import Counter, defaultdict
from pathlib import Path
import json,time

HERE=Path(__file__).resolve().parent
START=time.monotonic()
IDENT=tuple(range(4))
PERMS=list(permutations(range(4)))
DER=[p for p in PERMS if all(p[i]!=i for i in range(4))]
PAIRS=[(p,q) for p in DER for q in DER if all(p[i]!=q[i] for i in range(4))]
PATTERNS=[((IDENT,)+p,(IDENT,)+q) for p,q in product(PAIRS,repeat=2)
          if len({(((IDENT,)+p)[s][i],((IDENT,)+q)[s][i])
                  for s in range(3) for i in range(4)})==12]
assert len(PATTERNS)==48
MAPS=list(permutations(range(6),4))


def side_filter(T,P):
    answer=[]
    for A in MAPS:
        differences=[[] for _ in range(3)]
        for s,i in product(range(3),range(4)):
            differences[(s-T[i])%3].append((A[P[s][i]]-T[i])%6)
        counts=[Counter(d) for d in differences]
        if any(len(c)!=2 or set(c.values())!={2} for c in counts):continue
        if set.union(*(set(c) for c in counts))!=set(range(6)):continue
        answer.append(A)
    return answer


def full_uv_condition(base):
    groups=defaultdict(list)
    for s,u,v,t in base:groups[(u-v)%6].append((s-u)%3)
    return len(groups)==4 and all(sorted(v)==[0,1,2] for v in groups.values())


def main():
    stages=Counter();first=None
    for T in combinations(range(6),4):
        cache={}
        for U,V in PATTERNS:
            for P in (U,V):
                if P not in cache:cache[P]=side_filter(T,P)
            AA,BB=cache[U],cache[V]
            stages['T_pattern_pairs']+=1
            stages['U_candidates']+=len(AA);stages['V_candidates']+=len(BB)
            for A,B in product(AA,BB):
                stages['separately_filtered_joins']+=1
                base=[(s,A[U[s][i]],B[V[s][i]],T[i]) for s,i in product(range(3),range(4))]
                groups=defaultdict(set)
                for s,u,v,t in base:groups[(s-t)%3].add(((u-t)%6,(v-t)%6))
                if any(len(c)!=4 for c in groups.values()):continue
                stages['cartesian_rectangle_pass']+=1
                if not full_uv_condition(base):continue
                stages['UV_privacy_completion_pass']+=1
                rows=[((s+w)%3,(u+w)%6,(v+w)%6,(t+w)%6,w)
                      for w in range(6) for s,u,v,t in base]
                first={'T':T,'U_pattern':U,'V_pattern':V,'A':A,'B':B,
                       'base_rows':base,'developed_rows':rows}
                break
            if first is not None:break
            if time.monotonic()-START>30:break
        if first is not None or time.monotonic()-START>30:break
    result={'mechanism':'W-first C6 shifts on U,V,T and C3 shift on S',
            'normalized_patterns':48,'all_T_palettes':15,'injections_per_side':360,
            'stages':dict(stages),'elapsed_seconds':time.monotonic()-START,
            'capped':time.monotonic()-START>30,'candidate':first,
            'scope':'one cyclic development mechanism, not all W-first constructions'}
    (HERE/'develop_W_first.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='candidate'}))
    print('CANDIDATE',first is not None)


if __name__=='__main__':main()
