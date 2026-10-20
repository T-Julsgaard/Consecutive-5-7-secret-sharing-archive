"""Independent standard-library finite automaton audit, no generator imports."""
from itertools import permutations, product
from collections import Counter, deque
from math import gcd
from pathlib import Path
import json

LETTERS = [p for p in permutations(range(4))
           if p[0] != 0 and all(p[p[j]] == j for j in range(4))]
assert len(LETTERS) == 6
VERTICES = list(product(range(6), repeat=4))
INDEX = {x: i for i, x in enumerate(VERTICES)}
EDGES = [[] for _ in VERTICES]
REVERSE = [[] for _ in VERTICES]
for word in product(range(6), repeat=5):
    image = 0
    for j in reversed(word):
        image = LETTERS[j][image]
    if image == 0:
        a, b = INDEX[word[:4]], INDEX[word[1:]]
        EDGES[a].append(b)
        REVERSE[b].append(a)


def finish_order():
    seen, order = set(), []
    for start in range(len(VERTICES)):
        if start in seen:
            continue
        stack = [(start, False)]
        while stack:
            u, finished = stack.pop()
            if finished:
                order.append(u)
            elif u not in seen:
                seen.add(u)
                stack.append((u, True))
                stack.extend((v, False) for v in EDGES[u] if v not in seen)
    return order


def components():
    seen, result = set(), []
    for start in reversed(finish_order()):
        if start in seen:
            continue
        component, stack = set(), [start]
        seen.add(start)
        while stack:
            u = stack.pop()
            component.add(u)
            for v in REVERSE[u]:
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
        result.append(component)
    return result


def main():
    descriptions = []
    for component in components():
        cyclic = len(component) > 1 or any(u in EDGES[u] for u in component)
        if not cyclic:
            continue
        start = min(component)
        depths, queue = {start: 0}, deque([start])
        while queue:
            u = queue.popleft()
            for v in EDGES[u]:
                if v in component and v not in depths:
                    depths[v] = depths[u]+1
                    queue.append(v)
        assert len(depths) == len(component)
        period = 0
        for u in component:
            for v in EDGES[u]:
                if v in component:
                    period = gcd(period, abs(depths[u]+1-depths[v]))
        descriptions.append({"vertices": len(component), "period": period})
    # Direct bounded path closure audit: no SCC or period theorem required.
    closed_walks = 0
    for start in range(len(VERTICES)):
        counts = {start: 1}
        for _ in range(7):
            next_counts = Counter()
            for u, multiplicity in counts.items():
                for v in EDGES[u]:
                    next_counts[v] += multiplicity
            counts = next_counts
        closed_walks += counts.get(start, 0)
    result = {"moving_involutions": [list(x) for x in LETTERS],
              "vertices": len(VERTICES), "edges": sum(map(len, EDGES)),
              "cyclic_components": descriptions,
              "length_seven_closed_walks": closed_walks}
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result))
    assert closed_walks == 0


if __name__ == "__main__":
    main()
