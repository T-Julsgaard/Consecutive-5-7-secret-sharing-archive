"""Independent direct-row audit of the specified W-first cyclic mechanism."""
from itertools import permutations,combinations,product
from collections import Counter
from pathlib import Path
import json,time

HERE=Path(__file__).resolve().parent
START=time.monotonic()
I=tuple(range(4));P=list(permutations(range(4)))
latin=[]
for a,b in product(P,repeat=2):
    rows=(I,a,b)
    if all(len({r[i] for r in rows})==3 for i in range(4)):latin.append(rows)
patterns=[(U,V) for U,V in product(latin,repeat=2)
          if len({(U[s][i],V[s][i]) for s,i in product(range(3),range(4))})==12]
assert len(patterns)==48
injections=list(permutations(range(6),4))


def valid_side(T,U,A):
    # Verify actual 72-row UT law, not the discovery difference-counter test.
    counts=Counter()
    for s,i,w in product(range(3),range(4),range(6)):
        counts[((s+w)%3,(A[U[s][i]]+w)%6,(T[i]+w)%6)]+=1
    byUT={}
    for (s,u,t),count in counts.items():
        if (u,t) in byUT:return False
        byUT[u,t]=(s,count)
    return len(byUT)==36 and all(c==2 for s,c in byUT.values())


def main():
    stats=Counter(); first_failure=None
    for T in combinations(range(6),4):
        cache={}
        for U,V in patterns:
            for X in (U,V):
                if X not in cache:cache[X]=[A for A in injections if valid_side(T,X,A)]
            AA,BB=cache[U],cache[V]
            stats['T_pattern_pairs']+=1
            stats['U_candidates']+=len(AA);stats['V_candidates']+=len(BB)
            for A,B in product(AA,BB):
                stats['separately_filtered_joins']+=1
                rows=[((s+w)%3,(A[U[s][i]]+w)%6,(B[V[s][i]]+w)%6,(T[i]+w)%6,w)
                      for s,i,w in product(range(3),range(4),range(6))]
                joint=Counter((s,t,u,v) for s,u,v,t,w in rows)
                su=Counter((s,t,u) for s,u,v,t,w in rows)
                sv=Counter((s,t,v) for s,u,v,t,w in rows)
                failure=next(((s,t,u,v,c,su[s,t,u],sv[s,t,v])
                              for (s,t,u,v),c in joint.items()
                              if 4*c!=su[s,t,u]*sv[s,t,v]),None)
                if failure is None:stats['ST_conditional_independence_pass']+=1
                else:
                    stats['ST_conditional_independence_failure']+=1
                    if first_failure is None:first_failure={'T':T,'U':U,'V':V,'A':A,'B':B,
                                                           'joint_integer_failure':failure}
    assert stats['T_pattern_pairs']==720
    assert stats['U_candidates']==stats['V_candidates']==864
    assert stats['separately_filtered_joins']==3888
    assert stats['ST_conditional_independence_pass']==0
    result={'checked':True,'counts':dict(stats),'first_failure':first_failure,
            'elapsed_seconds':time.monotonic()-START,
            'claim':'no uniform source in the specified single-orbit C6/C3 W-first mechanism'}
    (HERE/'check_W_first_development.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='first_failure'}))


if __name__=='__main__':main()
