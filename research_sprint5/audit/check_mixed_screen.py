"""Independently recompute saved mixed-source Zhang--Yeung violations.

No screening code, LP generator, model helper or numerical library is
imported. Exact entropy values are selected by literal source subsets.
This verifies the listed violated substitutions; it does not independently
enumerate or certify the screen's total number of orbit substitutions.
"""
from fractions import Fraction as Q
from pathlib import Path
import argparse,json


def main(path):
    root = Path(__file__).resolve().parents[2]
    screen = json.loads(Path(path).read_text())
    data = json.loads((root/screen['source']).read_text())
    m,n = data['copies']
    h = {(t,k,l):Q(v) for t,k,l,v in data['profile']}
    def entropy(mask):
        return h[mask&255,((mask>>8)&((1<<m)-1)).bit_count(),
                 ((mask>>(8+m))&((1<<n)-1)).bit_count()]
    verified = []
    for cut in screen['violated_substitutions']:
        ids = cut['atoms']
        cond = cut['conditioner']
        assert len(ids) == 4 and len(set(ids)) == 4
        assert all(0 <= i < 8+m+n for i in ids)
        atoms = [1<<i for i in ids]
        assert not (sum(atoms)&cond)
        a,b,c,d = atoms
        def info(x,y,z=0):
            z |= cond
            return entropy(x|z)+entropy(y|z)-entropy(z)-entropy(x|y|z)
        value = (2*info(a,b,c)+info(a,b,d)+info(c,d)-info(a,b)
                 +info(a,c,b)+info(b,c,a))
        assert value == Q(cut['slack']) and value < 0
        verified.append(dict(atoms=ids,conditioner=cond,slack=str(value)))
    out = dict(source=str(path),exact_violations_verified=len(verified),
               verified=verified,complete_screen_independently_checked=False)
    print(json.dumps(out,indent=2))
    Path(__file__).with_name('check_'+Path(path).stem+'.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file')
    main(parser.parse_args().file)
