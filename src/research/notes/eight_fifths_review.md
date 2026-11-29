# Independent adversarial review of the attained 8/5 construction

Reviewed 2026-10-19 by the literature/audit agent, independently of both construction agents and the repository's rank routines. No counterexample or algebraic gap was found in either the F101 or deterministic F17 matrices. This note changes no construction files.

The established outcome is an attained finite linear scheme with ratio 8/5 for the original cyclic access structure. Together with the independently reproduced general lower bound this gives

    3/2 <= c(5,7) <= 8/5.

The known six-person linear lower bound, explained below, also makes the **linear optimum exactly 8/5**. It does not make the unrestricted optimum exactly 8/5.

## Independent exact checks

The third checker implements Gaussian elimination with both row and column pivots, selecting pivots from the opposite end to the existing routines. It imports no repository modules, derives authorization directly from cyclic consecutiveness or nonadjacent graph pairs, and checks all 128 coalitions. A valid two-out-of-two scheme passes and a deliberately leaking singleton is detected.

| Matrix | Field | Secret | Independent randomness | Share coordinates | Leakage-zero coalitions | Leakage-five coalitions |
|---|---:|---:|---:|---:|---:|---:|
| `entropy_round2/graph_8_5_F101.json` | 101 | 5 | 13 | 8 each | 15 | 113 |
| `constructions/cyclic_5_7_8_5_F101.json` | 101 | 5 | 38 | 8 each | 113 | 15 |
| `constructions/graph_8_5_F17.json` | 17 | 5 | 13 | 8 each | 15 | 113 |
| `constructions/cyclic_5_7_8_5.json` | 17 | 5 | 38 | 8 each | 113 | 15 |

Every share has rank eight, and every singleton's randomness block has rank eight. Thus each share alphabet is exactly F^8, even after fixing the secret; this is an alphabet-ratio construction under the source definition, not only an entropy calculation. Uniform independent randomness gives identical unauthorized distributions for every fixed secret. Authorized leakage rank five gives exact linear reconstruction for every secret and randomness value.

The following hashes cover the canonical compact sorted-key JSON object containing only `field`, `secret_dim`, `random_dim`, `shares`, and `minimal_authorized`:

| Matrix | SHA256 |
|---|---|
| F101 graph | `31fe9c881924e3228c09536ec8466327a9ab11793315ac61a9ef0a3be92cf397` |
| F101 original | `393cd7cedfe9b4c5b711115c74efa806d3c0592625ddc7bfe9808cc6de47cd5b` |
| F17 graph | `a7b2fa227584d03e52ce13b3bd4ba0de5ee2eb7762593f7b32da6fa63b4ecb44` |
| F17 original | `251971eae0786c5c035e1257a6de8f874892779422cf54278df88e28301445a5` |

## Quotient and lift proof audit

Let the fourteen atoms be T_a={a,a+2,a+4} and E_a={a,a+3}, with labels modulo seven. In F^13 take atom generators e_0,...,e_12 and -(e_0+...+e_12). Their sum is zero and every thirteen are independent. A participant belongs to three triple atoms and two edge atoms. Its five-dimensional incident-atom span is Q_i, and its annihilator W_i has dimension eight.

Two adjacent participants have disjoint incident-atom lists; their Q spaces sum to dimension ten, W_i intersect W_j has dimension three, and W_i+W_j has dimension thirteen. Two nonadjacent participants share exactly two atoms, giving dimensions eight, five, and eleven respectively. These counts were independently checked for all 21 pairs.

For five potential vectors g_i^(k), the share row for w in W_i is

    (w.g_i^(1),...,w.g_i^(5) | w).

On an adjacent intersection, agreeing potentials make the full and random pair ranks both thirteen, so the pair is private. On a nonadjacent intersection, a rank-five difference map lets the two participants cancel randomness and obtain five independent secret forms. Its full and random pair ranks are then sixteen and eleven.

