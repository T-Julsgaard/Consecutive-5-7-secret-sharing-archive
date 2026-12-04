"""Exact lower bounds for the two cases matched by the C4-cover upper bound."""
import json
from fractions import Fraction
from pathlib import Path
from check_shannon_family import checker


def main():
    results = []
    for n, j in ((11, 4), (13, 5)):
        path = Path(__file__).parent/'diagonal_certificates'/f'cycle_{n}_j{j}.json'
        data = json.loads(path.read_text())
        assert (data['n'], data['j'], data['cycle']) == (n, j, True)
        assert Fraction(data['bound']) == 2
        results.append(checker(data))
        data['dual'][0][1] = str(Fraction(data['dual'][0][1])+1)
        try:
            checker(data, witness=False)
        except AssertionError:
            pass
        else:
            raise AssertionError('Corrupted certificate accepted')
    print(json.dumps({'certificates': results, 'rejected_mutations': 2}, indent=2))


if __name__ == '__main__':
    main()
