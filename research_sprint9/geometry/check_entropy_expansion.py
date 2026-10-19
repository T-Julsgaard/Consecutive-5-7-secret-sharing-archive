"""Exact private-kernel decomposition for the verified F17 scheme.

No construction-side linear algebra is imported.  The entropy theorem is
proved in notes/sprint9_mixing_geometry.md.  The script certifies its
linear-algebra hypothesis, and checks its tensorization step on every
binary function of three independent fair bits using integer arithmetic.
This is an expansion control at 8/5, not a 50/33 endpoint realization.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
import json


def echelon(rows, p, width):
    a = [[int(x) % p for x in row] for row in rows]
    assert all(len(row) == width for row in a)
    pivots = []
    r = 0
    for col in range(width):
        pivot = next((j for j in range(r, len(a)) if a[j][col]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        factor = pow(a[r][col], -1, p)
        a[r] = [factor * x % p for x in a[r]]
        for j in range(len(a)):
            if j != r and a[j][col]:
                f = a[j][col]
                a[j] = [(x - f * y) % p for x, y in zip(a[j], a[r])]
        pivots.append(col)
        r += 1
        if r == len(a):
            break
    return a[:r], pivots


def kernel(rows, p, width):
    a, pivots = echelon(rows, p, width)
    free = [i for i in range(width) if i not in pivots]
    answer = []
    for j in free:
        v = [0] * width
        v[j] = 1
        for row, i in zip(a, pivots):
            v[i] = -row[j] % p
        assert all(sum(x * y for x, y in zip(row, v)) % p == 0
                   for row in rows)
        answer.append(v)
    return answer


def rank(rows, p, width):
    return len(echelon(rows, p, width)[0])


def grouped_decomposition(kernels, p, width):
    """Greedy complements, selected only to give a small explicit witness."""
    selected = []
    basis = []
    remaining = list(kernels)
    while len(basis) < width:
        gains = [(rank(basis + kernels[u], p, width) - len(basis), u)
                 for u in remaining]
        gain, chosen = max(gains)
        assert gain > 0, 'Private kernels do not span the entire source'
        addition = []
        for vector in kernels[chosen]:
            if rank(basis + addition + [vector], p, width) > len(basis + addition):
                addition.append(vector)
        assert len(addition) == gain
        basis.extend(addition)
        selected.append({'private_mask': chosen,
                         'omitted_pair': [i for i in range(7) if not (chosen >> i) & 1],
                         'dimension': len(addition), 'basis': addition})
        remaining.remove(chosen)
    assert len(basis) == width and rank(basis, p, width) == width
    return selected


def boolean_tensorization_control():
    points = list(product((0, 1), repeat=3))
    n = len(points)
    checked = 0
    for table in product((0, 1), repeat=n):
        counts = Counter(table)
        mixed = 0
        for j in range(3):
            fibers = {}
            for x, z in zip(points, table):
                fibers.setdefault(x[:j] + x[j+1:], []).append(z)
            mixed += sum(len(set(values)) == 2 for values in fibers.values())
        # H(Z)<=sum_j H(Z | all source coordinates except j).
        # Multiply by n and exponentiate base2 to avoid every logarithm.
        right_product = 2 ** (2 * mixed)
        for count in counts.values():
            right_product *= count ** count
        assert n ** n <= right_product
        checked += 1
    return checked


def main():
    root = Path(__file__).resolve().parents[2]
    source = root / 'constructions' / 'cyclic_5_7_8_5.json'
    scheme = json.loads(source.read_text(encoding='utf-8'))
    p = scheme['field']
    width = scheme['secret_dim'] + scheme['random_dim']
    assert p == 17 and width == 43
    blocks = scheme['shares']
    full_rows = sum(blocks, [])
    assert rank(full_rows, p, width) == width
    private = []
    authorized = []
    for i, j in combinations(range(7), 2):
        mask = 127 ^ (1 << i) ^ (1 << j)
        (authorized if ((i-j) % 7 in (1, 6)) else private).append(mask)
    kernels = {}
    for mask in private:
        rows = [row for i in range(7) if mask >> i & 1 for row in blocks[i]]
        assert rank(rows, p, width) == 38
        kernels[mask] = kernel(rows, p, width)
        assert len(kernels[mask]) == 5
        # S and the private tuple determine the entire source vector.
        secret = [[int(i == j) for j in range(width)] for i in range(5)]
        assert rank(rows + secret, p, width) == width
        # Privacy: removing secret coefficients does not lower rank.
        assert rank([row[5:] for row in rows], p, width-5) == 38
    for mask in authorized:
        rows = [row for i in range(7) if mask >> i & 1 for row in blocks[i]]
        # Every authorized-five tuple consists of 40 independent symbols.
        assert rank(rows, p, width) == len(rows) == 40
    for omitted in range(7):
        rows = [row for i in range(7) if i != omitted for row in blocks[i]]
        assert rank(rows, p, width) == width
    selected = grouped_decomposition(kernels, p, width)
    report = {
        'scope': 'Verified 8/5 construction and tensor powers, NOT a 50/33 endpoint',
        'scheme': str(source.relative_to(root)), 'field': p,
        'source_dimension': width, 'secret_dimension': scheme['secret_dim'],
        'private_kernel_count': len(kernels),
        'private_kernel_dimensions': [len(kernels[u]) for u in sorted(kernels)],
        'full_private_kernel_span_dimension': rank(sum(kernels.values(), []), p, width),
        'authorized_five_independent_count': len(authorized),
        'private_reversible_count': len(private),
        'six_share_injective_count': 7,
        'independent_block_count': len(selected),
        'decomposition': selected,
        'entropy_expansion': 'H(Z) <= sum_selected_U H(Z|X_U) <= r max_U H(Z|X_U)',
        'constant_r': len(selected),
        'constant_less_than_endpoint_bridge': len(selected) < Fraction(620, 11),
        'all_tensor_powers_same_constant': True,
        'exact_boolean_tensorization_controls': boolean_tensorization_control(),
    }
    output = Path(__file__).with_suffix('.json')
    output.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({k: v for k, v in report.items() if k != 'decomposition'}, indent=2))


if __name__ == '__main__':
    main()
