import json
from pathlib import Path
import unittest

from tools.coverage_map import candidates


class CoverageTests(unittest.TestCase):
    def test_experiment(self):
        base = Path(__file__).resolve().parents[1] / 'experiments/drift'
        rules = json.loads((base / 'map.json').read_text(encoding='utf-8'))
        paths = (base / 'changed.txt').read_text(encoding='utf-8').splitlines()
        expected = json.loads((base / 'expected.json').read_text(encoding='utf-8'))
        self.assertEqual(candidates(rules, paths), expected)

    def test_overlapping_rules_and_boundary(self):
        rules = {'all': ['src'], 'one': ['src/a']}
        paths = ['src/a', 'src/a', 'src2/b']
        self.assertEqual(candidates(rules, paths), {
            'review': {'all': ['src/a'], 'one': ['src/a']},
            'uncovered': ['src2/b']})

    def test_invalid_paths_and_rules(self):
        for path in ['../out', '/abs', 'a//b', 'C:/temp', '.']:
            with self.subTest(path=path), self.assertRaises(ValueError):
                candidates({}, [path])
        with self.assertRaises(ValueError):
            candidates({'empty': []}, [])
