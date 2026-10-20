"""Independent finite component counterexample and exact transfer identities."""
from itertools import product
from collections import Counter,defaultdict
from pathlib import Path
from fractions import Fraction
import json


def linear(*terms):
    out={}
    for weight,row in terms:
        for variables,c in row.items():
            if variables:out[variables]=out.get(variables,0)+weight*c
    return {variables:c for variables,c in out.items() if c}


def coefficient_audit():
    def H(a,c=''):
        return linear((1,{frozenset(a+c):1}),(-1,{frozenset(c):1}))
    def I(a,b,c=''):
        return linear((1,H(a,c)),(1,H(b,c)),(-1,H(a+b,c)))
    L=lambda c:linear((1,I('U','W','V'+c)),(1,I('V','W','U'+c)))
    D=lambda c:linear((1,I('U','V',c)),(-1,I('U','V','W'+c)))
    e=linear((1,H('Z','U')),(1,H('Z','V')))
    # Formal identities, retaining the three determinism defects.
    left=linear((1,L('Z')),(-1,L('')),(1,e))
    right=linear((2,H('Z','UV')),(1,H('Z','UW')),(1,H('Z','VW')),
                 (-2,H('Z','UVW')))
    assert left==right
    left=linear((1,D('Z')),(-1,D('')),(1,I('Z','W')),(-1,e))
    right=linear((-1,H('Z','UV')),(-1,H('Z','UW')),(-1,H('Z','VW')),
                 (1,H('Z','UVW')))
    assert left==right
    # General robust defect transfer: G_Z <= G + H(Z|U)+H(Z|V), when
    # Z is a deterministic TW function. The first two differences have
    # exact nonnegative slack decompositions valid without functional Z.
    first=linear((1,I('U','T')),(1,H('Z','U')),(-1,I('U','T','Z')))
    assert first==linear((1,I('Z','T')),(1,H('Z','UT')))
    second=linear((1,I('U','V','ST')),(1,H('Z','V')),(-1,I('U','V','STZ')))
    assert second==linear((1,I('Z','ST','V')),(1,I('U','Z','ST')),
                         (1,H('Z','UVST')))
    # I(S;W|TZ)=I(S;W|T)-I(S;Z|T)+I(S;Z|TW).
    assert linear((1,I('S','W','TZ')),(-1,I('S','W','T')),
                  (1,I('S','Z','T')),(-1,I('S','Z','TW')))=={}
    g=linear((1,I('U','T')),(1,I('U','V','ST')),(1,I('S','W','T')))
    eight=[I('U','T','Z'),I('Z','S','UT'),I('Z','ST','V'),
           I('U','V','ZST'),H('Z','UVST'),I('Z','T','W'),
           I('S','W','ZT'),H('Z','STW')]
    assert linear((1,e),(1,g),(-1,I('Z','W')))==linear(*((1,row) for row in eight))
    # Full symmetric component-defect identity, retaining original CI and
    # functional/secret-privacy defects before imposing the exact premises.
    d=linear((1,I('U','T','Z')),(1,I('V','T','Z')),(1,I('U','V','STZ')))
    original=linear((1,I('U','T')),(1,I('V','T')),(1,I('U','V','ST')))
    residual=linear((1,d),(1,I('Z','T')),(-1,e),(1,H('Z')))
    certificate=linear((1,original),(1,I('S','Z','T')),(-1,H('Z','UVST')),
                       (-1,I('S','Z','UT')),(-1,I('S','Z','VT')))
    assert residual==certificate

    # Scalar coefficient certificate for the full weighted reduction.
    symbol=lambda name:{frozenset((name,)):1}
    hz,dd,j,orig,ew,lz,deltaz=[symbol(name) for name in
                            ('HZ','d','j','D','eW','Lz','Deltaz')]
    original_l=linear((1,lz),(1,hz),(1,dd),(1,j),(-1,orig))
    original_delta=linear((1,deltaz),(-1,dd),(-1,j),(1,orig),(-1,ew))
    # The identity is affine in a, so 0 and 1 suffice algebraically;
    # include exact rational and a=3 target controls as well.
    for a in (Fraction(0),Fraction(1),Fraction(1,3),Fraction(3)):
        full_gap=linear((a,original_l),(2*a+1,orig),(-1,original_delta))
        component_gap=linear((a,lz),(2*a+1,dd),(-1,deltaz))
        positive_correction=linear((a,hz),(-a,dd),(-a,j),(a,orig),
                                   (2*a+1,j),(1,ew))
        assert full_gap==linear((1,component_gap),(1,positive_correction))


