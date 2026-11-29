"""Bounded exact tensor search for coupled compression of vectorized baselines.

Two participants lose one row each; one source constraint is imposed. Bilinear
quotient/local evaluations are linearized by allowing several baseline copies.
Only the stated sufficient family and finitely many samples are searched.
"""
import argparse
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import json
import random
import sys
import time
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from linalg import rref, nullspace
from verify_scheme import rank

P, WIDTH = 23, 29


def basis(rows, width=WIDTH):
    a, pivots = rref(rows, P, width)
    return a[:len(pivots)]


def intersection(a, b):
    return basis(nullspace(nullspace(a, P, WIDTH) + nullspace(b, P, WIDTH), P, WIDTH))


def contained(a, b):
    return rank(a + b, P) == rank(b, P)


def coordinates(rows, target):
    n = len(rows)
    eq = [[rows[j][i] for j in range(n)] + [target[i]] for i in range(len(target))]
    a, pivots = rref(eq, P, n + 1)
    assert n not in pivots
    out = [0] * n
    for i, pivot in enumerate(pivots): out[pivot] = a[i][-1]
    return out


def combination(weights, rows, width):
    return [sum(a * row[j] for a, row in zip(weights, rows)) % P for j in range(width)]


def dot(a, b): return sum(x * y for x, y in zip(a, b)) % P


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--seconds', type=float, default=180)
    parser.add_argument('--samples', type=int, default=30)
    parser.add_argument('--seed', type=int, default=20261019)
    args = parser.parse_args(); rng = random.Random(args.seed); started = time.monotonic()
    original = json.loads((ROOT / 'graph/baseline_graph_13_8.json').read_text())
    u = original['shares']; secret = [[int(i == j) for i in range(WIDTH)] for j in range(8)]
    W = [basis(u[i] + u[(i + 1) % 7]) for i in range(7)]
    E = {tuple(sorted((i, (i + 3) % 7))): basis(u[i] + u[(i + 3) % 7]) for i in range(7)}
    result = dict(description=__doc__, field=P, seed=args.seed, samples_per_pattern=args.samples,
                  patterns=[], candidates_checked=0, success=False, failures={})
    def save():
        result['seconds'] = time.monotonic() - started
        Path(__file__).with_name('tensor_compression_results.json').write_text(json.dumps(result, indent=2) + '\n')
    def make_candidate(C, F, tensor, D):
        cb, fb = len(C), len(F); T = [tensor[a * fb:(a + 1) * fb] for a in range(cb)]
        B = basis(T, fb); m = len(B)
        if not m: return None
        coefs = [coordinates(B, row) for row in T]
        ks = [combination([coefs[a][ell] for a in range(cb)], C, WIDTH) for ell in range(m)]
        fs = [combination(row, F, 26) for row in B]
        d, width = 8 * m, WIDTH * m
        def expand(row, ell):
            out = [0] * width
            for j, value in enumerate(row):
                out[ell * 8 + j if j < 8 else d + ell * 21 + j - 8] = value
            return out
        k = [sum(x) % P for x in zip(*(expand(row, ell) for ell, row in enumerate(ks)))]
        pivot = next((j for j in range(d, width) if k[j]), None)
        assert pivot is not None
        factor = pow(k[pivot], -1, P)
        shares = []
        for i in range(7):
            rows = [expand(row, ell) for ell in range(m) for row in u[i]]
            if i in D:
                position = D.index(i)
                functional = [value for f in fs for value in f[position * 13:(position + 1) * 13]]
                if not any(functional): return None
                rows = [combination(coeff, rows, width) for coeff in nullspace([functional], P, 13 * m)]
            shares.append([[(row[j] - row[pivot] * factor * k[j]) % P
                            for j in range(width) if j != pivot] for row in rows])
        return dict(name=f'Coupled tensor compression m={m}, participants={D}', field=P,
                    secret_dim=d, random_dim=21 * m - 1, shares=shares,
                    minimal_authorized=original['minimal_authorized'],
                    metadata=dict(copies=m, compressed_participants=D, source_direction=k,
                                  local_functionals=fs, source_tensor_basis=C, local_tensor_basis=F, tensor=T))
    for D in [(0, 2), (0, 3)]:
        untouched = [i for i in range(7) if i not in D and (i + 1) % 7 not in D]
        T = nullspace([v for i in untouched for v in nullspace(W[i], P, WIDTH)], P, WIDTH)
        relevant = [W[i] for i in range(7) if i not in untouched]
        relevant += [rows for edge, rows in E.items() if any(i in D for i in edge)]
        subspaces = {tuple(map(tuple, basis(T)))}
        for rows in relevant:
            subspaces |= {tuple(map(tuple, intersection([list(v) for v in C], rows))) for C in list(subspaces)}
        for key in sorted(subspaces, key=lambda x: (-len(x), x)):
            if time.monotonic() - started >= args.seconds: save(); return
            C = [list(v) for v in key]
            if not C: continue
            equations = []; required = []; required_labels = []; equalities = []
            # Required linear annihilations of the local hyperplane functionals.
            for position, i in enumerate(D):
                for j in ((i - 1) % 7, (i + 1) % 7):
                    wi = i if j == (i + 1) % 7 else j
                    if not contained(C, W[wi]):
                        for row in intersection(u[i], u[j]):
                            local = coordinates(u[i], row)
                            equations.append(([0] * (13 * position)) + local + ([0] * (13 * (1 - position))))
                for j in ((i - 3) % 7, (i + 3) % 7):
                    edge = tuple(sorted((i, j)))
                    if not contained(C, E[edge]):
                        for s in secret:
                            local = coordinates(u[i] + u[j], s)[:13]
                            equations.append(([0] * (13 * position)) + local + ([0] * (13 * (1 - position))))
            both_edge = tuple(sorted(D))
            if both_edge in E and contained(C, E[both_edge]):
                for s in secret:
                    co = coordinates(u[D[0]] + u[D[1]], s)
                    equations.append(co[:13] + [-v % P for v in co[13:]])
            F = nullspace(equations, P, 26)
            info = dict(compressed_participants=D, source_dimension=len(C), local_dimension=len(F), samples=0)
            result['patterns'].append(info)
            if not F: continue
            def bilinear(position, projections):
                return [dot(F[b][position * 13:(position + 1) * 13], projections[a])
                        for a in range(len(C)) for b in range(len(F))]
            for position, i in enumerate(D):
                for j in ((i - 1) % 7, (i + 1) % 7):
                    wi = i if j == (i + 1) % 7 else j
                    if not contained(C, W[wi]):
                        proj = [coordinates(secret + u[i] + u[j], k)[8:21] for k in C]
                        required.append(bilinear(position, proj))
                        required_labels.append(f'privacy{i},{j}')
                for j in ((i - 3) % 7, (i + 3) % 7):
                    edge = tuple(sorted((i, j)))
                    if contained(C, E[edge]):
                        # Compensation is unnecessary if every allowed local
                        # functional already annihilates the secret projections.
                        secret_proj = [coordinates(u[i] + u[j], s)[:13] for s in secret]
                        if all(dot(f[position * 13:(position + 1) * 13], s) == 0 for f in F for s in secret_proj):
                            continue
                        proj = [coordinates(u[i] + u[j], k)[:13] for k in C]
                        required.append(bilinear(position, proj))
                        required_labels.append(f'reconstruction{i},{j}')
            if both_edge in E and contained(C, E[both_edge]):
                proj0 = [coordinates(u[D[0]] + u[D[1]], k)[:13] for k in C]
                proj1 = [coordinates(u[D[0]] + u[D[1]], k)[13:] for k in C]
                equalities.append([(a - b) % P for a, b in zip(bilinear(0, proj0), bilinear(1, proj1))])
            tensor_space = nullspace(equalities, P, len(C) * len(F))
            info['tensor_dimension'] = len(tensor_space)
            blocked = [label for label, condition in zip(required_labels, required)
                       if all(dot(condition, row) == 0 for row in tensor_space)]
            if blocked:
                info['blocked_required_evaluation'] = True
                info['blocked_labels'] = blocked
                continue
            for sample in range(args.samples):
                if time.monotonic() - started >= args.seconds: save(); return
                tensor = combination([rng.randrange(P) for _ in tensor_space], tensor_space, len(C) * len(F))
                if any(dot(condition, tensor) == 0 for condition in required): continue
                candidate = make_candidate(C, F, tensor, D)
                if candidate is None: continue
                info['samples'] += 1; result['candidates_checked'] += 1
                failure = None; d = candidate['secret_dim']
                for i, j in combinations(range(7), 2):
                    rows = candidate['shares'][i] + candidate['shares'][j]
                    leakage = rank(rows, P) - rank([row[d:] for row in rows], P)
                    expected = 0 if j - i in (1, 6) else d
                    if leakage != expected:
                        failure = f'{i},{j}: {leakage}/{expected}'; break
                if failure is None:
                    path = Path(__file__).with_name('tensor_compression_candidate.json')
                    path.write_text(json.dumps(candidate, indent=2) + '\n')
                    total = sum(rank(rows, P) for rows in candidate['shares'])
                    result['success'] = True; result['ratio_after_cyclic_average'] = str(Fraction(total, 7 * d))
                    save(); print(f'SUCCESS candidate: {result["ratio_after_cyclic_average"]}, {path}', flush=True); return
                result['failures'][failure] = result['failures'].get(failure, 0) + 1
            save()
            print(f'D={D}, dimC={len(C)}, dimF={len(F)}, candidates={result["candidates_checked"]}', flush=True)
    save(); print(f'No candidate in {result["candidates_checked"]} exact pair checks, {len(result["patterns"])}patterns', flush=True)


if __name__ == '__main__': main()
