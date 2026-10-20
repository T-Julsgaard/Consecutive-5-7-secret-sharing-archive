"""Build the article and supplement with Tectonic or a standard XeLaTeX setup."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

from pypdf import PdfReader

ROOT=Path(__file__).resolve().parents[1]
HERE=Path(__file__).parent
SOURCE=HERE/'latex'
OUT=ROOT/'output/pdf'

def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()

def expand_inputs(text):
    def replace(match):
        name=match.group(1)
        if name in {'preamble','references'}: return ''
        return expand_inputs((SOURCE/(name+'.tex')).read_text(encoding='utf-8'))
    return re.sub(r'\\input\{([^}]+)\}',replace,text)

def companion(source: Path, output: Path, title: str):
    """A readable text companion; the TeX files remain the canonical math source."""
    s=expand_inputs(source.read_text(encoding='utf-8'))
    s=s.split(r'\begin{document}',1)[1].split(r'\end{document}',1)[0]
    s=re.sub(r'\\label\{[^}]+\}','',s)
    s=s.replace(r'\maketitle','').replace(r'\noindent','')
    for command,prefix in [('section','## '),('subsection','### '),('paragraph','**')]:
        ending='**' if command=='paragraph' else ''
        s=re.sub(r'\\'+command+r'\{([^{}]+)\}',lambda m:'\n'+prefix+m.group(1)+ending+'\n',s)
    s=s.replace(r'\begin{abstract}','## Abstract\n').replace(r'\end{abstract}','')
    # Equations and tables remain literal LaTeX, preserving every symbol.
    s=re.sub(r'[ \t]+$','',s,flags=re.MULTILINE)
    s=re.sub(r'\n{3,}','\n\n',s).strip()
    header=f'# {title}\n\nGenerated readable source companion. '
    header+='Canonical, editable LaTeX: [main article](latex/main.tex) and '
    header+='[supplement](latex/supplement.tex). Mathematical displays and tables '
    header+='below retain their LaTeX notation; consult the PDF for final typography.\n\n'
    output.write_text(header+s+'\n',encoding='utf-8')

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tectonic',help='Path to a Tectonic executable')
    parser.add_argument('--offline',action='store_true',help='Use only cached TeX packages')
    args=parser.parse_args()
    engine=args.tectonic or os.environ.get('TECTONIC') or shutil.which('tectonic')
    local=ROOT/'tmp/typesetting/tectonic.exe'
    if not engine and local.is_file(): engine=str(local)
    if not engine:
        raise SystemExit('Tectonic is required. Set TECTONIC or pass --tectonic; '
                         'the editable sources also compile with XeLaTeX.')
    OUT.mkdir(parents=True,exist_ok=True)
    subprocess.run([sys.executable,str(HERE/'prepare_latex.py')],cwd=ROOT,check=True)
    env=os.environ.copy()
    env.setdefault('TECTONIC_CACHE_DIR',str(ROOT/'tmp/typesetting/cache'))
    logs={}
    artifacts={}
    for name,target in [('main','cyclic_secret_sharing_paper_revised.pdf'),
                        ('supplement','cyclic_secret_sharing_supplement.pdf')]:
        build=ROOT/'tmp/paper-build'/name
        build.mkdir(parents=True,exist_ok=True)
        cmd=[str(engine),'-X','compile','--untrusted','--keep-logs','--keep-intermediates',
             '--outdir',str(build)]
        if args.offline: cmd.append('--only-cached')
        cmd.append(str(SOURCE/(name+'.tex')))
        result=subprocess.run(cmd,cwd=SOURCE,env=env,text=True,encoding='utf-8',
                              errors='replace',capture_output=True)
        print(result.stdout,end='')
        if result.returncode:
            print(result.stderr,file=sys.stderr)
            raise SystemExit(result.returncode)
        log=(build/(name+'.log')).read_text(encoding='utf-8',errors='replace')
        problems=[line for line in log.splitlines() if
                  ('Overfull \\hbox' in line or 'Overfull \\vbox' in line or
                   'Undefined control sequence' in line or
                   'There were undefined references' in line or
                   'Missing character:' in line)]
        if problems: raise SystemExit('\n'.join(problems))
        shutil.copyfile(build/(name+'.pdf'),OUT/target)
        logs[name]={'engine_output':result.stdout+result.stderr,
                    'overfull_boxes':0,'undefined_references':0,'missing_characters':0}
        artifacts[target]={'sha256':digest(OUT/target),'pages':len(PdfReader(OUT/target).pages)}
    dependencies=set(SOURCE.rglob('*.tex'))
    dependencies.update(p for p in (HERE/'figures').rglob('*') if p.is_file())
    dependencies.update([Path(__file__).resolve(),HERE/'prepare_latex.py'])
    sources={p.relative_to(ROOT).as_posix():digest(p) for p in sorted(dependencies)}
    metadata={'engine':subprocess.check_output([str(engine),'--version'],text=True).strip(),
              'canonical_source':'paper/latex/main.tex','sources':sources,
              'artifacts':artifacts,'compilation':logs}
    (HERE/'build_metadata.json').write_text(json.dumps(metadata,indent=2)+'\n',encoding='utf-8')
    companion(SOURCE/'main.tex',HERE/'manuscript.md',
              'Cyclic secret sharing: entropy bounds and exact optima')
    companion(SOURCE/'supplement.tex',HERE/'supplement.md',
              'Supplementary structural results and certificates')
    print(json.dumps(artifacts,indent=2))

if __name__=='__main__':main()
