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

    def test_librarian_curation(self):
        domains, roles = catalog()
        self.assertIn('curate-knowledge', domains['research'])
        plan = select(roles, ['librarian', 'librarian'])
        self.assertEqual(plan['required'].count('curate-knowledge'), 1)
        self.assertIn('explain', plan['required'])
        self.assertNotIn('curate-knowledge', select(roles, ['researcher'])['required'])

    def test_external_scope_and_repeat(self):
        _, roles = catalog()
        for name in roles.keys() - {'librarian'}:
            self.assertNotIn('external', select(roles, [name]))
        plan = select(roles, ['librarian'])
        self.assertEqual(plan, select(roles, ['librarian', 'researcher', 'librarian']))
        self.assertEqual(plan['external'], {
            'required': [{'id': 'official/research/llm-wiki', 'policy': 'setup-approval'}],
            'optional': [{'id': 'builtin/obsidian', 'policy': 'check-only'}],
        })

    def test_required_wins_across_roles(self):
        _, roles = catalog()
        roles['extra'] = {'required': [], 'optional': [], 'external': {
            'required': ['builtin/obsidian'], 'optional': ['official/research/llm-wiki']}}
        plan = select(roles, ['extra', 'librarian'])['external']
        self.assertEqual(len(plan['required']), 2)
        self.assertEqual(plan['optional'], [])

    def test_untrusted_or_invalid_external(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'core').mkdir()
            (root / 'core/skills.json').write_text('[]')
            (root / 'roles').mkdir()
            wiki = 'official/research/llm-wiki'
            for external in [None, {'install': 'command'},
                             {'required': [wiki, wiki], 'optional': []},
                             {'required': [wiki], 'optional': [wiki]},
                             {'required': ['official/other/llm-wiki'], 'optional': []}]:
                (root / 'roles/test.json').write_text(json.dumps({
                    'required': [], 'optional': [], 'external': external}))
                with self.assertRaises(ValueError):
                    catalog(root)
