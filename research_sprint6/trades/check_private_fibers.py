"""Independent exact regression for reversible private-fiber decomposition."""

from collections import defaultdict
from fractions import Fraction
import json


def projection(row, coalition):
    return tuple(row[i] for i in coalition)


def audit(law, private, authorized, m):
    # Keys are (secret, tuple of participant symbols); values are joint masses.
    secrets = defaultdict(Fraction)
    row_mass = defaultdict(Fraction)
    row_secret = {}
    for (s, row), p in law.items():
        assert p > 0 and 0 <= s < m
        secrets[s] += p
        row_mass[row] += p
        assert row not in row_secret or row_secret[row] == s
        row_secret[row] = s
    assert sum(law.values()) == 1
    assert all(secrets[s] == Fraction(1, m) for s in range(m))
    fibers = []
    for coalition in private:
        grouped = defaultdict(list)
        margins = defaultdict(Fraction)
        for (s, row), p in law.items():
            y = projection(row, coalition)
            grouped[y].append(row)
            margins[s, y] += p
        for y, rows in grouped.items():
            assert len(rows) == m
            assert {row_secret[row] for row in rows} == set(range(m))
            assert len({row_mass[row] for row in rows}) == 1
            assert len({margins[s, y] for s in range(m)}) == 1
            fibers.append(rows)
    for coalition in authorized:
        colors = defaultdict(set)
        for s, row in law:
            colors[projection(row, coalition)].add(s)
        assert all(len(group) == 1 for group in colors.values())
    parent = {row: row for row in row_mass}

    def find(row):
        while parent[row] != row:
            parent[row] = parent[parent[row]]
            row = parent[row]
        return row

    for rows in fibers:
        for row in rows[1:]:
            parent[find(row)] = find(rows[0])
    components = defaultdict(list)
    for row in row_mass:
        components[find(row)].append(row)
    for rows in components.values():
        assert len({row_mass[row] for row in rows}) == 1
        mass = sum(row_mass[row] for row in rows)
        for s in range(m):
            assert sum(row_mass[row] for row in rows if row_secret[row] == s) == mass / m
        for coalition in private:
            margins = defaultdict(Fraction)
            for row in rows:
                margins[row_secret[row], projection(row, coalition)] += row_mass[row] / mass
            ys = {y for _, y in margins}
            for y in ys:
                assert len({margins[s, y] for s in range(m)}) == 1
                assert sum(margins[s, y] for s in range(m)) == Fraction(m, len(rows))
    return len(components)


def main():
    law = {}
    for z, flag_probability in enumerate((Fraction(1, 3), Fraction(2, 3))):
        for s in range(2):
            for a in range(2):
                law[s, ((z, a), (z, a ^ s))] = flag_probability / 4
    assert audit(law, [(0,), (1,)], [(0, 1)], 2) == 2
    assert len(set(law.values())) == 2
    broken = dict(law)
    first, second = list(broken)[:2]
    broken[first] += Fraction(1, 60)
    broken[second] -= Fraction(1, 60)
    try:
        audit(broken, [(0,), (1,)], [(0, 1)], 2)
    except AssertionError:
        pass
    else:
        raise AssertionError("Deliberately unequal private-fiber weights were accepted")
    # The conditional three-variable matching requirements are locally feasible.
    local = {}
    for s in range(4):
        for r in range(5):
            local[s, (r, (r + s) % 5, (r + 2 * s) % 5)] = Fraction(1, 20)
    assert audit(local, [(0,), (1,), (2,)], [(0, 1), (0, 2), (1, 2)], 4) == 1
    print(json.dumps({"status": "passed", "toy_components": 2,
                      "nonuniform_global_law": True, "mutation_rejected": True,
                      "local_three_coordinate_control": {"secrets": 4, "symbols": 5, "rows": 20}}))


if __name__ == "__main__":
    main()
