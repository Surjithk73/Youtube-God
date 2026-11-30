#!/usr/bin/env python3
"""Rank observed within-channel outliers in comparable groups. Based on Jake Schincariol (MIT)."""
import argparse
import json
import math
from pathlib import Path
import statistics
import sys


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('file')
    p.add_argument('--min', type=float, default=2.0, dest='minimum')
    p.add_argument('--format', help='Filter an explicit format field; duration does not determine Shorts status')
    p.add_argument('--json', action='store_true')
    a = p.parse_args()
    if not math.isfinite(a.minimum) or a.minimum < 0:
        p.error('--min must be finite and nonnegative')
    try:
        data = json.loads(Path(a.file).read_text(encoding='utf-8-sig'))
        rows = data.get('videos', []) if isinstance(data, dict) else data
        if not isinstance(rows, list):
            raise ValueError('expected a list of videos or an object with a videos list')
    except (OSError, ValueError) as e:
        p.error(str(e))
    groups, skipped, warnings = {}, 0, set()
    for row in rows:
        if not isinstance(row, dict) or not row.get('channel') or row.get('views') is None:
            skipped += 1
            continue
        try:
            views = float(row['views'])
            if not math.isfinite(views) or views < 0:
                raise ValueError()
        except (ValueError, TypeError):
            skipped += 1
            continue
        fmt, age = str(row.get('format') or 'unknown'), str(row.get('age_bucket') or 'unknown')
        if a.format and fmt != a.format:
            continue
        if fmt == 'unknown':
            warnings.add('Unknown formats grouped separately; collect format metadata before comparing long videos with Shorts.')
        if age == 'unknown':
            warnings.add('Publication ages not matched; cumulative view multiples may reflect time available rather than stronger demand.')
        group = (str(row['channel']), fmt, age)
        groups.setdefault(group, []).append({**row, 'views': views})
    out, thin = [], []
    for (channel, fmt, age), vids in groups.items():
        med = statistics.median(v['views'] for v in vids)
        if len(vids) < 4 or med <= 0:
            thin.append({'channel': channel, 'format': fmt, 'age_bucket': age, 'count': len(vids),
                         'reason': 'fewer than four comparable observations or zero median'})
            continue
        for v in vids:
            multiple = v['views'] / med
            if multiple >= a.minimum:
                out.append({'channel': channel, 'format': fmt, 'age_bucket': age, 'title': v.get('title', ''),
                            'views': v['views'], 'median': med, 'sample_size': len(vids),
                            'multiple': round(multiple, 3), 'url': v.get('url', '')})
    out.sort(key=lambda v: v['multiple'], reverse=True)
    result = {'outliers': out, 'skipped_thin_channels': thin, 'skipped_rows': skipped,
              'warnings': sorted(warnings),
              'limitation': 'Observed, sample-dependent multiples; not causal explanations or predictions. Selection bias, age and traffic source remain confounders.'}
    if a.json:
        print(json.dumps(result, indent=2))
    else:
        sys.stdout.reconfigure(encoding='utf-8')
        for r in out:
            print(f"{r['multiple']}x {r['channel']} [{r['format']}] {r['title']}")
        for w in sorted(warnings):
            print('Caution: ' + w)
        print(f'{len(thin)} incomparable/thin groups; {skipped} invalid rows skipped. No virality forecast.')


if __name__ == '__main__':
    main()
