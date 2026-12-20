import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from catalog import ROOT, catalog, select
from dependencies import detect, guidance, requirements


class DependencyTests(unittest.TestCase):
    def test_all_declarations(self):
        names = [p.parent.name for p in ROOT.glob('skills/*/SKILL.md')]
        deps = requirements(ROOT, names)
        self.assertEqual([k for k, v in deps.items() if v['level'] == 'required'], ['git'])
        for item in ('codegraph', 'obsidian', 'mnemosyne'):
            self.assertEqual(deps[item]['level'], 'optional')

    def test_scope(self):
        _, roles = catalog()
        for role in ('personal-assistant', 'generalist'):
            self.assertFalse(requirements(ROOT, select(roles, [role])['required']))
        selected = select(roles, ['software-engineer', 'code-reviewer'])['required']
        self.assertEqual(requirements(ROOT, selected)['git']['skills'], ['implement-ticket', 'review-pr'])

    def test_reject_recipes_and_optional_promotion(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'skills' / 'test' / 'dependencies.json'
            path.parent.mkdir(parents=True)
            for data in [{'install': ['command']}, {'optional': ['shell']}, {'required': ['codegraph']}]:
                path.write_text(json.dumps(data))
                with self.assertRaises(ValueError):
                    requirements(Path(tmp), ['test'])

    @patch('dependencies.subprocess.check_output')
    def test_integration_states(self, output):
        output.return_value = b'[{"name":"CodeGraphContext","enabled":false}]'
        result = detect('codegraph', 'Linux')
        self.assertIn('disabled', result.values())
        self.assertIn('no reinstall', guidance('codegraph', 'Linux', result))
        output.return_value = b'[]'
        self.assertIn('not listed', detect('mnemosyne', 'Linux').values())
        output.side_effect = FileNotFoundError
        self.assertIn('unverified', detect('mnemosyne', 'Linux').values())

    def test_no_tools(self):
        for role, expected in [('software-engineer', 1), ('machine-owner', 0), ('personal-assistant', 0)]:
            check = subprocess.run([sys.executable, '-B', ROOT / 'dependencies.py', '--role', role],
                                   env={'PATH': ''}, capture_output=True, text=True)
            self.assertEqual(check.returncode, expected, check.stderr)
            self.assertIn('dependencies', json.loads(check.stdout))

    def test_platform_guidance(self):
        for system, text in [('Linux', 'distribution'), ('Darwin', 'macOS'), ('Windows', 'Windows')]:
            self.assertIn(text, guidance('git', system, {'cli': 'missing from PATH'}))