The F101 file's five potential vectors reproduce every stored share coefficient exactly. Adjacent pair ranks are 13/13 and nonadjacent pair ranks 16/11. Merely showing that each pair can separately have difference rank five would not prove simultaneous existence of five potentials satisfying every pair. The explicit verified matrix supplies that simultaneous existence certificate, so this possible proof gap does not affect the result. The random search used to select this fixed matrix adds no probabilistic qualification to its validity.

The graph has no unauthorized triples: a three-vertex subset of C7 contains a nonadjacent pair. Consequently its unauthorized sets are precisely the empty set, seven singletons, and seven adjacent pairs. The pair calculation already proves the graph scheme; checking all 128 coalitions independently confirms the monotonicity and indexing assumptions.

Linear duality is sufficient for the construction transfer. The independently checked original matrix additionally proves the original upper bound directly, without assuming any unrestricted duality theorem.

## Deterministic F17 component certificate

An equivalent description uses V={w in F^14: sum_a w_a=0}. Participant i uses W_i consisting of those vectors in V that vanish on its five incident atoms. For each atom a, remove its incident vertices from the seven-cycle and number the remaining connected components by increasing least vertex, starting at zero. Set

    gamma_(a,c) = c * (x_a,x_a^2,x_a^3,x_a^4,x_a^5),   x_a=a+1.

Participant i's secret map is sum_a w_a gamma_(a,c_a(i)). Both adjacent endpoints avoiding atom a lie in the same remaining component. Therefore the two secret maps agree on every adjacent W intersection, proving privacy there.

A nonadjacent pair has six common allowed atoms. On these atoms its intersection consists of vectors whose six coordinates sum to zero. Let D_a=(c_a(i)-c_a(j))*(x_a,...,x_a^5), order common allowed atoms increasingly, and use their last atom b as pivot. The difference map has rows D_a-D_b for the other five atoms. Its independently computed determinants over F17 are:

| Pair | det | Pair | det |
|---|---:|---|---:|
| 02 | 14 | 03 | 12 |
| 04 | 9 | 05 | 5 |
| 13 | 8 | 14 | 7 |
| 15 | 15 | 16 | 3 |
| 24 | 11 | 25 | 6 |
| 26 | 4 | 35 | 11 |
| 36 | 5 | 46 | 1 |

All are nonzero. The seven adjacent difference matrices vanish. Rebuilding the atom components and these maps independently reproduces every coefficient of `constructions/graph_8_5_F17.json` exactly. This certificate requires neither random selection nor a generic-field argument. The assertion that this particular node/component recipe works over other characteristics requires its own check; this review establishes F17 and the separately constructed F101 scheme only.

## Prior literature and novelty qualification

