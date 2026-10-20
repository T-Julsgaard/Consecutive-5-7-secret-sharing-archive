"""Construct one m=3,q=6 rectangle core on K6,6 minus a 12-cycle."""
from itertools import combinations, combinations_with_replacement, permutations, product
from collections import Counter
from pathlib import Path
import json


def matchings(items):
    if not items:
        yield []
        return
    a, *rest = items
    for b in rest:
        for tail in matchings([x for x in rest if x != b]):
            yield [(a, b)]+tail


def main():
    # Forbidden edges u-v when v=u or u+1: one cycle of length twelve.
    graph = {(u,v) for u in range(6) for v in range(6)
             if v not in (u,(u+1)%6)}
    resolutions = []
    for U in matchings(list(range(6))):
        for V in matchings(list(range(6))):
            for p in permutations(range(3)):
                rectangles = [tuple((u,v) for u in U[i] for v in V[p[i]])
                              for i in range(3)]
                edges = set(sum((list(x) for x in rectangles), []))
                if edges <= graph:
                    resolutions.append((U,[V[p[i]] for i in range(3)],rectangles,edges))
    print("resolutions", len(resolutions))
    for a, first in enumerate(resolutions):
        for b in range(a+1,len(resolutions)):
            second=resolutions[b]
            if first[3].isdisjoint(second[3]):
                # For each base resolution, duplicate it three times and rotate
                # the colors, so every edge sees all three secrets exactly once.
                f,g=[],[]
                for res in (first,second):
                    for shift in range(3):
                        ft,gt=[None]*6,[None]*6
                        for i in range(3):
                            s=(i+shift)%3
                            for u in res[0][i]: ft[u]=s
                            for v in res[1][i]: gt[v]=s
                        f.append(ft);g.append(gt)
                result={"m":3,"q":6,"U_decoder":f,"V_decoder":g,
                        "graph":[list(e) for e in sorted(graph)],
                        "resolutions":[a,b]}
                rows=[]
                for t,u,v in product(range(6),repeat=3):
                    if f[t][u]==g[t][v]: rows.append([f[t][u],u,v,t])
                result["rows"]=rows
                assert len(rows)==72
                Path(__file__).with_suffix(".json").write_text(json.dumps(result,indent=2)+"\n")
                print("core found",a,b,"rows",len(rows))
                return
    covers=0
    for choice in combinations_with_replacement(range(len(resolutions)),6):
        counts=Counter(e for j in choice for e in resolutions[j][3])
        if len(counts)!=24 or set(counts.values())!={3}: continue
        covers+=1
        rects=[resolutions[j][2][i] for j in choice for i in range(3)]
        adj=[set() for _ in rects]
        for a,b in combinations(range(18),2):
            if a//3==b//3 or not set(rects[a]).isdisjoint(rects[b]):
                adj[a].add(b);adj[b].add(a)
        colors={0:0,1:1,2:2}
        def color():
            if len(colors)==18: return True
            a=max((a for a in range(18) if a not in colors),
                  key=lambda a:(len({colors[b] for b in adj[a] if b in colors}),len(adj[a])))
            used={colors[b] for b in adj[a] if b in colors}
            for c in range(3):
                if c in used: continue
                colors[a]=c
                if color(): return True
                del colors[a]
            return False
        if not color(): continue
        f,g=[],[]
        for t,j in enumerate(choice):
            ft,gt=[None]*6,[None]*6
            for i in range(3):
                s=colors[3*t+i]
                for u in resolutions[j][0][i]:ft[u]=s
                for v in resolutions[j][1][i]:gt[v]=s
            f.append(ft);g.append(gt)
        rows=[[f[t][u],u,v,t] for t,u,v in product(range(6),repeat=3) if f[t][u]==g[t][v]]
        result={"m":3,"q":6,"U_decoder":f,"V_decoder":g,
                "graph":[list(e) for e in sorted(graph)],
                "resolutions":list(choice),"rows":rows,"covers_examined":covers}
        Path(__file__).with_suffix(".json").write_text(json.dumps(result,indent=2)+"\n")
        print("core found",choice,"rows",len(rows),"covers",covers)
        return
    result={"resolutions":len(resolutions),"disjoint_pair_exists":False,"six_factor_covers":covers}
    Path(__file__).with_suffix(".json").write_text(json.dumps(result,indent=2)+"\n")
    print("no disjoint pair")


if __name__=="__main__": main()