def main():
    coefficient_audit()
    rows=[]
    for s,c,k,i,j in product(range(2),repeat=5):
        rows.append((s,(s^c,i),(s^c^k,j),(c,k),(i^j,s^k^i),i^j))
    assert len(set(rows))==32
    def marginal(coordinates):
        return Counter(tuple(row[i] for i in coordinates) for row in rows)
    def independent(a,b,c=()):
        ma,mb,mc=(marginal(x) for x in (a,b,c))
        ac,bc,abc=(marginal(x) for x in (a+c,b+c,a+b+c))
        for av,bv,cv in product(ma,mb,mc):
            assert abc[av+bv+cv]*mc[cv]==ac[av+cv]*bc[bv+cv]
    def determines(given,target):
        seen={}
        for row in rows:
            key=tuple(row[i] for i in given);value=tuple(row[i] for i in target)
            assert key not in seen or seen[key]==value
            seen[key]=value
    for mask in range(16):
        coordinates=tuple(i+1 for i in range(4) if mask>>i&1)
        if mask&5==5 or mask&6==6 or mask&11==11:
            determines(coordinates,(0,))
        else:independent((0,),coordinates)
    private=((1,2),(1,4),(2,4),(3,4))
    for pair in private:determines((0,)+pair,(0,1,2,3,4))
    independent((1,),(3,));independent((2,),(3,));independent((1,),(2,),(0,3))
    # Build actual graph components from all four private-pair fibers.
    graph=[set() for row in rows]
    for pair in private:
        fibers=defaultdict(list)
        for index,row in enumerate(rows):fibers[tuple(row[i] for i in pair)].append(index)
        for fiber in fibers.values():
            for index in fiber:graph[index].update(fiber)
    unseen=set(range(32));components=[]
    while unseen:
        todo=[next(iter(unseen))];component=set()
        while todo:
            index=todo.pop()
            if index not in component:
                component.add(index);unseen.discard(index);todo.extend(graph[index]-component)
        components.append(component)
    assert sorted(map(len,components))==[16,16]
    assert all(len({rows[i][5] for i in component})==1 for component in components)
    def h(mask):
        table=marginal(tuple(i for i in range(6) if mask>>i&1))
        assert len(set(table.values()))==1
        n=len(table);assert n&(n-1)==0
        return n.bit_length()-1
    def info(a,b,c=0):return h(a|c)+h(b|c)-h(c)-h(a|b|c)
    S,U,V,T,W,Z=(1<<i for i in range(6))
    defects=dict(UT=info(U,T),VT=info(V,T),UV_given_ST=info(U,V,S|T))
    after=dict(UT=info(U,T,Z),VT=info(V,T,Z),UV_given_ST=info(U,V,S|T|Z))
    assert defects==dict(UT=0,VT=0,UV_given_ST=0)
    assert after==dict(UT=0,VT=0,UV_given_ST=1)
    L=info(U,W,V)+info(V,W,U);Lz=info(U,W,V|Z)+info(V,W,U|Z)
    delta=info(U,V)-info(U,V,W);deltaz=info(U,V,Z)-info(U,V,W|Z)
    e=h(Z|U)-h(U)+h(Z|V)-h(V);ell=info(Z,W)
    assert (L,Lz,delta,deltaz,e,ell)==(2,0,-1,0,2,1)
    symmetric_defect=info(U,T,Z)+info(V,T,Z)+info(U,V,S|T|Z)
    assert e-h(Z)==symmetric_defect+info(Z,T)
    assert delta==deltaz-symmetric_defect-info(Z,T)-(h(Z|W)-h(W))
    assert L==Lz+h(Z)+symmetric_defect+info(Z,T)
    assert symmetric_defect+info(Z,T)<=h(Z)
    result=dict(verified=True,actual_rows=32,private_component_sizes=[16,16],
        label='Z=i xor j',all_original_local_premises=True,
        original_defects_bits=defects,component_conditioned_defects_bits=after,
        L=L,L_conditioned=Lz,Delta=delta,Delta_conditioned=deltaz,e=e,leakage=ell,
        identities_checked=8,
        conclusion='Private-component conditioning can destroy UV conditional independence given ST.',
        corrected_reduction='A component inequality Delta<=3L+cG with 0<=c<=3 would still transfer globally under the exact premises, using leakage<=e and G_conditioned<=e.',
        stronger_symmetric_reduction='A component inequality Delta<=3L+7*[I(U;T)+I(V;T)+I(U;V|ST)] would suffice under original exact premises; coefficient4 also suffices.',
        weighted_robust_equivalence='For any a>=0, Delta<=aL+(2a+1)D holds for every weighted exact-completion local law iff it holds for every uniform connected such law.',
        closure_caveat='Closure of the exact-completion class is covered; arbitrary approaching schemes with merely vanishing normalized completion defects are not automatically covered.',
        limitation='The proposed component inequality is NOT proved; no improvement of unrestricted bounds.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
