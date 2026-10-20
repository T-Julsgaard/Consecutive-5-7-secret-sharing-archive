"""Generate displayed certificate tables from the retained exact artifacts."""
from fractions import Fraction
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[1]
HERE=Path(__file__).parent

def frac(value):
    q=Fraction(value)
    return str(q.numerator) if q.denominator==1 else rf'\frac{{{q.numerator}}}{{{q.denominator}}}'

def main():
    data=json.loads((ROOT/'family_bounds/six_minor_certificate.json').read_text(encoding='utf-8'))
    rows=[]
    for term,weight in data['terms']:
        if term[0]=='H': label=rf'h_{{{term[1]}}}'
        elif term[0]=='I': label=rf'I_{{{term[1]},{term[2]}\mid {term[3]}}}'
        elif term[0]=='extension': label='L'
        else: raise ValueError(term)
        rows.append((label,frac(weight)))
    assert len(rows)==31 and rows[-1]==('L',r'\frac{4}{33}')
    out=[r'\begin{table}[tb]',r'\centering\small',r'\begin{tabular}{lr@{\qquad}lr}',
         r'\toprule Term & Weight & Term & Weight\\\midrule']
    split=(len(rows)+1)//2
    for i in range(split):
        left=rows[i]
        right=rows[i+split] if i+split<len(rows) else ('','')
        out.append(f'${left[0]}$ & ${left[1]}$ & ${right[0]}$ & ${right[1]}$'+r'\\')
    out.extend([r'\bottomrule\end{tabular}',
                r'\caption{All coefficients in the six-participant identity \eqref{eq:certsum}.}\label{tab:sixcertificate}',
                r'\end{table}'])
    (HERE/'latex/sections/six_certificate.tex').write_text('\n'.join(out)+'\n',encoding='utf-8')
    print('Generated all 31 exact six-participant certificate terms.')

if __name__=='__main__':main()
