"""Exact finite ingredients and sharp-assumption controls for two proofs.

Uses standard library only and imports neither decoder generator nor automaton.
This audits the finite ingredients; the written monodromy proof handles all
arbitrary probability laws and alphabet sizes.
"""
from itertools import permutations, product, combinations
from math import gcd, lcm
from pathlib import Path
import json


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def window_outputs(word, length, anchor=0):
    result = []
    for i in range(len(word)):
        value = anchor
        for j in reversed(range(length)):
            value = word[(i+j) % len(word)][value]
        result.append(value)
    return result


def cycle_type(p):
    seen, lengths = set(), []
    for i in range(len(p)):
        if i in seen:
            continue
        length, j = 0, i
        while j not in seen:
            seen.add(j)
            length += 1
            j = p[j]
        lengths.append(length)
    return tuple(sorted(lengths))


def main():
    fixed_power_tests = 0
    for p in permutations(range(4)):
        for x in range(4):
            y = x
            for _ in range(5):
                y = p[y]
            assert y != x or p[x] == x
            fixed_power_tests += 1
    assert gcd(5, 7) == 1 and gcd(5, lcm(1, 2, 3, 4)) == 1

    # Remove r=4: a five-cycle is moving, but every fivefold window is identity.
    five_cycle = (1, 2, 3, 4, 0)
    five_state_word = [five_cycle]*7
    assert window_outputs(five_state_word, 5) == [0]*7
    assert all(p[0] != 0 for p in five_state_word)
    # Remove coprimality of window and cycle length.
    swap, identity = (1, 0), (0, 1)
    five_position_word = [swap, swap, identity, identity, identity]
    assert window_outputs(five_position_word, 5) == [0]*5
    assert any(p[0] != 0 for p in five_position_word)

    classes = sorted({cycle_type(p) for p in permutations(range(4))})
    assert len(classes) == 5
    parities = [(4-len(c)) % 2 for c in classes]
    assert parities.count(0) == 3 and parities.count(1) == 2
    partition_tests = 0
    for merged in combinations(range(5), 2):
        color_classes = [list(merged)] + [[i] for i in range(5) if i not in merged]
        pure = [{parities[i] for i in block} for block in color_classes]
        assert {0} in pure and {1} in pure
        partition_tests += 1
    parity_word_tests = 0
    for bits in product(range(2), repeat=7):
        outputs = [sum(bits[(i+j) % 7] for j in range(5)) % 2 for i in range(7)]
        if len(set(outputs)) == 1:
            assert all(b == outputs[0] for b in bits)
        parity_word_tests += 1

    result = {
        "fixed_fifth_power_implies_fixed_tests": fixed_power_tests,
        "coprimality_conditions": True,
        "five_state_negative_control": window_outputs(five_state_word, 5),
        "five_position_negative_control": window_outputs(five_position_word, 5),
        "S4_cycle_types": [list(c) for c in classes],
        "class_parities": parities,
        "four_color_class_partition_tests": partition_tests,
        "seven_position_parity_word_tests": parity_word_tests,
        "all_checks_passed": True
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
