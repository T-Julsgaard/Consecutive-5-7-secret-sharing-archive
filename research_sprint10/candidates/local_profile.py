"""Extract the exact conditional four-share/secret endpoint profile.

This constructs a polymatroid profile, not an actual distribution.
Only the original saved endpoint fractions and cyclic access rule are used.
"""
from fractions import Fraction as F
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
E = 22
ORIGINAL = [1, 32, 8, 64, 128]  # U=X0, V=X5, T=X3, W=X6, S


def canonical(mask):
    return min(sum(1 << ((s + d*i) % 7) for i in range(7) if mask >> i & 1)
               for s in range(7) for d in [-1, 1])


def authorized(mask):
    return any(mask & (127 ^ ((1 << i) | (1 << ((i+1) % 7))))
               == (127 ^ ((1 << i) | (1 << ((i+1) % 7)))) for i in range(7))


def build():
    face = json.loads((ROOT/'research_sprint2/theory/original_face.json').read_text())['profile']
    def h(mask):
        p = mask & 127
        return (F(face[str(canonical(p))]) if p else F(0)) + (F(1) if mask & 128 and not authorized(p) else F(0))
    out = {}
    for mask in range(32):
        original = E
        for i, val in enumerate(ORIGINAL):
            if mask >> i & 1:
                original |= val
        out[mask] = h(original)-h(E)
    return out


def info(h, a, b, c=0):
    return h[a|c]+h[b|c]-h[c]-h[a|b|c]


def main():
    h = build()
    u,v,t,w,s = 1,2,4,8,16
    assert [h[a]*33 for a in [u,v,t,w,s]] == [50,50,50,42,33]
    assert info(h,u,v,t|s) == 0
    assert info(h,u,t) == info(h,v,t) == 0
    assert info(h,u,v,t) == 1
    assert info(h,s,u|v) == info(h,s,u|w) == info(h,s,v|w) == info(h,s,t|w) == 0
    assert all(h[a|s] == h[a] for a in [u|t,v|t,u|v|w])
    assert all(h[a|s] == h[31] for a in [u|v,u|w,v|w,t|w])
    D=info(h,w,u,v)+info(h,w,v,u)
    J=info(h,u,v)
    r=info(h,w,u|v)
    assert (D,J,r)==(F(2,33),F(16,33),F(9,33))
    result = dict(verified=True,variables=['U=X0','V=X5','T=X3','W=X6','S'],
        conditioning='E=(X1,X2,X4); values are average conditional entropies',
        profile={str(k):str(v) for k,v in h.items()},
        conditional_markov='I(U;V|S,T,E)=0',
        D=str(D),J=str(J),r=str(r),
        capocelli_pair_slack=str(h[t|u]-3*h[s]),
        scope='Forced conditional entropy profile only; no entropic realization established.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
