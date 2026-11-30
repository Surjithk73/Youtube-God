#!/usr/bin/env python3
"""Inspect hook wording, not predicted performance. Adapted from Jake Schincariol (MIT)."""
import argparse
import json
from pathlib import Path
import re
import sys

FORMULAS = json.loads(Path(__file__).with_name('hooks.json').read_text(encoding='utf-8'))['hooks']


def panel(text, style='narrative', language='en'):
    tokens = re.findall(r"\w+(?:['’-]\w+)*", text, flags=re.UNICODE)
    english = language.lower().split('-')[0] == 'en'
    matches = [f['name'] for f in FORMULAS if english and any(re.search(p, text, re.I) for p in f['match'])]
    signals = {
        'direct_address': bool(re.search(r'\b(you|your|yourself)\b', text, re.I)),
        'number_present': bool(re.search(r'\d', text)),
        'question_mark': '?' in text,
        'contrast_word': bool(re.search(r'\b(but|until|yet|except|however)\b', text, re.I)),
    } if english else None
    review = ['Does the opening image and line fulfill the title/thumbnail promise?',
              'What specific situation, question or feeling makes the intended viewer continue?',
              'Does the body earn the promise without inventing facts or personal experience?',
              'Read aloud with the planned visuals; word count alone does not establish pacing.']
    if style == 'narrative':
        review.append('Third-person and first-person openings are valid; direct address and numbers are optional.')
    if not english:
        review.append('English pattern matching skipped. Use a fluent-language review; no quality score is assigned.')
    return {'hook': text, 'style': style, 'language': language, 'word_count': len(tokens),
            'english_signals': signals, 'possible_formula_labels': matches, 'review': review,
            'limitation': 'Wording signals only. No CTR, retention, virality prediction or winner ranking.'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('file', nargs='?', help='UTF-8 text, one hook per line')
    p.add_argument('--hook')
    p.add_argument('--style', choices=['narrative', 'direct', 'explainer', 'short'], default='narrative')
    p.add_argument('--language', default='en', help='Declared content language, not auto-detected')
    p.add_argument('--json', action='store_true')
    a = p.parse_args()
    if bool(a.hook) == bool(a.file):
        p.error('provide either --hook or a text file')
    try:
        lines = [a.hook] if a.hook else Path(a.file).read_text(encoding='utf-8-sig').splitlines()
        out = [panel(t.strip(), a.style, a.language) for t in lines if t.strip()]
        if not out:
            p.error('no hooks supplied')
    except OSError as e:
        p.error(str(e))
    if a.json:
        print(json.dumps(out, indent=2, ensure_ascii=True))
    else:
        sys.stdout.reconfigure(encoding='utf-8')
        for r in out:
            print(f"\n{r['hook']}\n{r['word_count']} words; {r['style']}; declared language {r['language']}")
            for item in r['review']:
                print('- ' + item)
        print('\nNo performance score or automatic winner. Select using the story and audience.')


if __name__ == '__main__':
    main()
