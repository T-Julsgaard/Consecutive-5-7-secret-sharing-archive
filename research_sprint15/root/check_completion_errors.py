"""Exact completion-error identity and an actual missing-completion control.

No numerical entropies, discovery imports, or external libraries are used.
All example marginals are uniform on power-of-two supports.
"""
from collections import Counter
from itertools import product
from pathlib import Path
import json


def combine(*terms):
    result = Counter()
    for coefficient, expression in terms:
        for key, value in expression.items():
            result[key] += coefficient * value
    return {key: value for key, value in result.items() if value}


def h(labels):
    return {frozenset(labels): 1} if labels else {}


def ch(labels, given):
    return combine((1, h(labels + given)), (-1, h(given)))


def info(first, second, given=""):
    return combine((1, ch(first, given)), (1, ch(second, given)),
                   (-1, ch(first + second, given)))


def proof_audit(a):
    # These replacements use only the two authorized decoders and S private
    # to T. Neither private-pair completion nor the three CIs is assumed.
    def reduce(expression):
        result = {}
        for labels, coefficient in expression.items():
            if "S" in labels and ({"U", "T"} <= labels or {"V", "T"} <= labels):
                replacement = h("".join(labels - {"S"}))
            elif labels == frozenset("ST"):
                replacement = combine((1, h("S")), (1, h("T")))
            else:
                replacement = {labels: 1}
            result = combine((1, result), (coefficient, replacement))
        return result

    delta = combine((1, info("U", "V")), (-1, info("U", "V", "W")))
    L = combine((1, info("U", "W", "V")), (1, info("V", "W", "U")))
    D = combine((1, info("U", "T")), (1, info("V", "T")),
                (1, info("U", "V", "ST")))
    F = combine((a, L), (2*a+1, D), (-1, delta))
    J = combine((a, h("U")), (a, h("V")), (2*a+1, h("T")),
                (1, ch("T", "W")), (-(6*a+3), h("S")))
    full = h("SUVTW")
    # Privacy S independent of each private pair expresses its completion
    # error as H(full)-H(S)-H(pair).
    epair = lambda pair: combine((1, full), (-1, h("S")), (-1, h(pair)))
    etriple = lambda triple: combine((1, full), (-1, h(triple)))
    correction = combine((-(2*a+1), epair("UV")),
                         (-(a+1), epair("UW")), (-(a+1), epair("VW")),
                         (2*a+1, etriple("UVW")), (2*a+1, etriple("UVT")),
                         (1, epair("TW")))
    assert reduce(combine((1, F), (-1, J), (-1, correction))) == {}


def main():
    # The identity is affine in a, so exact checks at 0 and 1 prove its
    # coefficient identity for every real a. Also check the research target 3.
    for a in (0, 1, 3):
        proof_audit(a)
    rows = [(s, (r, x), (r, y), s ^ r, s ^ r ^ x ^ y)
            for s, r, x, y in product((0, 1), repeat=4)]
    assert len(set(rows)) == 16
    def marginal(indices):
        return Counter(tuple(row[i] for i in indices) for row in rows)
    def determines(given, target):
        table = {}
        for row in rows:
            key = tuple(row[i] for i in given)
            value = tuple(row[i] for i in target)
            assert key not in table or table[key] == value
            table[key] = value
    def independent(first, second, given=()):
        ac, bc, cc, abc = [marginal(indices) for indices in
                          (first+given, second+given, given, first+second+given)]
        for key, mass in abc.items():
            x = key[:len(first)]
            y = key[len(first):len(first)+len(second)]
            z = key[len(first)+len(second):]
            assert mass * cc[z] == ac[x+z] * bc[y+z]
    for mask in range(16):
        coalition = tuple(i+1 for i in range(4) if mask >> i & 1)
        authorized = (mask & 5 == 5 or mask & 6 == 6 or mask & 11 == 11)
        if authorized:
            determines(coalition, (0,))
        else:
            independent((0,), coalition)
    independent((1,), (3,))
    independent((2,), (3,))
    independent((1,), (2,), (0, 3))
    def entropy(labels):
        indices = sorted({"SUVTW".index(label) for label in labels})
        counts = marginal(tuple(indices))
        assert len(set(counts.values())) == 1
        size = len(counts)
        assert size & (size-1) == 0
        return size.bit_length()-1
    def mi(x, y, z=""):
        return entropy(x+z)+entropy(y+z)-entropy(z)-entropy(x+y+z)
    delta = mi("U", "V")-mi("U", "V", "W")
    L = mi("U", "W", "V")+mi("V", "W", "U")
    D = mi("U", "T")+mi("V", "T")+mi("U", "V", "ST")
    errors = {pair: entropy("SUVTW")-entropy("S"+pair)
              for pair in ("UV", "UW", "VW", "TW")}
    assert errors == {"UV": 0, "UW": 0, "VW": 0, "TW": 1}
    assert (delta, L, D) == (0, 0, 0)
    weighted = {}
    for a in (0, 1, 3):
        J = (a*(entropy("U")+entropy("V"))+(2*a+1)*entropy("T")
             +entropy("TW")-entropy("W")-(6*a+3)*entropy("S"))
        assert J == -1
        assert a*L+(2*a+1)*D-delta == J+errors["TW"]
        weighted[str(a)] = J
    result = dict(verified=True, exact_symbolic_parameters=[0, 1, 3],
                  control_rows=16, all_local_privacy_and_recovery=True,
                  all_three_independences=True, private_completion_errors_bits=errors,
                  Delta=delta, L=L, D=D, weighted_target_values_bits=weighted,
                  conclusion="The completion-dependent weighted form fails without completion; "
                             "the original Delta/L targets are NOT refuted.",
                  scope="Exact identity for perfect local laws; no new bound or proof of robustness.")
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
