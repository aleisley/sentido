import json
import tempfile
import unittest
from pathlib import Path

from catalog import ROOT, catalog, select


class CatalogTests(unittest.TestCase):
    def test_everyday_role_does_not_pull_engineering(self):
        domains, roles = catalog()
        for name in ('personal-assistant', 'generalist'):
            self.assertFalse(set(roles[name]['required']).intersection(domains['engineering']))
            self.assertIn('explain', roles[name]['required'])

    def test_overlapping_roles(self):
        domains, roles = catalog()
        self.assertIn('plan-feature', domains['project-management'])
        self.assertIn('plan-feature', domains['engineering'])
        result = select(roles, ['software-engineer', 'code-reviewer'])
        self.assertEqual(result['required'].count('validate-change'), 1)
        self.assertIn('review-pr', result['required'])
        self.assertNotIn('review-pr', result['optional'])

    def test_presets_resolve(self):
        _, roles = catalog()
        for path in ROOT.glob('environments/*.example.json'):
            for agent in json.loads(path.read_text())['agents'].values():
                self.assertTrue(select(roles, agent['roles'])['required'])

    def test_missing_reference(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'core').mkdir()
            (root / 'core/skills.json').write_text('["missing"]')
            with self.assertRaisesRegex(ValueError, 'missing skill'):
                catalog(root)
