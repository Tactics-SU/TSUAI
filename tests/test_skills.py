from contextlib import redirect_stdout
from io import StringIO
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from tools.skills import run


class SkillLinks(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        folder = Path(temp.name).resolve()
        self.home = folder / 'profile'
        self.source = folder / 'Мои проекты & notes' / 'skills'
        self.link = self.home / '.agents/skills/tsuai'
        self.file = self.source / 'demo/SKILL.md'
        self.file.parent.mkdir(parents=True)
        self.file.write_text('---\nname: demo\ndescription: Example\n---\n[Guide](../../guide.md)')
        self.guide = self.source.parent / 'guide.md'
        self.guide.write_text('original')

    def call(self, action):
        with redirect_stdout(StringIO()):
            run(action, self.source, self.home, self.home / '.codex', self.home / '.pi/agent')

    def test_roundtrip(self):
        self.call('status')
        self.assertFalse(self.home.exists())
        with self.assertRaisesRegex(ValueError, 'Not linked'):
            self.call('check')
        self.call('link')
        self.call('link')
        self.call('check')
        linked = self.link / 'demo/SKILL.md'
        self.assertTrue(linked.samefile(self.file))
        self.assertTrue((linked.resolve().parent / '../../guide.md').samefile(self.guide))
        self.file.write_text('updated')
        self.assertEqual(linked.read_text(), 'updated')
        self.call('unlink')
        self.call('unlink')
        self.assertFalse(os.path.lexists(self.link))
        self.assertEqual(self.file.read_text(), 'updated')

    def test_conflict_by_declared_name(self):
        for directory in ['.agents/skills', '.codex/skills', '.pi/agent/skills']:
            with self.subTest(directory=directory):
                file = self.home / directory / 'other/SKILL.md'
                file.parent.mkdir(parents=True)
                file.write_text('---\nname: "demo"\n---\n')
                with self.assertRaisesRegex(ValueError, 'Name conflict'):
                    self.call('link')
                self.assertFalse(os.path.lexists(self.link))
                file.unlink()

    def test_occupied_path(self):
        self.link.mkdir(parents=True)
        for action in ['link', 'unlink']:
            with self.assertRaisesRegex(ValueError, 'occupied'):
                self.call(action)
        self.assertTrue(self.link.is_dir())

    def test_other_checkout_cannot_disconnect(self):
        self.call('link')
        original = self.source
        self.source = self.home.parent / 'different'
        with self.assertRaisesRegex(ValueError, 'occupied'):
            self.call('unlink')
        self.assertTrue(self.link.samefile(original))
        self.source = original
        self.call('unlink')

    def test_missing_guide(self):
        self.guide.unlink()
        with self.assertRaisesRegex(ValueError, 'Invalid local reference'):
            self.call('link')
        self.assertFalse(os.path.lexists(self.link))
