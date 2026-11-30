#!/usr/bin/env python3
"""Draft chapter candidates from transcript boundaries. Adapted from Jake Schincariol (MIT)."""
import argparse
import json
import math
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'yt-edit'))
from deadair import load


def mmss(t):
    t = int(t)
    h, m, s = t // 3600, (t % 3600) // 60, t % 60
    return f'{h}:{m:02d}:{s:02d}' if h else f'{m}:{s:02d}'


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('file')
    p.add_argument('--target', type=int, default=7)
    p.add_argument('--json', action='store_true')
    a = p.parse_args()
    if a.target < 1:
        p.error('--target must be positive')
    try:
        cues = load(a.file)
        if not cues:
            p.error('no cues found')
    except (OSError, ValueError, TypeError, KeyError) as e:
        p.error(str(e))
    duration = math.floor(max(e for _, e, _ in cues))
    candidates = []
    for i in range(1, len(cues)):
        before = set(re.findall(r'\w+', cues[i - 1][2].casefold()))
        after = set(re.findall(r'\w+', cues[i][2].casefold()))
        union = before | after
        shift = 1 - len(before & after) / len(union) if union else 0
        candidates.append((cues[i][0] - cues[i - 1][1] + shift, math.floor(cues[i][0])))
    starts = [0]
    for _, t in sorted(candidates, reverse=True):
        if len(starts) >= a.target:
            break
        if duration - t >= 10 and all(abs(t - old) >= 10 for old in starts):
            starts.append(t)
    starts.sort()
    chapters = []
    for i, t in enumerate(starts):
        end = starts[i + 1] if i + 1 < len(starts) else duration
        text = next((text for s, e, text in cues if e > t and s < end), 'Opening')
        chapters.append({'start': t, 'label': mmss(t), 'draft_title': text[:70], 'seconds': end - t})
    valid = len(chapters) >= 3 and all(c['seconds'] >= 10 for c in chapters)
    out = {'valid': valid, 'chapters': chapters,
           'limitation': 'Heuristic boundaries, not semantic summaries. Retitle and inspect for spoilers. Checks 00:00, 3+ entries and 10s minimum; verify current YouTube rules/eligibility.'}
    if a.json:
        print(json.dumps(out, indent=2))
    else:
        sys.stdout.reconfigure(encoding='utf-8')
        for c in chapters:
            print(c['label'] + ' ' + c['draft_title'])
        print('\nDraft chapter structure valid: ' + str(valid) + '. Retitle before use.')


if __name__ == '__main__':
    main()
