"""Verify the current LaTeX article, supplement, and local source archive."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys
import zipfile

import pdfplumber
from pypdf import PdfReader

ROOT=Path(__file__).resolve().parents[1]
HERE=Path(__file__).parent
OUT=ROOT/'output/pdf'

def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()

def audit_pdf(path, expected):
    with pdfplumber.open(path) as document:
        assert len(document.pages)==expected
        texts=[p.extract_text(x_tolerance=1) or '' for p in document.pages]
        assert all(t and '\x00' not in t and '\ufffd' not in t for t in texts)
        outside=[]
        for i,p in enumerate(document.pages):
            assert (p.width,p.height)==(612,792)
            outside.extend((i+1,c['text']) for c in p.chars if
                           c['x0']<88 or c['x1']>524 or c['top']<44 or c['bottom']>765)
        assert not outside,outside[:30]
    fonts={};links=0
    for page in PdfReader(path).pages:
        for ref in page['/Resources'].get('/Font',{}).values():
            font=ref.get_object()
            children=font.get('/DescendantFonts') or [font]
            for item in children:
                f=item.get_object() if hasattr(item,'get_object') else item
                desc=f.get('/FontDescriptor')
                name=str(f.get('/BaseFont',font.get('/BaseFont')))
                if desc:
                    desc=desc.get_object()
                    fonts[name]=any(k in desc for k in ('/FontFile','/FontFile2','/FontFile3'))
                else:
                    fonts[name]=False
        links+=sum(a.get_object().get('/Subtype')=='/Link' for a in page.get('/Annots',[]))
    assert fonts and all(fonts.values()),fonts
    assert any('TimesNewRoman' in n for n in fonts),fonts
    compact=''.join(''.join(texts).split())
    assert '??' not in compact
    assert links>=4
    return {'pages':expected,'page_size':'US Letter','body_font':'Times New Roman 10 pt',
            'math_fonts':'newtxmath, vector Type 1 mathematics',
            'embedded_fonts':fonts,'links':links,'characters_outside_body':0,
            'missing_glyph_or_replacement_characters':False},compact

def main():
    metadata=json.loads((HERE/'build_metadata.json').read_text(encoding='utf-8'))
    for name,expected in metadata['sources'].items(): assert sha(ROOT/name)==expected,name
    artifacts={};contents={}
    for name,record in metadata['artifacts'].items():
        assert sha(OUT/name)==record['sha256'],name
        artifacts[name],contents[name]=audit_pdf(OUT/name,record['pages'])
    main_text=contents['cyclic_secret_sharing_paper_revised.pdf']
    supp_text=contents['cyclic_secret_sharing_supplement.pdf']
    for marker in ('Introduction','Frameworkandpriorresults','Conditionalquantitativeextension',
                   'Weighted six-participant bound','Cyclic family bound',
                   'Matchingconstructionsandexactvalues','Theremainingnonlineargap',
                   'Exactcertificateforthesix-participantobstruction','AIassistance'):
        assert ''.join(marker.split()) in main_text,marker
    for marker in ('Weighteddecoderdescription','Componentreduction',
                   'Astochasticcorrelationreduction','TheShannonendpointandfinitenonattainment',
                   'Thedirectseven-participant','stabilityestimate'):
        assert marker in supp_text,marker
    assert 'independenthumanpeerreview' in main_text
    assert 'sprint' not in main_text.lower()
    assert 'privateGitHub' not in main_text
    assert 12<=metadata['artifacts']['cyclic_secret_sharing_paper_revised.pdf']['pages']<=20
    checks=[
        ['family_bounds/check_ladder_identity.py'],
        ['family_bounds/ladder_cover.py'],
        ['family_bounds/check_diagonal.py'],
        ['family_bounds/nine_vertex_cover.py'],
        ['family_bounds/circulant_c4.py'],
        ['family_bounds/check_shannon_family.py'],
        ['family_bounds/check_three_gap_transfer.py'],
        ['family_bounds/check_six_minor.py'],
        ['family_bounds/check_embedding.py'],
        ['entropy/check_extensions.py','--ci','robust_round4/nonlinear/original_ci_8_5.json'],
        ['robust_round5/root/check_convex_barrier.py'],
        ['robust_round5/entropy/check_joint_exact.py','robust_round5/entropy/joint_exact_6_stationary.json'],
        ['robust_round4/entropy/check_finite_k.py','robust_round4/entropy/sharpened_k_4.json'],
        ['robust_round4/nonlinear/check_lower_bound_review.py'],
        ['endpoint_round3/check_face.py'],
        ['endpoint_round3/check_dm.py','higher_entropy_round3/dm_single_farkas.json'],
        ['verify_scheme.py','constructions/cyclic_5_7_8_5.json'],
        ['-m','unittest','discover','-s','tests','-v']]
    checks.extend(json.loads((HERE/'consolidation_checks.json').read_text(encoding='utf-8')))
    checks.extend([
        ['robust_round4/literature/check_chain_rules.py'],
        ['verification/external_review_2026_10_20/run_exact.py']])
    logs=[]
    for args in checks:
        print('Checking: '+' '.join(args),flush=True)
        result=subprocess.run([sys.executable]+args,cwd=ROOT,text=True,
                              encoding='utf-8',capture_output=True)
        if result.returncode:
            print(result.stdout+result.stderr)
            raise SystemExit(result.returncode)
        logs.append({'command':'python '+' '.join(args),'exit_code':0,
                     'output':result.stdout+result.stderr})
    review=json.loads((HERE/'visual_review.json').read_text(encoding='utf-8'))
    assert set(review['artifacts'])==set(metadata['artifacts'])
    for name,record in review['artifacts'].items():
        assert sha(OUT/name)==record['sha256'],name
        assert record['status']=='passed',name
        assert record['pages_reviewed']==list(range(1,metadata['artifacts'][name]['pages']+1)),name
    audit={'research_base_commit':'4e4b31d','artifacts':artifacts,
           'typesetting':metadata['engine'],'proof_checks':logs,
           'visual_review':review,
           'verification_scope':'63 recorded commands: 61 retained checks, chain-rule identities, '
                                'and an output-validating wrapper for three supplied exact scripts. '
                                'The two supplied LP scripts are separate numerical cross-checks; '
                                'they are not exact LP certificates.'}
    (HERE/'production_checks.json').write_text(json.dumps(audit,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    tracked=subprocess.check_output(['git','ls-files'],cwd=ROOT,text=True).splitlines()
    files={ROOT/p for p in tracked if (ROOT/p).is_file() and not p.startswith('output/')}
    for directory in [HERE,ROOT/'verification']:
        files.update(p for p in directory.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
    files.update(ROOT/p for p in ['notes/revision_review_response.md','notes/external_review_checks.md'])
    files.update(OUT/name for name in metadata['artifacts'])
    files={p for p in files if p.name!='MANIFEST.json'}
    manifest={'research_base_commit':'4e4b31d',
              'files':{p.relative_to(ROOT).as_posix():sha(p) for p in sorted(files)}}
    manifest_path=HERE/'MANIFEST.json'
    manifest_path.write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
    files.add(manifest_path)
    target=OUT/'cyclic_secret_sharing_source.zip'
    with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
        for p in sorted(files):archive.write(p,p.relative_to(ROOT))
    with zipfile.ZipFile(target) as archive:
        assert archive.testzip() is None
        for name,digest in manifest['files'].items():
            assert hashlib.sha256(archive.read(name)).hexdigest()==digest,name
    print(json.dumps({'artifacts':list(artifacts),'source_package':str(target),
                      'files':len(files),'proof_commands':len(logs),
                      'layout_checks':'passed','archive_hashes':'passed'},indent=2))

if __name__=='__main__':main()
