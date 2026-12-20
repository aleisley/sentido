from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

from report import ROOT, report


class ReportTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def test_existing_project_stays_unchanged(self):
        source = self.root / 'setup.py'
        source.write_text('raise RuntimeError("must not run")')
        before = source.read_bytes()
        result = report(self.root)
        self.assertEqual(result, report(self.root))
        self.assertEqual(result['guides'], [])
        self.assertEqual(result['practice_availability'], {'python': 'available'})
        self.assertEqual(list(self.root.iterdir()), [source])
        self.assertEqual(source.read_bytes(), before)

    def test_nested_manifests(self):
        app = self.root / 'app'
        app.mkdir()
        for name in ('tsconfig.json', 'go.mod'):
            (app / name).touch()
        data = report(self.root)
        self.assertEqual(data['practice_availability'], {'typescript': 'available', 'go': 'missing'})
        self.assertIn('AGENTS.md', report(ROOT)['guides'])

    def test_skip_links_and_dependencies(self):
        deps = self.root / 'node_modules'
        deps.mkdir()
        (deps / 'package.json').touch()
        (self.root / 'linked').symlink_to(deps, target_is_directory=True)
        (self.root / 'package.json').symlink_to(deps / 'package.json')
        self.assertFalse(report(self.root)['stack_signals'])

    def test_preset(self):
        for env in ('work', 'personal'):
            agent = report(self.root, ROOT / 'environments' / (env + '.example.json'))['agents']['coder']
            self.assertEqual(agent['roles'], ['software-engineer'])
            self.assertEqual(agent['provider'], 'unverified')

    def test_cli_bad_input(self):
        bad = self.root / 'bad.json'
        bad.write_text('do-not-print-this')
        for args in [[self.root, '--preset', bad], [self.root / 'missing']]:
            result = subprocess.run([sys.executable, ROOT / 'report.py', *args], capture_output=True)
            self.assertEqual(result.returncode, 2)
            self.assertNotIn(b'do-not-print-this', result.stderr)

    def test_catalog(self):
        readme = (ROOT / 'README.md').read_text()
        for path in (ROOT / 'skills').glob('*/SKILL.md'):
            self.assertIn(str(path.relative_to(ROOT)), readme)
            self.assertIn('name: ' + path.parent.name + chr(10), path.read_text())
        for target in re.findall(r'\]\(([^)]+)\)', readme):
            self.assertTrue((ROOT / target).is_file(), target)
