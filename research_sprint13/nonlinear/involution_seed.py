"""One bounded, exact, noncommutative decoder seed; no optimization."""
from itertools import permutations, combinations
from pathlib import Path
import json
import numpy as np

HERE = Path(__file__).resolve().parent
PERMS = list(permutations(range(4)))
INDEX = {p: i for i, p in enumerate(PERMS)}
IDENTITY = INDEX[(0, 1, 2, 3)]
MUL = np.array([[INDEX[tuple(p[q[j]] for j in range(4))]
                 for q in PERMS] for p in PERMS], dtype=np.uint8)
LETTERS = [i for i, p in enumerate(PERMS)
           if i != IDENTITY and tuple(p[p[j]] for j in range(4)) == (0, 1, 2, 3)]
assert len(LETTERS) == 9
PRIVATE = [tuple(i for i in range(7) if i not in pair)
           for pair in combinations(range(7), 2)
           if (pair[1]-pair[0]) % 7 not in (1, 6)]
assert len(PRIVATE) == 14


def candidates():
    actions = np.array([p[0] for p in PERMS], dtype=np.uint8)
    letter_array = np.array(LETTERS, dtype=np.uint8)
    saved_rows, saved_colors = [], []
    for start in range(0, 9**7, 100000):
        ids = np.arange(start, min(start+100000, 9**7), dtype=np.int64)
        words = np.empty((len(ids), 7), dtype=np.uint8)
        for i in range(7):
            words[:, i] = (ids // (9**i)) % 9
        group_words = letter_array[words]
        decoders = []
        for i in range(7):
            product = group_words[:, i]
            for j in range(1, 5):
                product = MUL[product, group_words[:, (i+j) % 7]]
            decoders.append(actions[product])
        keep = np.logical_and.reduce([x == decoders[0] for x in decoders[1:]])
        saved_rows.append(words[keep])
        saved_colors.append(decoders[0][keep])
    return np.concatenate(saved_rows), np.concatenate(saved_colors)


def key(rows, coalition):
    result = np.zeros(len(rows), dtype=np.int32)
    for i in coalition:
        result = result*9 + rows[:, i]
    return result


def prune(rows, colors):
    rounds = []
    alive = np.ones(len(rows), dtype=bool)
    death_round = np.full(len(rows), -1, dtype=np.int16)
    death_mask = np.full(len(rows), -1, dtype=np.int16)
    round_id = 0
    while alive.any():
        old_count = int(alive.sum())
        round_data = {"before": np.bincount(colors[alive], minlength=4).tolist(),
                      "projections": []}
        for mask_id, coalition in enumerate(PRIVATE):
            keys = key(rows, coalition)
            present = np.zeros((4, 9**5), dtype=bool)
            present[colors[alive], keys[alive]] = True
            common = present.all(axis=0)
            kill = alive & ~common[keys]
            round_data["projections"].append({
                "coalition": list(coalition),
                "support_counts": present.sum(axis=1).tolist(),
                "common_count": int(common.sum()),
                "removed": np.bincount(colors[kill], minlength=4).tolist()})
            death_round[kill] = round_id
            death_mask[kill] = mask_id
            alive[kill] = False
        round_data["after"] = np.bincount(colors[alive], minlength=4).tolist()
        rounds.append(round_data)
        round_id += 1
        if int(alive.sum()) == old_count:
            break
    return alive, death_round, death_mask, rounds


def main():
    rows, colors = candidates()
    alive, death_round, death_mask, rounds = prune(rows, colors)
    result = {
        "description": "S4 nonidentity involutions, fivefold product applied to 0",
        "enumerated_words": 9**7,
        "alphabet": [list(PERMS[i]) for i in LETTERS],
        "candidate_counts": np.bincount(colors, minlength=4).tolist(),
        "private_coalitions": [list(x) for x in PRIVATE],
        "rounds": rounds,
        "surviving_counts": np.bincount(colors[alive], minlength=4).tolist(),
        "claim": "support necessary condition only; not rational weight feasibility"
    }
    np.savez_compressed(HERE / "involution_seed_rows.npz", rows=rows, colors=colors,
                        alive=alive, death_round=death_round, death_mask=death_mask)
    (HERE / "involution_seed.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({k: result[k] for k in
                      ("enumerated_words", "candidate_counts", "surviving_counts")}))


if __name__ == "__main__":
    main()
