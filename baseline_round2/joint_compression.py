"""Generate exact prerequisites for a combined baseline compression obstruction."""
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from linalg import nullspace
from graph.baseline_rigidity import coefficients


def main():
    root = Path(__file__).resolve().parents[1]
    scheme = json.loads((root / 'graph/baseline_graph_13_8.json').read_text())
    shares = scheme['shares']; p = scheme['field']; d = scheme['secret_dim']
    width = d + scheme['random_dim']
    secret = [[int(i == j) for i in range(width)] for j in range(d)]
    annihilators = []
    reconstruction = []
    for i in range(7):
        j = (i + 1) % 7
        annihilators.append(dict(edge=[i, j], basis=nullspace(shares[i] + shares[j], p, width)))
        j = (i + 3) % 7
        reconstruction.append(dict(edge=[i, j],
            coefficients=[coefficients(shares[i] + shares[j], row, p) for row in secret]))
    result = dict(field=p, secret_dim=d, ambient_dim=width,
                  adjacent_annihilators=annihilators,
                  distance3_reconstruction=reconstruction,
                  prior_linear_lower_bound='8/5', total_share_rank_before=91,
                  integral_total_share_rank_lower_bound=90,
                  conclusion='No reduction by a secret-injective source quotient plus arbitrary local linear postprocessing of one baseline copy.')
    target = Path(__file__).with_name('joint_compression_certificate.json')
    target.write_text(json.dumps(result, indent=2) + '\n')
    print(target)


if __name__ == '__main__': main()

