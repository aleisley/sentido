import json
from pathlib import Path
import tempfile
import unittest

from librarian import provision


class LibrarianSetup(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name).resolve()
        self.profile = root / 'home/profiles/reader'
        self.profile.mkdir(parents=True)
        (self.profile / 'profile.yaml').touch()
        self.identity = self.profile / 'SOUL.md'
        self.identity.write_text('Keep this')
        self.vault = root / 'New Wiki'
        self.registry = self.profile / 'vaults.json'

    def test_preview_create_repeat(self):
        preview = provision(self.profile, self.vault, create=True)
        self.assertTrue(preview['append_identity'])
        self.assertFalse(self.vault.exists())
        self.assertFalse(self.registry.exists())
        self.assertEqual(self.identity.read_text(), 'Keep this')
        provision(self.profile, self.vault, create=True, apply=True)
        self.assertIn(str(self.registry), self.identity.read_text())
        self.assertTrue(self.identity.read_text().startswith('Keep this'))
        data = json.loads(self.registry.read_text())
        self.assertEqual(data['vaults'][data['active']], {
            'path': str(self.vault), 'sources': [], 'schedule': None})
        self.assertEqual(provision(self.profile, self.vault, create=True, apply=True),
                         {'create': [], 'append_identity': False, 'apply': True})

    def test_connect_preserves_existing_notes(self):
        self.vault.mkdir()
        for name in ('index.md', 'SCHEMA.md', 'log.md'):
            (self.vault / name).write_text('owner notes')
        with self.assertRaises(ValueError):
            provision(self.profile, self.vault, create=True, apply=True)
        provision(self.profile, self.vault, apply=True)
        self.assertEqual([p.read_text() for p in self.vault.iterdir()], ['owner notes'] * 3)
        with self.assertRaises(ValueError):
            provision(self.profile, self.vault.with_name('other'), create=True, apply=True)

    def test_conflict_before_writes(self):
        skill = self.profile / 'skills/research/collect-sources/SKILL.md'
        skill.parent.mkdir(parents=True)
        skill.write_text('local skill')
        with self.assertRaises(ValueError):
            provision(self.profile, self.vault, create=True, apply=True)
        self.assertEqual(skill.read_text(), 'local skill')
        self.assertFalse(self.vault.exists())
        self.assertFalse(self.registry.exists())

    def test_reject_incomplete_or_nested_vault(self):
        self.vault.mkdir()
        with self.assertRaises(ValueError):
            provision(self.profile, self.vault, apply=True)
        with self.assertRaises(ValueError):
            provision(self.profile, self.profile / 'wiki', create=True, apply=True)
        (self.vault / '.git').mkdir()
        with self.assertRaises(ValueError):
            provision(self.profile, self.vault / 'wiki', create=True, apply=True)
        self.assertFalse(self.registry.exists())
