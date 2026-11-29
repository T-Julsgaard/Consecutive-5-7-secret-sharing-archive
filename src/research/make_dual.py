import json
import argparse
from pathlib import Path
from linalg import dual_scheme

if __name__ == '__main__':
    root = Path(__file__).resolve().parent
    baseline = root / 'graph' / 'baseline_graph_13_8.json'
    parser = argparse.ArgumentParser(description='Export the exact orthogonal-code dual of a linear scheme.')
    parser.add_argument('source', nargs='?', type=Path, default=baseline)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--name')
    args = parser.parse_args()
    source = args.source.resolve()
    scheme = dual_scheme(json.loads(source.read_text(encoding='utf-8')))
    if args.name:
        scheme['name'] = args.name
    elif source == baseline:
        scheme['name'] = 'Cyclic (5,7), exact 13/8 via graph decomposition and linear duality'
    target = args.output or (root / 'constructions' / ('cyclic_5_7_13_8.json' if source == baseline else source.stem + '_dual.json'))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(scheme, indent=2) + '\n', encoding='utf-8')
    print(target)
