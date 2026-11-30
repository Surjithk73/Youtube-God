#!/usr/bin/env python3
"""Install the whole package into a selected project, without overwriting existing skills."""
import argparse
import json
from pathlib import Path
import shutil
import sys
import tempfile

from validate import ROOT, validate


def within(path, project):
    resolved = path.resolve()
    if not resolved.is_relative_to(project) or resolved == project:
        raise ValueError(f'destination escapes the selected project: {path}')
    return resolved


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--project', required=True, type=Path)
    p.add_argument('--host', choices=['codex', 'claude', 'antigravity', 'all'], default='codex')
    p.add_argument('--profiles', action='store_true', help='Initialize bundled channels; refuses an existing channels directory')
    p.add_argument('--dry-run', action='store_true')
    a = p.parse_args()
    result = validate(ROOT / 'skills')
    if result['errors']:
        p.error('source package is invalid: ' + '; '.join(result['errors']))
    project = a.project.resolve()
    folders = ['.agents/skills', '.claude/skills'] if a.host == 'all' else ['.claude/skills' if a.host == 'claude' else '.agents/skills']
    sources = sorted(x for x in (ROOT / 'skills').iterdir() if (x / 'SKILL.md').is_file())
    jobs = [(s, project / folder / s.name) for folder in folders for s in sources]
    if a.profiles:
        jobs.append((ROOT / 'channels', project / 'channels'))
    try:
        for source, _ in jobs:
            if project.is_relative_to(source.resolve()):
                raise ValueError(f'project must not be inside a copied source tree: {source}')
        for _, dest in jobs:
            within(dest, project)
            if dest.exists() or dest.is_symlink():
                raise ValueError(f'refusing to overwrite existing destination: {dest}')
        if a.dry_run:
            print(json.dumps({'dry_run': True, 'destinations': [str(d) for _, d in jobs]}, indent=2))
            return 0
        project.mkdir(parents=True, exist_ok=True)
        moved = []
        # Prepare every copy before exposing any installed skill. All moves/deletions are checked
        # against this explicit project root; existing destinations were refused above.
        with tempfile.TemporaryDirectory(prefix='.youtube-god-stage-', dir=project) as scratch:
            stage = Path(scratch)
            for i, (source, _) in enumerate(jobs):
                shutil.copytree(source, stage / str(i), ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
            try:
                for i, (_, dest) in enumerate(jobs):
                    within(dest, project)
                    if dest.exists() or dest.is_symlink():
                        raise ValueError(f'refusing destination created during install: {dest}')
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    (stage / str(i)).rename(dest)
                    moved.append(dest)
            except (OSError, ValueError):
                for dest in reversed(moved):
                    shutil.rmtree(within(dest, project))
                raise
        print(json.dumps({'installed': [str(d) for _, d in jobs], 'host': a.host,
                          'global_configuration_changed': False}, indent=2))
    except (OSError, ValueError) as e:
        p.error(str(e))
    return 0


if __name__ == '__main__':
    sys.exit(main())
