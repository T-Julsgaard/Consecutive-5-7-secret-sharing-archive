"""Construction-side elementary linear algebra over a prime field."""


def rref(rows, p, width=None):
    a = [[int(x) % p for x in row] for row in rows]
    n = width if width is not None else (len(a[0]) if a else 0)
    assert all(len(row) == n for row in a)
    pivots = []
    for col in range(n):
        pivot = next((i for i in range(len(pivots), len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        i = len(pivots)
        a[i], a[pivot] = a[pivot], a[i]
        scale = pow(a[i][col], -1, p)
        a[i] = [(x * scale) % p for x in a[i]]
        for j in range(len(a)):
            if j != i and a[j][col]:
                scale = a[j][col]
                a[j] = [(x - scale * y) % p for x, y in zip(a[j], a[i])]
        pivots.append(col)
        if len(pivots) == len(a):
            break
    return a, pivots


def nullspace(rows, p, width=None):
    a, pivots = rref(rows, p, width)
    n = width if width is not None else (len(a[0]) if a else 0)
    basis = []
    for free in range(n):
        if free not in pivots:
            v = [0] * n
            v[free] = 1
            for i, pivot in enumerate(pivots):
                v[pivot] = -a[i][free] % p
            basis.append(v)
    return basis


def dual_scheme(scheme):
    """Orthogonal-code dual, preserving dealer and participant block lengths."""
    p, d, r = scheme['field'], scheme['secret_dim'], scheme['random_dim']
    output_rows = [[int(i == j) for i in range(d + r)] for j in range(d)]
    for block in scheme['shares']:
        output_rows.extend(block)
    generator = list(map(list, zip(*output_rows)))
    dual = nullspace(generator, p, len(output_rows))
    systematic, pivots = rref(dual, p, len(output_rows))
    assert pivots[:d] == list(range(d)), 'Dual secret projection is not surjective'
    systematic = [row for row in systematic if any(row)]
    shares = []
    offset = d
    for block in scheme['shares']:
        shares.append([[row[j] for row in systematic]
                       for j in range(offset, offset + len(block))])
        offset += len(block)
    n = len(shares)
    full = (1 << n) - 1
    original = scheme['minimal_authorized']
    authorized = [a for a in range(1 << n)
                  if not any(((full ^ a) & b) == b for b in original)]
    minima = [a for a in authorized
              if all((a ^ (1 << i)) not in authorized
                     for i in range(n) if a & (1 << i))]
    return dict(name=scheme['name'] + ' (orthogonal-code dual)', field=p,
                secret_dim=d, random_dim=len(systematic) - d,
                shares=shares, minimal_authorized=minima)

