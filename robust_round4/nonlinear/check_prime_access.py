"""Independent exact witnesses: cyclic(5,7) has no Boolean-composition block.

For every proper participant set D of size 2..6, two minimal authorized
coalitions have nonempty strictly nested intersections with D. Such a D cannot
be one block whose local Boolean status is all the outer rule sees.
"""
import json
from pathlib import Path


def main():
    full = (1 << 7) - 1
    minima = [full ^ (1 << i) ^ (1 << ((i + 1) % 7)) for i in range(7)]
    assert len(set(minima)) == 7
    # Define authorization independently by scanning consecutive windows.
    def authorized(mask):
        return any(all(mask & (1 << ((start + j) % 7)) for j in range(5))
                   for start in range(7))
    assert all(authorized(a) and
               all(not authorized(a ^ (1 << i)) for i in range(7) if a >> i & 1)
               for a in minima)
    witnesses = []
    for block in range(128):
        if not 2 <= block.bit_count() <= 6:
            continue
        candidates = [(a, b, a & block, b & block)
                      for a in minima for b in minima
                      if 0 < (a & block) < (b & block)
                      and (a & b & block) == (a & block)]
        assert candidates, block
        a, b, small, large = min(candidates)
        assert small and small != large and small & large == small
        witnesses.append({"block": block, "minimal_authorized": [a, b],
                          "nested_nonempty_intersections": [small, large]})
    assert len(witnesses) == 119
    record = {"access": "original cyclic five consecutive of seven",
              "status": "passed", "proper_nontrivial_blocks_checked": 119,
              "witnesses": witnesses,
              "scope": "Exact combinatorial lemma only, not a group scheme search."}
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    print("PASS: all 119 proper nontrivial participant blocks have strict nested witnesses.")


if __name__ == "__main__":
    main()
