"""Recompute a specific exact CMI that rejects the numerical reconstruction.

This rejects one saved rational point, not the two-base relaxation.
"""
from fractions import Fraction
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent


def main():
    data = json.loads((HERE / 'two_bases_ipm.json').read_text())
    witness = json.loads((HERE / 'two_bases_rounding_rejection.json').read_text())
    assert data['status'] == 0 and data['exact'] is False
    assert data['scale'] == 33
    profile = list(map(Fraction, data['profile_scaled']))
    i,j,c = (witness['row'][key] for key in ('i','j','conditioner'))
    assert i != j and c & ((1 << i) | (1 << j)) == 0
    slack = profile[c | (1 << i)] + profile[c | (1 << j)]
    slack -= profile[c] + profile[c | (1 << i) | (1 << j)]
    assert slack < 0
    assert slack == Fraction(witness['slack_scaled'])
    assert slack / 33 == Fraction(witness['slack_normalized'])
    print(json.dumps(dict(verified=True,reconstructed_candidate_rejected=True,
        slack_normalized=str(slack/33),
        scope='One rational reconstruction only; two-base feasibility unresolved.'),indent=2))


if __name__ == '__main__':
    main()
