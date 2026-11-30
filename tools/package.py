#!/usr/bin/env python3
"""Build a portable source ZIP; excludes caches and pristine upstream archives."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import zipfile

from validate import ROOT, validate

EXCLUDED_DIRS = {'.git', '.agents', '.claude', '__pycache__', '.pytest_cache', 'dist'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out', type=Path, required=True)
    a = p.parse_args()
    report = validate(ROOT / 'skills')
    if report['errors']:
        p.error('; '.join(report['errors']))
    out = a.out.resolve()
    if out.exists():
        p.error('refusing to overwrite an existing archive; choose a new path')
    out.parent.mkdir(parents=True, exist_ok=True)
    files = [f for f in ROOT.rglob('*') if f.is_file()
             and not EXCLUDED_DIRS.intersection(f.relative_to(ROOT).parts[:-1])
             and not f.name.startswith('.env')
             and f.suffix not in {'.pyc', '.zip'} and f.resolve() != out]
    with zipfile.ZipFile(out, 'x', compression=zipfile.ZIP_DEFLATED) as z:
        for f in sorted(files):
            z.write(f, 'YouTube-God/' + f.relative_to(ROOT).as_posix())
    print(json.dumps({'archive': str(out), 'files': len(files),
                      'sha256': hashlib.sha256(out.read_bytes()).hexdigest()}, indent=2))
    return 0


if __name__ == '__main__':
    sys.exit(main())
