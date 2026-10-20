"""Bounded exact classification of a 3-secret, 4-symbol conditional W fiber.

Normalize the first secret's U and V permutations to identity using separate
coordinate relabelings. No core or seven-participant construction is searched.
"""
from itertools import permutations
from pathlib import Path
import json


def main():
    n=4
    ident=tuple(range(n))
    perms=list(permutations(range(n)))
    compatible=lambda a,b: all(x!=y for x,y in zip(a,b))
    derangements=[p for p in perms if compatible(p,ident)]
    pairs=[(p,q) for p in derangements for q in derangements if compatible(p,q)]
    count=0
    complete=0
    commuting=0
    witnesses=[]
    types={}
    orbits={}
    all_fibers=[]
    def order(p):
        x=ident
        for k in range(1,13):
            x=tuple(p[j] for j in x)
            if x==ident:
                return k
        raise AssertionError('Invalid permutation')
    for ps in pairs:
        U=(ident,)+ps
        for qs in pairs:
            V=(ident,)+qs
            used={(U[s][t],V[s][t]) for s in range(3) for t in range(n)}
            if len(used)!=12:
                continue
            count+=1
            all_fibers.append((U,V))
            pu=tuple(next(u for u in range(n) if u not in [U[s][t] for s in range(3)]) for t in range(n))
            pv=tuple(next(v for v in range(n) if v not in [V[s][t] for s in range(3)]) for t in range(n))
            extends=all((u,v) not in used for u,v in zip(pu,pv))
            assert len(set(pu))==len(set(pv))==4
            if extends:
                complete+=1
            commute=lambda a,b: all(a[b[t]]==b[a[t]] for t in range(n))
            abelian=commute(*ps) and commute(*qs)
            if abelian:
                commuting+=1
            typ=','.join(map(str,sorted(order(p) for p in ps)))+' / '+','.join(map(str,sorted(order(p) for p in qs)))+' / extends='+str(extends)
            types[typ]=types.get(typ,0)+1
            if not extends or not abelian:
                witnesses.append(dict(U=U,V=V,extends=extends,commutes=abelian))
    def inverse(p):
        return tuple(p.index(i) for i in range(n))
    for U,V in all_fibers:
        images=[]
        for sp in permutations(range(3)):
            ui,vi=inverse(U[sp[0]]),inverse(V[sp[0]])
            for tau in perms:
                ti=inverse(tau)
                images.append(tuple(ti[inv[rows[s][tau[t]]]]
                    for rows,inv in ((U,ui),(V,vi)) for s in sp[1:] for t in range(n)))
        canonical=min(images)
        key=','.join(map(str,canonical))
        orbits[key]=orbits.get(key,0)+1
    out=dict(verified=True,normalization='Separate U,V relabelings make first rows identity',
             compatible_ordered_derangement_pairs=len(pairs),normalized_fibers=count,
             fibers_extending_to_four_secret_OA=complete,
             fibers_with_commuting_normalized_U_and_V_permutations=commuting,
             permutation_order_types=types,
             coordinate_relabeling_orbits=orbits,
             exceptional_witnesses=witnesses,
             scope='Classification of conditional fibers only; no global rectangle compatibility asserted.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='exceptional_witnesses'},indent=2))


if __name__=='__main__':
    main()
