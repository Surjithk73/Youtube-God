#!/usr/bin/env python3
"""Suggest transcript edit candidates; never edit media. Based on Jake Schincariol (MIT)."""
import argparse
import html
import json
import math
from pathlib import Path
import re
import sys

FILLER_ONLY = re.compile(r'^[\s,.-]*((um+|uh+|er+|ah+|so|okay|ok|right|yeah|like|anyway|basically|actually|you know|i mean)[\s,.-]*)+$', re.I)


def parse_ts(text):
    parts = text.strip().replace(',', '.').split(':')
    return sum(float(v) * 60 ** i for i, v in enumerate(reversed(parts)))


def load(path):
    raw = Path(path).read_text(encoding='utf-8-sig')
    if Path(path).suffix.lower() == '.json':
        data = json.loads(raw)
        segs = data if isinstance(data, list) else data.get('segments', [])
        cues = [(float(s['start']), float(s['end']), str(s.get('text') or '').strip()) for s in segs]
    else:
        cues = []
        for block in re.split(r'\n\s*\n', raw.replace('\r\n', '\n')):
            lines = block.splitlines()
            for i, line in enumerate(lines):
                m = re.match(r'\s*([\d:.,]+)\s*-->\s*([\d:.,]+)', line)
                if m:
                    text = ' '.join(lines[i + 1:]).strip()
                    text = html.unescape(re.sub(r'<[^>]+>', '', text))
                    cues.append((parse_ts(m[1]), parse_ts(m[2]), text))
                    break
    if any(not math.isfinite(s) or not math.isfinite(e) or s < 0 or e <= s for s, e, _ in cues):
        raise ValueError('cue timestamps must be finite, nonnegative and end after start')
    return sorted((s, e, t) for s, e, t in cues if t.strip())


def union_seconds(intervals):
    merged = []
    for s, e in sorted(intervals):
        if merged and s <= merged[-1][1]:
            merged[-1][1] = max(e, merged[-1][1])
        else:
            merged.append([s, e])
    return sum(e - s for s, e in merged)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('file')
    p.add_argument('--floor', type=float, default=0.45)
    p.add_argument('--preserve-pauses', action='store_true')
    p.add_argument('--language', default='en')
    p.add_argument('--json', action='store_true')
    a = p.parse_args()
    if not math.isfinite(a.floor) or a.floor < 0:
        p.error('--floor must be finite and nonnegative')
    try:
        cues = load(a.file)
        if not cues:
            p.error('no timestamped cues found')
    except (OSError, ValueError, KeyError, TypeError) as e:
        p.error(str(e))
    cuts, previous_speech, covered_end = [], None, None
    english = a.language.lower().split('-')[0] == 'en'
    for i, (s, e, t) in enumerate(cues):
        filler = english and bool(FILLER_ONLY.fullmatch(t))
        if filler:
            cuts.append({'kind': 'FILLER_CANDIDATE', 'start': s, 'end': e, 'why': t})
        if covered_end is not None and not a.preserve_pauses and s - covered_end > a.floor:
            cuts.append({'kind': 'PAUSE_CANDIDATE', 'start': covered_end + a.floor / 2,
                         'end': s - a.floor / 2, 'why': 'Review for emotional, musical, demonstration or visual purpose.'})
        covered_end = max(covered_end, e) if covered_end is not None else e
        if not filler:
            norm = lambda x: re.findall(r'\w+', x.casefold(), re.UNICODE)[:5]
            if previous_speech and len(norm(t)) >= 3 and norm(t) == norm(previous_speech[2]):
                cuts.append({'kind': 'REPEAT_CANDIDATE', 'start': previous_speech[0],
                             'end': previous_speech[1], 'why': 'Repeated opening; may be intentional rhetorical repetition.'})
            previous_speech = (s, e, t)
    cuts = sorted((c for c in cuts if c['end'] > c['start']), key=lambda c: c['start'])
    duration = max(e for _, e, _ in cues)
    removed = union_seconds((c['start'], c['end']) for c in cuts)
    out = {'source': a.file, 'cue_count': len(cues), 'duration': duration, 'cuts': cuts,
           'removed': round(removed, 3), 'out': round(duration - removed, 3), 'requires_review': True,
           'limitation': 'Candidate intervals, not approved cuts. Runtime uses transcript end, not full media duration. English filler matching only.'}
    if a.json:
        print(json.dumps(out, indent=2))
    else:
        sys.stdout.reconfigure(encoding='utf-8')
        for c in cuts:
            print(f"{c['kind']} {c['start']:.3f}-{c['end']:.3f}: {c['why']}")
        print(f"Review {len(cuts)} candidates; unique potential removal {removed:.3f}s. No media was changed.")


if __name__ == '__main__':
    main()
