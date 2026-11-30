#!/usr/bin/env python3
"""Measure retention observations with explicit units; no causal verdict. Based on Jake Schincariol (MIT)."""
import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys


def key(text):
    return re.sub(r'[^a-z0-9]', '', text.lower())


def infer_axis(header):
    k = key(header)
    if 'ratio' in k:
        return 'ratio'
    if '%' in header or 'percent' in k:
        return 'percent'
    if any(x in k for x in ['seconds', 'timestamp', 'elapsedtime', 'timecode']):
        return 'seconds'
    return None


def value(text):
    n = float(text.strip().removesuffix('%').replace(',', ''))
    if not math.isfinite(n) or n < 0:
        raise ValueError('all data points must be finite and nonnegative')
    return n


def load_csv(path, axis, values, duration):
    rows = list(csv.reader(Path(path).read_text(encoding='utf-8-sig').splitlines()))
    rows = [r for r in rows if any(c.strip() for c in r)]
    if not rows or len(rows[0]) < 2:
        raise ValueError('CSV needs position and retention columns')
    try:
        # Detect numeric syntax separately; invalid numeric values must reach validation.
        for cell in rows[0][:2]:
            float(cell.strip().removesuffix('%').replace(',', ''))
        header, data = [], rows
    except ValueError:
        header, data = rows[0], rows[1:]
    xi, yi = 0, 1
    if header:
        for i, name in enumerate(header):
            k = key(name)
            if any(x in k for x in ['elapsedvideotime', 'position', 'seconds', 'timestamp', 'timecode']):
                xi = i
            if any(x in k for x in ['retention', 'audiencewatch']):
                yi = i
    if xi == yi:
        raise ValueError('could not identify distinct position and retention columns')
    axis = infer_axis(header[xi]) if axis == 'auto' and header else (None if axis == 'auto' else axis)
    if values == 'auto':
        label = header[yi] if header else ''
        k = key(label)
        values = 'ratio' if 'ratio' in k else 'percent' if '%' in label or 'percent' in k else None
    if axis is None:
        raise ValueError('ambiguous position axis; pass --axis seconds, percent or ratio')
    if values is None:
        raise ValueError('ambiguous retention values; pass --values percent or ratio')
    if axis != 'seconds' and duration is None:
        raise ValueError('--duration in seconds is required for percent/ratio position axes')
    points = []
    for n, row in enumerate(data, 2 if header else 1):
        if len(row) <= max(xi, yi):
            raise ValueError(f'CSV row {n} has missing columns')
        try:
            x, y = value(row[xi]), value(row[yi])
        except ValueError as e:
            raise ValueError(f'CSV row {n}: {e}') from e
        if axis == 'ratio' and x > 1 or axis == 'percent' and x > 100:
            raise ValueError('position is outside its declared axis range')
        t = x if axis == 'seconds' else x * duration / (100 if axis == 'percent' else 1)
        if duration is not None and t > duration + 0.001:
            raise ValueError('position exceeds declared video duration')
        points.append((t, y * (100 if values == 'ratio' else 1)))
    points.sort()
    if len(points) < 2 or any(a[0] == b[0] for a, b in zip(points, points[1:])):
        raise ValueError('need at least two points with distinct timestamps')
    return points, axis, values


def interpolate(points, t):
    if t < points[0][0] or t > points[-1][0]:
        return None
    for x, y in points:
        if x == t:
            return y
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if x0 < t < x1:
            return y0 + (y1 - y0) * (t - x0) / (x1 - x0)
    return None


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('file')
    p.add_argument('--duration', type=float)
    p.add_argument('--axis', choices=['auto', 'seconds', 'percent', 'ratio'], default='auto')
    p.add_argument('--values', choices=['auto', 'percent', 'ratio'], default='auto')
    p.add_argument('--transcript')
    p.add_argument('--json', action='store_true')
    a = p.parse_args()
    if a.duration is not None and (not math.isfinite(a.duration) or a.duration <= 0):
        p.error('--duration must be finite and positive')
    try:
        points, axis, values = load_csv(a.file, a.axis, a.values, a.duration)
        cues = []
        if a.transcript:
            sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'yt-edit'))
            from deadair import load
            cues = load(a.transcript)
    except (OSError, ValueError, TypeError, KeyError) as e:
        p.error(str(e))
    start, at30 = interpolate(points, 0), interpolate(points, 30)
    intervals = []
    for (t0, y0), (t1, y1) in zip(points, points[1:]):
        if y0 > y1:
            intervals.append({'from_seconds': round(t0, 3), 'to_seconds': round(t1, 3),
                              'change_pp': round(y0 - y1, 3),
                              'rate_pp_per_second': round((y0 - y1) / (t1 - t0), 4),
                              'transcript_context': ' '.join(t for s, e, t in cues if s <= t1 and e >= t0)[:240]})
    intervals.sort(key=lambda x: x['rate_pp_per_second'], reverse=True)
    out = {'points': len(points), 'axis': axis, 'values': values, 'start': start, 'end': points[-1][1],
           'retention_at_30s': round(at30, 3) if at30 is not None else None,
           'opening_change_pp': round(start - at30, 3) if start is not None and at30 is not None else None,
           'largest_decline_intervals': intervals[:5],
           'limitation': 'Descriptive intervals, not exact viewer exit times or causal diagnoses. No universal healthy threshold. Missing spans are not extrapolated; retention can exceed 100%.'}
    if a.json:
        print(json.dumps(out, indent=2))
    else:
        print(json.dumps(out, indent=2))
        print('Compare the actual edit, promise, audience and traffic source before proposing an experiment.')


if __name__ == '__main__':
    main()
