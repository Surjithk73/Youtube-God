"""Observable regression checks for adapted upstream CLI tools; no network."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class ToolTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def file(self, name, text):
        p = Path(self.tmp.name) / name
        p.write_text(text, encoding="utf-8")
        return str(p)

    def run_tool(self, skill, script, *args, ok=True):
        r = subprocess.run([sys.executable, str(ROOT / 'skills' / skill / script), *map(str, args)],
                           capture_output=True, text=True, encoding="utf-8")
        if ok:
            self.assertEqual(r.returncode, 0, r.stderr + r.stdout)
            return json.loads(r.stdout)
        self.assertNotEqual(r.returncode, 0, r.stdout)
        return r

    def test_narrative_hook_has_no_predictive_verdict(self):
        rows = self.run_tool('yt-script', 'hookscore.py', '--hook',
                             'Every Sunday Daniel planned a new life. By Tuesday, he hid the notebook.',
                             '--style', 'narrative', '--json')
        self.assertNotIn('verdict', rows[0])
        self.assertNotIn('score', rows[0])
        self.assertFalse(any('say you' in x.lower() for x in rows[0]['review']))

    def test_non_english_hook_is_not_english_scored(self):
        rows = self.run_tool('yt-script', 'hookscore.py', '--hook', 'कल से शुरू करूँगा, उसने फिर कहा।',
                             '--language', 'hi', '--json')
        self.assertIsNone(rows[0]['english_signals'])
        self.assertNotIn('verdict', rows[0])

    def test_title_needs_neither_number_nor_performance_score(self):
        rows = self.run_tool('yt-package', 'title.py', '--title', 'The Notebook He Never Opened', '--json')
        self.assertNotIn('score', rows[0])
        self.assertFalse(any('no-number' in str(x) for x in rows[0]['issues']))

    def test_title_reports_actual_limit(self):
        rows = self.run_tool('yt-package', 'title.py', '--title', 'a' * 101, '--json')
        self.assertTrue(any(x['code'] == 'length' for x in rows[0]['issues']))

    def test_retention_short_seconds_axis_stays_seconds(self):
        p = self.file('ret.csv', 'seconds,retention_percent\n0,100\n5,95\n10,90\n15,85\n20,80\n25,75\n30,70\n35,65\n')
        r = self.run_tool('yt-retention', 'retention.py', p, '--json')
        self.assertEqual(r['axis'], 'seconds')
        self.assertEqual(r['retention_at_30s'], 70)
        self.assertEqual(r['opening_change_pp'], 30)
        self.assertNotIn('verdict', r)
        self.assertNotIn('health_classification', r)

    def test_retention_ratio_export_converts_both_axes(self):
        p = self.file('ratio.csv', 'elapsedVideoTimeRatio,audienceWatchRatio\n0,1\n0.1,0.9\n0.2,0.8\n0.3,0.7\n0.4,0.65\n0.5,0.6\n0.8,0.5\n1,0.4\n')
        r = self.run_tool('yt-retention', 'retention.py', p, '--duration', 100, '--json')
        self.assertEqual(r['retention_at_30s'], 70)
        self.assertEqual(r['end'], 40)

    def test_retention_does_not_extrapolate_missing_opening(self):
        p = self.file('partial.csv', 'seconds,retention_percent\n40,80\n50,75\n60,70\n')
        r = self.run_tool('yt-retention', 'retention.py', p, '--json')
        self.assertIsNone(r['opening_change_pp'])

    def test_retention_ambiguous_axes_require_input(self):
        p = self.file('unknown.csv', '0,100\n5,90\n10,80\n15,70\n20,60\n25,50\n30,40\n35,30\n')
        r = self.run_tool('yt-retention', 'retention.py', p, '--json', ok=False)
        self.assertIn('axis', (r.stderr + r.stdout).lower())

    def test_retention_duplicate_and_nan_points_rejected(self):
        for data in ['0,100\n0,90\n10,80\n', '0,100\n5,nan\n10,80\n']:
            with self.subTest(data=data):
                p = self.file('bad.csv', 'seconds,retention_percent\n' + data)
                self.run_tool('yt-retention', 'retention.py', p, '--json', ok=False)

    def test_retention_rejects_nonfinite_first_data_row_without_header(self):
        p = self.file('nan-first.csv', '0,nan\n5,90\n10,80\n')
        self.run_tool('yt-retention', 'retention.py', p, '--axis', 'seconds',
                      '--values', 'percent', '--json', ok=False)

    def test_edit_accepts_json_list_and_preserves_numeric_speech(self):
        p = self.file('list.json', json.dumps([{'start': 0, 'end': 2, 'text': 'Five years passed.'},
                                               {'start': 4, 'end': 5, 'text': '5'}]))
        r = self.run_tool('yt-edit', 'deadair.py', p, '--json')
        self.assertEqual(r['cue_count'], 2)
        self.assertTrue(r['requires_review'])

    def test_edit_preserves_intentional_pauses_when_requested(self):
        p = self.file('pause.srt', '1\n00:00:00,000 --> 00:00:02,000\nHe waited.\n\n2\n00:00:08,000 --> 00:00:10,000\nThen he opened it.\n')
        r = self.run_tool('yt-edit', 'deadair.py', p, '--preserve-pauses', '--json')
        self.assertEqual(r['cuts'], [])

    def test_edit_overlapping_cues_do_not_create_false_silence(self):
        p = self.file('overlap.json', json.dumps([
            {'start': 0, 'end': 100, 'text': 'Continuous speech'},
            {'start': 1, 'end': 2, 'text': 'Second speaker'},
            {'start': 10, 'end': 11, 'text': 'Third speaker'}]))
        r = self.run_tool('yt-edit', 'deadair.py', p, '--json')
        self.assertEqual(r['cuts'], [])

    def test_edit_overlapping_candidates_count_unique_time(self):
        p = self.file('repeat.json', json.dumps({'segments': [
            {'start': 0, 'end': 2, 'text': 'This is the beginning'},
            {'start': 2, 'end': 4, 'text': 'This is the beginning'},
            {'start': 4, 'end': 6, 'text': 'This is the beginning'}]}))
        r = self.run_tool('yt-edit', 'deadair.py', p, '--json')
        self.assertLessEqual(r['removed'], r['duration'])
        self.assertEqual(r['removed'], 4)
        self.assertTrue(r['requires_review'])

    def test_chapters_validate_serialized_integer_timestamps(self):
        cues = [{'start': t, 'end': t + 1, 'text': 'A distinct chapter about habits.'}
                for t in [0, 3, 6, 10.9, 15, 21.1, 25, 30.2, 33]]
        p = self.file('chapter.json', json.dumps(cues))
        r = self.run_tool('yt-chapters', 'chapters.py', p, '--target', 4, '--json')
        starts = [int(c['start']) for c in r['chapters']]
        self.assertTrue(r['valid'])
        self.assertTrue(all(b - a >= 10 for a, b in zip(starts, starts[1:])))
        self.assertTrue(all(c['seconds'] >= 10 for c in r['chapters']))

    def test_swipe_does_not_mix_known_formats_or_impute_missing_views(self):
        rows = [{'channel': 'A', 'title': str(i), 'views': v, 'format': 'long'}
                for i, v in enumerate([100, 100, 100, 500])]
        rows += [{'channel': 'A', 'title': 'short', 'views': 50000, 'format': 'shorts'},
                 {'channel': 'A', 'title': 'missing', 'format': 'long'}]
        p = self.file('videos.json', json.dumps(rows))
        r = self.run_tool('yt-viral', 'swipe.py', p, '--min', 2, '--json')
        self.assertEqual([v['title'] for v in r['outliers']], ['3'])
        self.assertEqual(r['outliers'][0]['median'], 100)
        self.assertEqual(r['skipped_rows'], 1)


if __name__ == '__main__':
    unittest.main()
