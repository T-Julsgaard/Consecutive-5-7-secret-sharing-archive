"""Exact all-parameter Csirmaz Theorem 11 screen on a declared finite pool.

The six substituted groups may overlap. No copy equations are conditioned.
All integer k>=1 are minimized exactly, not truncated to a finite sample.
This is a fixed-profile screen, not an endpoint infeasibility certificate.
"""
from pathlib import Path
from fractions import Fraction as Q
from math import lcm,isqrt
import argparse,json,time


def rotate(t,s):
    return (t&128)|sum(1<<((i+s)%7) for i in range(7) if t>>i&1)


def screen(path,seconds=30):
    start=time.monotonic()
    data=json.loads(Path(path).read_text())
    m,n=data['copies']
    h={(t,k,l):Q(v) for t,k,l,v in data['profile']}
    den=lcm(*(v.denominator for v in h.values()))
    h={key:int(v*den) for key,v in h.items()}
    literal=[h[t&255,((t>>8)&((1<<m)-1)).bit_count(),(t>>(8+m)).bit_count()]
             for t in range(1<<(8+m+n))]
    vs=((1<<m)-1)<<8;ws=((1<<n)-1)<<(8+m)
    pool=sorted(set([1<<i for i in range(8)]+[vs,ws,vs|ws]+
                    [rotate(t,s) for t in (22,23,54,86,55) for s in (0,3)]+
                    [127^((1<<i)|(1<<j)) for i in range(7) for j in range(i+1,7) if (j-i)%7 not in (1,6)]))
    conditioners=[0,128,22,rotate(22,3)]+[((1<<k)-1)<<8 for k in range(1,m)]+[((1<<l)-1)<<(8+m) for l in range(1,n)]
    rows=0;cases=0;negative=[];minimum=None;best=None
    for z in conditioners:
        groups=sorted(set(p&~z for p in pool))
        hz=literal[z]
        hs=[literal[p|z]-hz for p in groups]
        pair=[[literal[a|b|z]-hz for b in groups] for a in groups]
        mutual=[[hs[i]+hs[j]-pair[i][j] for j in range(len(groups))] for i in range(len(groups))]
        for xi,x in enumerate(groups):
            for yi in range(xi,len(groups)):
                y=groups[yi];j=mutual[xi][yi];xy=pair[xi][yi]
                triple=[literal[x|y|a|z]-hz for a in groups]
                cond=[pair[xi][ai]+pair[yi][ai]-hs[ai]-triple[ai] for ai in range(len(groups))]
                defects=[2*xy+pair[yi][ai]+pair[xi][ai]-hs[xi]-hs[yi]-2*triple[ai] for ai in range(len(groups))]
                assert j>=0 and min(defects)>=0
                ing=[[cond[ai]+cond[bi]+mutual[ai][bi]-j for bi in range(len(groups))] for ai in range(len(groups))]
                cd=min((ing[ci][di],ci,di) for ci in range(len(groups)) for di in range(ci,len(groups)))
                for ai,a in enumerate(groups):
                    d=defects[ai]
                    for bi,b in enumerate(groups):
                        base=ing[ai][bi]+defects[bi]+cd[0]
                        if d==0:
                            if base<0:ks=[j//(-base)+1]
                            else:ks=[1] # Minimum infimum is base, reached as k->infinity.
                        else:
                            q=isqrt(j//d);ks=set((max(1,q),max(1,q+1)))
                        for k in ks:
                            num=k*base+j+k*(k-1)*d
                            rows+=1
                            if minimum is None or num*minimum[1]<minimum[0]*k:
                                minimum=(num,k)
                                best=dict(conditioner=z,groups=[x,y,a,b,groups[cd[1]],groups[cd[2]]],k=k,
                                          slack=str(Q(num,k*den)),D_a=str(Q(d,den)),I_xy=str(Q(j,den)))
                            if num<0 and len(negative)<20:
                                negative.append(dict(conditioner=z,groups=[x,y,a,b,groups[cd[1]],groups[cd[2]]],k=k,slack=str(Q(num,k*den))))
                        cases+=1
                if time.monotonic()-start>seconds:
                    out=dict(complete=False,reason='explicit time cap',seconds=time.monotonic()-start,pool=pool,
                             conditioners_completed_through=z,cases=cases,exact_parameter_tests=rows,best=best,violated_substitutions=negative)
                    return out
    return dict(complete=True,source=str(path),source_theorem='Csirmaz arXiv:2607.16773v1 Theorem 11',
                pool=pool,conditioners=conditioners,cases=cases,exact_parameter_tests=rows,
                all_integer_k=True,minimum_of_tested_finite_rows=best,violated_substitutions=negative,
                common_denominator=str(den),seconds=time.monotonic()-start,
                scope='All x,y,a,b,c,d from explicit pool after conditioning; c,d minimized independently; all integer k>=1 tested by exact convex minimum. No claim outside pool.')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('profile');p.add_argument('--seconds',type=float,default=30)
    a=p.parse_args();out=screen(a.profile,a.seconds)
    dest=Path(__file__).with_name('six_variable_sum_result.json');dest.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k not in ('pool','conditioners')},indent=2))
