"""Integration checks for portable installation and a complete distributable."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]


class PackageTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.project = Path(self.tmp.name) / 'project with spaces'

    def tool(self, name, *args):
        return subprocess.run([sys.executable, str(ROOT / 'tools' / name), *map(str, args)],
                              capture_output=True, text=True, encoding='utf-8')

    def test_complete_package_has_resolvable_routes_and_references(self):
        r = self.tool('validate.py', '--json')
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        result = json.loads(r.stdout)
        self.assertEqual(result['commands'], 20)
        self.assertEqual(result['skills'], 21)
        self.assertEqual(result['errors'], [])

    def test_dry_run_does_not_create_project(self):
        r = self.tool('install.py', '--project', self.project, '--host', 'all', '--profiles', '--dry-run')
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertFalse(self.project.exists())

    def test_install_refuses_project_inside_a_source_tree(self):
        for target, options in [(ROOT / 'skills/youtube-god', []), (ROOT / 'channels', ['--profiles'])]:
            with self.subTest(target=target):
                r = self.tool('install.py', '--project', target, '--dry-run', *options)
                self.assertNotEqual(r.returncode, 0, r.stdout)
                self.assertIn('source', r.stderr.lower())

    def test_install_all_hosts_and_keep_channel_profiles_external(self):
        r = self.tool('install.py', '--project', self.project, '--host', 'all', '--profiles')
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        for location in ['.agents/skills', '.claude/skills']:
            self.assertTrue((self.project / location / 'yt-script/SKILL.md').is_file())
            self.assertTrue((self.project / location / 'youtube-god/references/hooks.md').is_file())
            self.assertFalse((self.project / location / 'youtube-god/channels').exists())
        index = json.loads((self.project / 'channels/index.json').read_text())
        self.assertIsNone(index['active_channel'])
        self.assertEqual(index['channels'], {})
        r = self.tool('validate.py', '--skills', self.project / '.agents/skills', '--json')
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_existing_skill_refuses_whole_install_before_copying(self):
        original = self.project / '.claude/skills/yt-script/SKILL.md'
        original.parent.mkdir(parents=True)
        original.write_text('DO NOT OVERWRITE', encoding='utf-8')
        r = self.tool('install.py', '--project', self.project, '--host', 'all')
        self.assertNotEqual(r.returncode, 0)
        self.assertIn('refus', r.stderr.lower())
        self.assertEqual(original.read_text(), 'DO NOT OVERWRITE')
        self.assertFalse((self.project / '.agents/skills/youtube-god').exists())

    def test_existing_profile_is_not_replaced(self):
        p = self.project / 'channels/index.json'
        p.parent.mkdir(parents=True)
        p.write_text('{"active_channel":"cooking"}', encoding='utf-8')
        r = self.tool('install.py', '--project', self.project, '--host', 'codex', '--profiles')
        self.assertNotEqual(r.returncode, 0)
        self.assertIn('refus', r.stderr.lower())
        self.assertEqual(json.loads(p.read_text())['active_channel'], 'cooking')
        self.assertFalse((self.project / '.agents/skills/youtube-god').exists())

    def test_zip_contains_whole_bundle_not_cache_or_pristine_archives(self):
        out = Path(self.tmp.name) / 'YouTube-God.zip'
        r = self.tool('package.py', '--out', out)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        with zipfile.ZipFile(out) as z:
            names = z.namelist()
            self.assertIn('YouTube-God/skills/youtube-god/SKILL.md', names)
            self.assertIn('YouTube-God/skills/yt-script/hookscore.py', names)
            self.assertIn('YouTube-God/channels/index.json', names)
            self.assertIn('YouTube-God/skills/youtube-god/licenses/roman-knox-MIT.txt', names)
            self.assertFalse(any('__pycache__' in n or n.endswith('.zip') for n in names))

    def test_zip_excludes_git_metadata_and_local_installations(self):
        source = Path(self.tmp.name) / 'source'
        shutil.copytree(ROOT, source, ignore=shutil.ignore_patterns(
            '.git', '.agents', '.claude', '__pycache__', 'dist'))
        private_files = ['.git/config', '.agents/skills/private/SKILL.md',
                         '.claude/skills/private/SKILL.md', '.env', 'dist/old.txt']
        for name in private_files:
            target = source / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text('LOCAL-ONLY-FIXTURE', encoding='utf-8')
        out = Path(self.tmp.name) / 'clean.zip'
        r = subprocess.run([sys.executable, str(source / 'tools/package.py'), '--out', str(out)],
                           capture_output=True, text=True, encoding='utf-8')
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        with zipfile.ZipFile(out) as z:
            for name in private_files:
                self.assertNotIn('YouTube-God/' + name, z.namelist())


if __name__ == '__main__':
    unittest.main()
