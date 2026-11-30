#!/usr/bin/env python3
"""Validate bundle discovery, routes, local references and Python syntax without executing helpers."""
import argparse
import ast
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]


def validate(skills):
    errors = []
    entrypoints = list(skills.glob('*/SKILL.md'))
    registry_path = skills / 'youtube-god/commands.json'
    try:
        registry = json.loads(registry_path.read_text(encoding='utf-8'))
    except (OSError, ValueError) as e:
        return {'skills': len(entrypoints), 'commands': 0, 'errors': [str(e)]}
    commands = registry['commands']
    expected = {c['command'] for c in commands} | {'youtube-god'}
    actual = {p.parent.name for p in entrypoints}
    if expected != actual:
        errors.append(f'Entry point mismatch: missing {sorted(expected - actual)}; extra {sorted(actual - expected)}')
    aliases = []
    for command in commands:
        if not (skills / 'youtube-god' / command['reference']).is_file():
            errors.append('Missing command reference: ' + command['reference'])
        aliases.extend(command['aliases'])
    if len(set(aliases)) != len(aliases):
        errors.append('Ambiguous command aliases')
    for entry in entrypoints:
        text = entry.read_text(encoding='utf-8')
        front = re.match(r'\A---\n(.*?)\n---\n', text, re.S)
        if not front:
            errors.append(f'{entry}: missing frontmatter')
            continue
        name = re.search(r'^name:\s*(.+)$', front[1], re.M)
        desc = re.search(r'^description:\s*(.+)$', front[1], re.M)
        if not name or name[1].strip() != entry.parent.name:
            errors.append(f'{entry}: name does not match directory')
        if not desc or len(desc[1]) > 1024:
            errors.append(f'{entry}: missing/oversized description')
        if not re.fullmatch(r'[a-z0-9-]{1,64}', entry.parent.name):
            errors.append(f'{entry}: invalid skill name')
        metadata = entry.parent / 'agents/openai.yaml'
        if not metadata.is_file() or '$' + entry.parent.name not in metadata.read_text(encoding='utf-8'):
            errors.append(f'{entry}: missing matching Codex UI metadata')
    # Validate active documentation only. The supplementary upstream formula text is reference data.
    for md in skills.rglob('*.md'):
        for match in re.finditer(r'\[[^\]]*\]\(([^)]+)\)', md.read_text(encoding='utf-8')):
            link = match[1].strip('<>')
            if re.match(r'[a-zA-Z][a-zA-Z0-9+.-]*:', link) or link.startswith('#'):
                continue
            path = unquote(link.split('#')[0])
            if path and not (md.parent / path).exists():
                errors.append(f'{md}: broken relative reference {link}')
    for p in skills.rglob('*.py'):
        try:
            ast.parse(p.read_text(encoding='utf-8'), filename=str(p))
        except SyntaxError as e:
            errors.append(str(e))
    for name in ['jake-schincariol-MIT.txt', 'roman-knox-MIT.txt', 'artem-novitckii-MIT.txt']:
        p = skills / 'youtube-god/licenses' / name
        if not p.is_file() or 'Permission is hereby granted' not in p.read_text(encoding='utf-8'):
            errors.append('Missing complete licence: ' + name)
    return {'skills': len(entrypoints), 'commands': len(commands), 'errors': errors}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--skills', type=Path, default=ROOT / 'skills')
    p.add_argument('--json', action='store_true')
    a = p.parse_args()
    result = validate(a.skills.resolve())
    print(json.dumps(result, indent=2))
    return 1 if result['errors'] else 0


if __name__ == '__main__':
    sys.exit(main())
