"""Audit the final PDF and assemble the local reproducibility package."""
from pathlib import Path
import hashlib,json,subprocess,zipfile
import pdfplumber
from pypdf import PdfReader

ROOT=Path(__file__).resolve().parents[1];HERE=Path(__file__).parent
OUT=ROOT/'output/pdf';PDF=OUT/'cyclic_secret_sharing_paper.pdf'

def main():
    pages=pdfplumber.open(PDF);texts=[p.extract_text() or '' for p in pages.pages]
    expected_pages=len(json.loads((HERE/'manuscript.json').read_text(encoding='utf-8'))['pages'])+1
    assert len(pages.pages)==expected_pages
    assert all(text and '\x00' not in text and '\ufffd' not in text for text in texts)
    outside=[]
    for i,p in enumerate(pages.pages):
        assert (p.width,p.height)==(612,792)
        outside += [(i+1,c['text']) for c in p.chars if c['x0']<107 or c['x1']>505 or c['top']<60 or c['bottom']>762]
    assert not outside,outside
    joined='\n'.join(texts)
    for s in ('Figure 1.','Figure 2.','Figure 3.','Table 1.','Table 2.','Table 3.','Table 4.','Table 5.','Table 6.','Table 7.','Theorem 1.','Theorem 2.','Theorem 7.','Theorem 9.','Theorem 10.','Appendix C.','Appendix D.','Appendix E.','Appendix F.','Appendix G.','Lemma 11.','Proposition 12','Proposition 13','AI assistance and manuscript status','References'):
        assert s in joined,s
    assert 'do not constitute independent human peer review' in ' '.join(joined.split())
    reader=PdfReader(PDF);fonts={};links=0
    for page in reader.pages:
        for font in page['/Resources'].get('/Font',{}).values():
            f=font.get_object();name=str(f.get('/BaseFont'))
            if '/FontDescriptor' in f:
                desc=f['/FontDescriptor'].get_object();fonts[name]=any(k in desc for k in ('/FontFile','/FontFile2','/FontFile3'))
        links+=sum(a.get_object().get('/Subtype')=='/Link' for a in page.get('/Annots',[]))
    assert fonts and all(fonts.values()) and any('TimesNewRoman' in f for f in fonts)
    assert links>=4
    proofchecks=[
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
    proofchecks.extend(json.loads((HERE/'consolidation_checks.json').read_text(encoding='utf-8')))
    import sys
    logs=[]
    for args in proofchecks:
        print('Checking: '+' '.join(args),flush=True)
        result=subprocess.run([sys.executable]+args,cwd=ROOT,text=True,encoding='utf-8',capture_output=True,check=True)
        logs.append({'command':'python '+' '.join(args),'exit_code':result.returncode,'output':result.stdout+result.stderr})
    audit={'pages':expected_pages,'page_size':'US Letter','body_font':'Times New Roman 10 pt','math_symbol_fallback':'Cambria Math, five glyphs absent from Times New Roman',
        'embedded_fonts':fonts,'external_reference_links':links,'missing_glyph_or_replacement_characters':False,'characters_outside_body_column':0,
        'visual_review':'All 32 Poppler-rendered pages reviewed in contact sheets. New local-structure pages, Appendix G, future priorities, discussion and the reference page also inspected at full resolution. Existing typography and three vector figures retained; no clipping or overlaps observed.',
        'proof_checks':logs,'research_base_commit':'ddeada1',
        'verification_scope':'18 existing principal checks plus 43 selected exact consolidation checks spanning all 15 sprints. Historical checkpoint notes retain additional checks not rerun here. No numerical discovery or new optimum is claimed.'}
    (HERE/'production_checks.json').write_text(json.dumps(audit,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    tracked=subprocess.check_output(['git','ls-files'],cwd=ROOT,text=True).splitlines()
    files={ROOT/p for p in tracked if (ROOT/p).is_file() and not p.startswith('output/')}
    files.update(p for p in HERE.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
    files.update(ROOT/p for p in ('CONSOLIDATED_RESEARCH.md','notes/consolidation_audit.md'))
    files.add(PDF)
    files={p for p in files if p.name!='MANIFEST.json'}
    manifest={'research_base_commit':audit['research_base_commit'],'files':{p.relative_to(ROOT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(files)}}
    manifest_path=HERE/'MANIFEST.json';manifest_path.write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8');files.add(manifest_path)
    target=OUT/'cyclic_secret_sharing_source.zip'
    with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for p in sorted(files):z.write(p,p.relative_to(ROOT))
    with zipfile.ZipFile(target) as z:
        assert z.testzip() is None
        for name,digest in manifest['files'].items():assert hashlib.sha256(z.read(name)).hexdigest()==digest
    print(json.dumps({'pdf':str(PDF),'source_package':str(target),'included_files':len(files),'package_bytes':target.stat().st_size,'proof_checks':'passed','layout_checks':'passed'},indent=2))

if __name__=='__main__':main()
