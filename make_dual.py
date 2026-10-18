import json
from pathlib import Path
from linalg import dual_scheme

if __name__ == '__main__':
    root = Path(__file__).resolve().parent
    source = root / 'graph' / 'baseline_graph_13_8.json'
    scheme = dual_scheme(json.loads(source.read_text(encoding='utf-8')))
    scheme['name'] = 'Cyclic (5,7), exact 13/8 via graph decomposition and linear duality'
    target = root / 'constructions' / 'cyclic_5_7_13_8.json'
    target.parent.mkdir(exist_ok=True)
    target.write_text(json.dumps(scheme, indent=2) + '\n', encoding='utf-8')
    print(target)
