from pathlib import Path
import re
import unittest

from tools.skills import SOURCE


class WorkflowTests(unittest.TestCase):
    def test_explicit_closeout(self):
        for name in ('task-wrap-up', 'task-vkk', 'task-pvkk'):
            with self.subTest(name=name):
                folder = SOURCE / name
                header = (folder / 'SKILL.md').read_text(encoding='utf-8').split('---', 2)[1]
                self.assertIn('disable-model-invocation: true', header.splitlines())
                policy = (folder / 'agents/openai.yaml').read_text(encoding='utf-8')
                self.assertIn('policy:\n  allow_implicit_invocation: false', policy)

    def test_chain_and_materials(self):
        for name, targets in {
            'task-wrap-up': ['templates/handoff.md', 'templates/project-policy.md'],
            'task-vkk': ['skills/task-wrap-up/SKILL.md'],
            'task-pvkk': ['skills/task-vkk/SKILL.md', 'templates/continuation.md'],
            'collaborative-development': ['templates/handoff.md', 'workflows/AGENTS-RU.md'],
        }.items():
            file = SOURCE / name / 'SKILL.md'
            links = re.findall(r'\]\(([^)#\s]+)', file.read_text(encoding='utf-8'))
            resolved = {(file.parent / link).resolve(strict=True) for link in links if '://' not in link}
            for target in targets:
                with self.subTest(name=name, target=target):
                    self.assertIn(SOURCE.parent / target, resolved)
