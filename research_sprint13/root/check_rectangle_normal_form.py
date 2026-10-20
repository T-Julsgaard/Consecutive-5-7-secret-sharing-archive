"""Exact probability audit of the finite local rectangle-and-label normal form.

Reconstructs the law from decoder partitions and product marginal weights;
compares against a separate direct perfectness/independence implementation.
No distribution satisfying the new conjecture is inferred from entropies.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


def marg(law,coords):
    out=defaultdict(F)
    for row,p in law.items():
        out[tuple(row[i] for i in coords)]+=p
    return dict(out)


def functional(law,given,target):
    out={}
    for row,p in law.items():
        if not p:continue
        a=tuple(row[i] for i in given);b=tuple(row[i] for i in target)
        if a in out and out[a]!=b:raise ValueError('nonfunctional')
        out[a]=b
    return out


def independent(law,a,b,c=()):
    ab=marg(law,a+b+c);ac=marg(law,a+c);bc=marg(law,b+c);cc=marg(law,c)
    for key,p in ab.items():
        ka=key[:len(a)];kb=key[len(a):len(a)+len(b)];kc=key[len(a)+len(b):]
        if p*cc[kc]!=ac[ka+kc]*bc[kb+kc]:raise ValueError('dependent')


def direct(law):
    assert sum(law.values())==1 and all(p>0 for p in law.values())
    ps=marg(law,(0,));assert set(ps.values())=={F(1,len(ps))}
    for mask in range(16):
        coords=tuple(i+1 for i in range(4) if mask>>i&1)
        auth=mask&5==5 or mask&6==6 or mask&11==11
        if auth:functional(law,coords,(0,))
        else:independent(law,(0,),coords)
    for pair in ((1,2),(1,4),(2,4),(3,4)):
        functional(law,(0,)+pair,(0,1,2,3,4))
    independent(law,(1,),(3,));independent(law,(2,),(3,))
    independent(law,(1,),(2,),(0,3))
    return True


def normal_form(law):
    assert all(p>0 for p in law.values())
    ps=marg(law,(0,));m=len(ps)
    assert sum(law.values())==1 and set(ps.values())=={F(1,m)}
    pu={u[0]:p for u,p in marg(law,(1,)).items()}
    pv={v[0]:p for v,p in marg(law,(2,)).items()}
    pt={t[0]:p for t,p in marg(law,(3,)).items()}
    f=functional(law,(3,1),(0,));g=functional(law,(3,2),(0,))
    assert set(f)==set(product(pt,pu)) and set(g)==set(product(pt,pv))
    secrets=[s[0] for s in ps]
    for t,s in product(pt,secrets):
        assert sum(pu[u] for u in pu if f[t,u]==(s,))==F(1,m)
        assert sum(pv[v] for v in pv if g[t,v]==(s,))==F(1,m)
    predicted={}
    for t,u,v in product(pt,pu,pv):
        if f[t,u]==g[t,v]:
            s=f[t,u][0]
            predicted[s,u,v,t]=m*pu[u]*pv[v]*pt[t]
    assert predicted==marg(law,(0,1,2,3))
    by_edge=defaultdict(dict)
    for s,u,v,t in predicted:
        assert s not in by_edge[u,v]
        by_edge[u,v][s]=t
    for ts in by_edge.values():
        assert set(ts)==set(secrets)
        assert len({pt[t] for t in ts.values()})==1
    label=functional(law,(0,1,2,3),(4,))
    assert set(label)==set(predicted)
    assert {key+(label[key][0],):p for key,p in predicted.items()}==law
    functional(law,(1,2,4),(0,))
    # Each positive share/W pair must have one completion under EVERY secret,
    # and its product probability must be the same across secrets.
    for coord,other in ((1,(2,3)),(2,(1,3)),(3,(1,2))):
        bins=defaultdict(dict)
        for s,u,v,t in predicted:
            row=(s,u,v,t,label[s,u,v,t][0]);key=(row[coord],row[4])
            assert s not in bins[key]
            weights={1:pu[u],2:pv[v],3:pt[t]}
            bins[key][s]=weights[other[0]]*weights[other[1]]
        for vals in bins.values():
            assert set(vals)==set(secrets) and len(set(vals.values()))==1
    return dict(secrets=m,U_symbols=len(pu),V_symbols=len(pv),T_symbols=len(pt),
                W_symbols=len(marg(law,(4,))),positive_rows=len(law),
                decoder_rectangles=m*len(pt),UV_edges=len(by_edge),
                probability_values=sorted({str(p) for p in law.values()}))


def make(m,rich=False,weighted=False):
    law={}
    for s,c,k,i,j in product(range(m),range(m),range(2),range(2),range(2)):
        a=(s-c-(i*k if rich else 0))%m
        b=(s-c-((2+j)*k if rich else k*(1+j if m==4 else 1)))%m
        w=(s+(i^k)+2*(j^k))%4 if m==4 else (i^k^s,j^k)
        row=(s,(a,i),(b,j),(c,k),w)
        p=F(1,m*m*8)
        if weighted:
            for bit,weight in [(0,F(1,3)),(1,F(2,3))]:
                law[s,((a,i),bit),(b,j),(c,k),(w,bit)]=p*weight
        else:law[row]=p
    return law


def accepts(check,law):
    try:check(law);return True
    except (AssertionError,ValueError):return False


def main():
    controls={}
    for name,law in [('binary',make(2)),('old_quaternary',make(4)),
                     ('alternative_quaternary',make(4,True)),
                     ('nonuniform_control',make(4,True,True))]:
        assert direct(law)
        controls[name]=normal_form(law)
    old=make(4)
    mutations=[]
    for mode in ['constant_W','secret_in_W','perturbed_probability']:
        bad=defaultdict(F)
        if mode=='perturbed_probability':
            bad.update(old)
            same_secret=[row for row in old if row[0]==0]
            bad[same_secret[0]]+=F(1,10000);bad[same_secret[1]]-=F(1,10000)
        else:
            for row,p in old.items():
                w=0 if mode=='constant_W' else (row[4],row[0])
                bad[row[:4]+(w,)]+=p
        assert not accepts(direct,bad) and not accepts(normal_form,bad)
        mutations.append(mode)
    out=dict(verified=True,controls=controls,independently_rejected_mutations=mutations,
             scope='Exact finite local normal-form equivalence checked on actual controls; '
                   'no new scheme, entropy bound, or almost-entropic normal form asserted.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':main()
