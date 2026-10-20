"""Exact finite-field stress test for the source leakage coefficient.

Independent stdlib row reduction. No construction verification module is used.
This certifies a sharp auxiliary estimate in actual known schemes, not L3.
"""
import json
from pathlib import Path


def basis(rows, p):
    out = {}
    for raw in rows:
        row = [x % p for x in raw]
        for col in sorted(out):
            a = row[col]
            row = [(x-a*y) % p for x, y in zip(row, out[col])]
        pivot = next((i for i, x in enumerate(row) if x), None)
        if pivot is not None:
            z = pow(row[pivot], -1, p)
            out[pivot] = [z*x % p for x in row]
    return out


def rank(rows, p):
    return len(basis(rows, p))


def nullspace(rows, p, n):
    b = basis(rows, p)
    ans = []
    for free in range(n):
        if free in b:
            continue
        row = [0]*n
        row[free] = 1
        for col in sorted(b, reverse=True):
            row[col] = -sum(x*y for x, y in zip(b[col], row)) % p
        assert all(sum(x*y for x, y in zip(row, r)) % p == 0 for r in rows)
        ans.append(row)
    return ans


def intersection(a, b, p, n):
    return nullspace(nullspace(a, p, n)+nullspace(b, p, n), p, n)


def extra_rows(rows, base, p):
    result = []
    for row in rows:
        if rank(base+result+[row], p) > rank(base+result, p):
            result.append(row)
    return result


def check(path):
    scheme = json.loads(path.read_text())
    p = scheme['field']
    n = scheme['secret_dim']+scheme['random_dim']
    shares = scheme['shares']
    sec = [[int(i == j) for j in range(n)] for i in range(5)]
    answer = []
    for shift in range(7):
        for direction in (-1, 1):
            vertex = lambda j: (shift+direction*j) % 7
            e = [r for j in (1, 2, 4) for r in shares[vertex(j)]]
            u, v, t, w = [shares[vertex(j)] for j in (0, 5, 3, 6)]
            labels = [sec, u, v, t, w]
            def h(mask):
                rr = [r for i, block in enumerate(labels) if mask >> i & 1 for r in block]
                return rank(e+rr, p)-rank(e, p)
            def info(a, b, c=0):
                return h(a|c)+h(b|c)-h(c)-h(a|b|c)
            S, U, V, T, W = [1 << i for i in range(5)]
            assert [h(i) for i in (S,U,V,T,W)] == [5,8,8,8,7]
            for pair in (U|V, U|W, V|W, T|W):
                assert info(S, pair) == 0
                assert h(pair|S) == h(31) == 19
            for auth in (U|T, V|T, U|V|W):
                assert h(auth|S) == h(auth)
            assert info(U,T) == info(V,T) == info(U,V,S|T) == 0
            ku = extra_rows(intersection(e+u, e+w, p, n), e, p)
            kv = extra_rows(intersection(e+v, e+w, p, n), e, p)
            assert len(ku) == len(kv) == 1
            k = ku+kv
            def hk(mask):
                rr = [r for i, block in enumerate(labels) if mask >> i & 1 for r in block]
                return rank(e+rr+k, p)-rank(e, p)
            assert hk(0) == 2
            assert hk(U)-h(U) == hk(V)-h(V) == 1
            assert hk(U|V) == h(U|V)
            assert hk(W) == h(W)
            leakage = hk(0)+h(W)-hk(W)
            assert leakage == 2
            def entropy(mask):
                return hk(mask & 31) if mask & 32 else h(mask)
            def mi(a,b,c=0):
                return entropy(a|c)+entropy(b|c)-entropy(c)-entropy(a|b|c)
            K = 32
            defects = [mi(U,T,K),mi(K,S,U|T),mi(K,S|T,V),
                       mi(U,V,K|S|T),entropy(K|U|V|S|T)-entropy(U|V|S|T),
                       mi(K,T,W),mi(S,W,K|T),entropy(K|S|T|W)-entropy(S|T|W)]
            assert defects == [0]*8
            # First-copy and stationary later-copy recurrence on the support labels.
            for mask in (0,U,V,U|V):
                assert hk(mask) == h(mask|W)-h(S)
                assert hk(mask) == hk(mask|W)-h(S)
            L = info(U,W,V)+info(V,W,U)
            delta = info(U,V)-info(U,V,W)
            assert L == 2 and delta == 0
            answer.append(dict(shift=shift,direction=direction,K_rows=k,
                H_K=2,e_U=1,e_V=1,I_K_W=2,L=L,Delta=delta,
                conditional_common_UW_dimension=1,conditional_common_VW_dimension=1,
                eight_term_leakage_defects=defects,
                source_recurrences_verified=True,all_local_premises_verified=True))
    return dict(field=p,contexts=answer)


def main():
    root = Path(__file__).resolve().parents[2]
    controls = [check(root/'constructions'/f) for f in
                ('cyclic_5_7_8_5.json','cyclic_5_7_8_5_F101.json')]
    result = dict(verified=True,scope='Sharp leakage coefficient in actual stationary source chains; '
                  'does not prove or disprove L3 or improve the unrestricted bound.',controls=controls)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(verified=True,fields=[r['field'] for r in controls],
                         contexts_per_field=14,H_K=2,e_U=1,e_V=1,I_K_W=2,
                         stationary_source_recurrences=True,Delta=0,L=2),indent=2))


if __name__ == '__main__':
    main()
