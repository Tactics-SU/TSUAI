"""Map a list of relative paths to review candidates. Never opens listed paths."""
import argparse
import json
from pathlib import Path


def validate(path):
    if (not isinstance(path, str) or not path or '\\' in path or ':' in path
            or any(part in ('', '.', '..') for part in path.split('/'))):
        raise ValueError('expected a portable repository-relative path')


def candidates(rules, paths):
    if not isinstance(rules, dict):
        raise ValueError('expected a JSON object')
    for name, roots in rules.items():
        if not name or not isinstance(roots, list) or not roots:
            raise ValueError('expected a name and a non-empty list of paths')
        for root in roots:
            validate(root)
    review = {}
    uncovered = []
    for path in sorted(set(paths)):
        validate(path)
        matched = False
        for name, roots in rules.items():
            if any(path == root or path.startswith(root + '/') for root in roots):
                review.setdefault(name, []).append(path)
                matched = True
        if not matched:
            uncovered.append(path)
    return {'review': review, 'uncovered': uncovered}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('rules', type=Path)
    parser.add_argument('changes', type=Path)
    args = parser.parse_args()
    try:
        rules = json.loads(args.rules.read_text(encoding='utf-8'))
        paths = args.changes.read_text(encoding='utf-8').splitlines()
        print(json.dumps(candidates(rules, paths), indent=2, sort_keys=True))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
