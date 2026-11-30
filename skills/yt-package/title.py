#!/usr/bin/env python3
"""Inspect a title/thumbnail pairing. Adapted from Jake Schincariol (MIT)."""
import argparse
import json
from pathlib import Path
import re
import sys

STOP = set('the a an of for to in on and or is are with your you my i this that it how what why'.split())


def check(title, thumb=None):
    title = title.strip()
    issues, notes = [], []
    if not title:
        issues.append({'code': 'empty', 'message': 'A title is required.'})
    if len(title) > 100:
        issues.append({'code': 'length', 'message': 'Over the documented 100-character title limit; verify current platform rules.'})
    if len(title) > 40:
        notes.append('Preview at actual feed sizes: truncation varies by surface, device and glyph width.')
    if thumb:
        words = lambda t: set(re.findall(r'\w+', t.casefold(), re.UNICODE)) - STOP
        shared = sorted(words(title) & words(thumb))
        if shared:
            notes.append('Shared words (' + ', '.join(shared) + '): judge whether the image adds information; repetition is not automatically wrong.')
        if len(thumb.split()) > 4:
            notes.append('Check thumbnail text at feed size; word count is a readability prompt, not a hard limit.')
    return {'title': title, 'thumbnail_text': thumb, 'chars': len(title), 'issues': issues,
            'advisories': notes, 'limitation': 'Does not inspect the thumbnail image or predict CTR. Numbers, dates and names are optional.'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('file', nargs='?')
    p.add_argument('--title')
    p.add_argument('--thumb')
    p.add_argument('--json', action='store_true')
    a = p.parse_args()
    if (a.title is None) == (a.file is None):
        p.error('provide --title or a UTF-8 titles file')
    try:
        lines = [a.title] if a.title is not None else Path(a.file).read_text(encoding='utf-8-sig').splitlines()
    except OSError as e:
        p.error(str(e))
    out = [check(t, a.thumb) for t in lines if a.title is not None or t.strip()]
    if a.json:
        print(json.dumps(out, indent=2))
    else:
        sys.stdout.reconfigure(encoding='utf-8')
        for r in out:
            print(f"\n{r['title']} ({r['chars']} characters)")
            for item in r['issues']:
                print('Issue: ' + item['message'])
            for item in r['advisories']:
                print('Review: ' + item)
        print('\nNo CTR score. Review the actual image, promise and audience fit.')


if __name__ == '__main__':
    main()