Herranz and Saez's paper, published 2025-05-24, explicitly records c(5,7)<=13/8 at the end of Section 4.3, repeats the odd-case 13/8 barrier in Sections 5.1 and 6, and gives the finite alphabet and vector-linear definitions in Section 2. Its Lemma 3 is a linear-duality statement. The present 8/5 construction strictly improves that paper's stated upper bound. [Primary article](https://link.springer.com/article/10.1007/s10623-025-01651-7).

The existing eight-fifths result for Gamma93 is a **six-participant** graph result. Farràs, Kaced, Martin and Padro, Section 5.2 and Table 3 of the journal manuscript (Section 4.2 and Table 3 in the conference version), give lambda(Gamma93)=8/5 while the general ratio remains between 3/2 and 8/5. Its absent pairs 13,14,25,26,36 form the path 4-1-3-6-2-5. Thus Gamma93 is complement(P6), an induced subgraph of complement(C7). Restriction supplies the prior lower bound lambda(complement(C7))>=8/5; linear duality transfers it to the original structure. Combined with the new attained upper bound this proves the exact linear optimum. This deduction must not be presented as a new unrestricted lower bound. [Primary journal manuscript](https://upcommons.upc.edu/bitstreams/ccb8d28d-d869-4333-8414-3b28c5fa2579/download), [primary conference manuscript](https://www.iacr.org/archive/eurocrypt2018/10822245/10822245.pdf).

Gharahi and Khazaei's six-person classification also distinguishes general sigma from linear lambda in Table 1. It is not a seven-person theorem. [Primary preprint](https://eprint.iacr.org/2017/1232.pdf). Hadian Dehkordi and Safi's seven-person paper addresses explicitly listed graphs with seven or eight edges in Section 3; complement(C7) has fourteen edges. Its introduction describes the earlier Song/Wang enumeration as covering six through ten edges. Thus that classification does not by its stated scope settle this graph. [Primary preprint](https://eprint.iacr.org/2016/928.pdf).

A bounded search through 2026-10-19 for the exact consecutive-access title, c(5,7), complement(C7), complement of a cycle, anticycle, seven-participant graphs, and eight-fifths secret sharing located no primary later source establishing this seven-person upper bound. The publisher page for Li/Song/Li's 2014 seven-person article was unavailable; its title and bibliographic reference were recovered through primary sources, but its full text was not independently inspected. Therefore the defensible novelty wording is **a verified improvement over the explicit 2025 bound; no earlier matching seven-person construction was found in this bounded search**. This is not an exhaustive novelty certificate.

## Standalone third checker

Run the following Python block from the repository root. It needs only the standard library and intentionally imports no project rank or access-structure routines. This is the actual independent checking algorithm used for the four matrices above.

```python
import hashlib
import itertools
import json
from pathlib import Path

def rank(rows, p):
    a = [[x % p for x in row] for row in rows]
    m, n, k = len(a), len(a[0]) if a else 0, 0
    while k < min(m, n):
        hit = next(((i, j) for j in range(n-1, k-1, -1)
                    for i in range(m-1, k-1, -1) if a[i][j]), None)
        if hit is None:
            break
        i, j = hit
        a[k], a[i] = a[i], a[k]
        for row in a:
            row[k], row[j] = row[j], row[k]
        inv = pow(a[k][k], -1, p)
        for i in range(k+1, m):
            t = a[i][k] * inv % p
            for j in range(k, n):
                a[i][j] = (a[i][j] - t*a[k][j]) % p
        k += 1
    return k

def leakage(rows, p, d):
    return rank(rows, p) - rank([row[d:] for row in rows], p)

# Valid 2-of-2 example, then a deliberately leaking singleton.
assert [leakage(a, 17, 1) for a in
        [[], [[0,1]], [[1,1]], [[0,1],[1,1]]]] == [0,0,0,1]
assert leakage([[1,0]], 17, 1) == 1

files = [
    ('entropy_round2/graph_8_5_F101.json', 'graph'),
    ('constructions/cyclic_5_7_8_5_F101.json', 'original'),
    ('constructions/graph_8_5_F17.json', 'graph'),
    ('constructions/cyclic_5_7_8_5.json', 'original'),
]
for filename, kind in files:
    s = json.loads(Path(filename).read_text())
    p, d, r = s['field'], s['secret_dim'], s['random_dim']
    shares, histogram, authorized = s['shares'], {}, []
    assert len(shares) == 7
    assert all(len(a) == 8 and rank(a,p) == 8 for a in shares)
    assert all(len(row) == d+r and
               all(type(x) == int and 0 <= x < p for x in row)
               for a in shares for row in a)
    for mask in range(128):
        chosen = {i for i in range(7) if mask >> i & 1}
        if kind == 'original':
            expected = any({(i+j)%7 for j in range(5)} <= chosen
                           for i in range(7))
        else:
            expected = any(i in chosen and j in chosen and
                           (j-i)%7 not in (1,6)
                           for i,j in itertools.combinations(range(7),2))
        rows = [row for i in chosen for row in shares[i]]
        value = leakage(rows, p, d)
        assert value == (d if expected else 0), (filename,mask,value)
        histogram[value] = histogram.get(value,0) + 1
        if expected:
            authorized.append(mask)
    minima = [b for b in authorized if not any(
              a != b and a & b == a for a in authorized)]
    assert set(minima) == set(s['minimal_authorized'])
    core = {k:s[k] for k in ('field','secret_dim','random_dim',
                             'shares','minimal_authorized')}
    digest = hashlib.sha256(json.dumps(
        core, sort_keys=True, separators=(',',':')).encode()).hexdigest()
    print(filename, histogram, digest)
```
