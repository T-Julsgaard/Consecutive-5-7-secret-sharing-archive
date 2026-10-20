"""Build the separate illustrated article with author email; preserve prior editions."""
from pathlib import Path
import argparse
import hashlib
import json
import os
import shutil
import subprocess

from pypdf import PdfReader

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUTPUT = ROOT / 'output/pdf/cyclic_secret_sharing_paper_illustrated_email.pdf'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tectonic')
    parser.add_argument('--offline', action='store_true')
    args = parser.parse_args()
    engine = (args.tectonic or os.environ.get('TECTONIC')
              or shutil.which('tectonic')
              or str(ROOT / 'tmp/typesetting/tectonic.exe'))
    build = ROOT / 'tmp/paper-build/illustrated-email'
    build.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env.setdefault('TECTONIC_CACHE_DIR', str(ROOT / 'tmp/typesetting/cache'))
    command = [engine, '-X', 'compile', '--untrusted', '--keep-logs',
               '--keep-intermediates', '--outdir', str(build)]
    if args.offline:
        command.append('--only-cached')
    command.append(str(HERE / 'latex/main_with_email.tex'))
    result = subprocess.run(command, cwd=HERE / 'latex', env=env,
                            text=True, encoding='utf-8', errors='replace',
                            capture_output=True)
    print(result.stdout, end='')
    if result.returncode:
        raise SystemExit(result.stderr)
    log = (build / 'main_with_email.log').read_text(encoding='utf-8', errors='replace')
    errors = [line for line in log.splitlines() if any(message in line for message in (
        'Overfull \\hbox', 'Overfull \\vbox', 'Undefined control sequence',
        'There were undefined references', 'Missing character:'))]
    if errors:
        raise SystemExit('\n'.join(errors))
    shutil.copyfile(build / 'main_with_email.pdf', OUTPUT)
    sources = [Path(__file__).resolve()]
    for directory in ('latex', 'figures'):
        sources.extend(p for p in (HERE / directory).rglob('*') if p.is_file())
    metadata = {
        'base_commit': '2c8952531a7169a6adff600825ee3e475dcbcd3c',
        'engine': subprocess.check_output([engine, '--version'], text=True).strip(),
        'output': OUTPUT.relative_to(ROOT).as_posix(),
        'sha256': sha(OUTPUT),
        'pages': len(PdfReader(OUTPUT).pages),
        'sources': {p.relative_to(ROOT).as_posix(): sha(p) for p in sorted(sources)},
        'compilation': {'overfull_boxes': 0, 'undefined_references': 0,
                        'missing_characters': 0},
    }
    (HERE / 'email_build_metadata.json').write_text(
        json.dumps(metadata, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({key: metadata[key] for key in ('output', 'sha256', 'pages')},
                     indent=2))


if __name__ == '__main__':
    main()
