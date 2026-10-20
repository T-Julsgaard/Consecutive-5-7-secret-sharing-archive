"""Independent coefficient audit of the universal statistic-budget identity.

Uses symbolic frozensets, a different representation from the root's bitmask
coefficient implementation. Checks unconditional and common-conditioned forms.
"""
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[2]


def expression(conditioner=frozenset()):
    def H(variables,given=''):
        a=frozenset(variables)|frozenset(given)|conditioner
        b=frozenset(given)|conditioner
        return linear((1,{a:1}),(-1,{b:1}))
    def I(a,b,given=''):
        return linear((1,H(a,given)),(1,H(b,given)),(-1,H(a+b,given)))
    lhs=linear((1,H('A')),(-1,H('S')),(1,H('S','AT')),
               (1,I('S','TW')),(1,I('U','V','A')),(1,H('A','U')),
               (-1,I('U','V')),(1,I('U','V','W')))
    right=[I('A','T','W'),H('A','STW'),I('S','W','AT'),
           I('A','W','V'),I('U','V','AW'),I('A','V','U'),
           I('A','W','U'),H('A','UVW')]
    return lhs,linear(*((1,row) for row in right))


def linear(*terms):
    # Counter arithmetic with subtraction would discard negative coefficients;
    # accumulate signed integers directly and remove only exact zeros.
    result={}
    for scale,row in terms:
        for subset,value in row.items():
            if subset:
                result[subset]=result.get(subset,0)+scale*value
    return {subset:value for subset,value in result.items() if value}


def main():
    lhs,rhs=expression()
    assert lhs==rhs,('unconditional identity',lhs,rhs)
    conditioned_left,conditioned_right=expression(frozenset('E'))
    assert conditioned_left==conditioned_right,'common-conditioned identity'
    root=json.loads((ROOT/'research_sprint11/root/check_sufficient_statistic_identity.json').read_text())
    labels='UVTWSA'
    reconstructed={sum(1<<labels.index(label) for label in subset):value
                   for subset,value in lhs.items()}
    claimed={int(mask):int(value) for mask,value in root['coefficients'].items()}
    assert reconstructed==claimed,'root saved coefficients'
    bad=dict(rhs)
    bad[frozenset('UVTWSA')]=bad.get(frozenset('UVTWSA'),0)+1
    assert lhs!=bad
    result=dict(verified=True,symbolic_representation='signed coefficients indexed by frozensets',
        nonempty_unconditional_coordinates=63,nonempty_conditioned_coordinates=127,
        root_saved_coefficients_match=True,common_conditioner_identity_verified=True,
        mutation_rejected=True,
        interpretation='Universal Shannon identity; eight nonnegative conditional entropy/information terms.',
        application_scope='Old masked-secret product core with a secret-length sufficient decoding statistic; W need not factor across blocks.',
        limitation='No claim such a statistic exists for all nonlinear cores or all cyclic schemes.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
