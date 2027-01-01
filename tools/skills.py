"""Connect this checkout's skills to the user discovery directory of Pi and Codex."""

import argparse
import os
from pathlib import Path
import re
import stat
import sys

SOURCE = Path(__file__).resolve().parents[1] / 'skills'


def pointer(path):
    info = path.lstat()
    return stat.S_ISLNK(info.st_mode) or (
        os.name == 'nt' and info.st_reparse_tag == stat.IO_REPARSE_TAG_MOUNT_POINT
    )


def name_of(file):
    # A conservative preflight for ordinary SKILL.md headers, not a YAML loader.
    with file.open(encoding='utf-8-sig', errors='replace') as stream:
        header = stream.read(8192).split('---', 2)
    if len(header) == 3 and not header[0].strip():
        match = re.search(r'''(?m)^name:[ \t]*['"]?([\w-]+)''', header[1])
        if match:
            return match[1]
    return file.parent.name


def installed(roots, link):
    seen = set()
    pending = list(roots)
    while pending:
        folder = pending.pop()
        if folder == link or not folder.is_dir():
            continue
        real = folder.resolve(strict=True)
        if real in seen:
            continue
        seen.add(real)
        file = folder / 'SKILL.md'
        if file.is_file():
            yield file
            continue
        pending.extend(p for p in folder.iterdir()
                       if not p.name.startswith('.') and p.name != 'node_modules' and p.is_dir())


def run(action, source, home, codex_home, pi_dir):
    root = home / '.agents' / 'skills'
    link = root / 'tsuai'
    print(f'{link} -> {source}')
    present = os.path.lexists(link)
    if present and (not pointer(link) or link.resolve(strict=True) != source):
        raise ValueError(f'occupied by a different entry: {link}')
    if action == 'unlink':
        if present:
            if link.is_symlink():
                link.unlink()
            else:
                link.rmdir()  # Windows junction only; never recurse into the target.
        print('Disconnected')
        return

    if source.is_relative_to(root.resolve()) or root.resolve().is_relative_to(source):
        raise ValueError('Keep the checkout outside the discovery directory')
    if (root / 'SKILL.md').exists():
        raise ValueError(f'A top-level SKILL.md may hide child skills in {root}')
    names = set()
    for file in sorted(source.glob('*/SKILL.md')):
        name = name_of(file)
        if name != file.parent.name or name in names or not file.resolve(strict=True).is_relative_to(source):
            raise ValueError(f'Unexpected skill name or path: {file}')
        names.add(name)
        print(f'  {name}: {file}')
        for ref in re.findall(r'\]\(([^)#\s]+)', file.read_text(encoding='utf-8')):
            if '://' in ref:
                continue
            target = (file.parent / ref).resolve()
            if not target.is_relative_to(source.parent) or not target.is_file():
                raise ValueError(f'Invalid local reference in {name}: {ref}')
    if not names:
        raise ValueError('No skills found in this checkout')
    roots = [root, codex_home / 'skills', pi_dir / 'skills']
    for file in installed(roots, link):
        if name_of(file) in names:
            raise ValueError(f'Name conflict: {file}')

    if action == 'link' and not present:
        root.mkdir(parents=True, exist_ok=True)
        if os.name == 'nt':
            # CPython's native junction primitive; no shell or elevated privileges.
            import _winapi
            if not hasattr(_winapi, 'CreateJunction'):
                raise RuntimeError('This Python build cannot create Windows junctions')
            _winapi.CreateJunction(str(source), str(link))
        else:
            link.symlink_to(source, target_is_directory=True)
        present = True
    if not present:
        if action == 'check':
            raise ValueError('Not linked; review the checkout before running link')
        print('Not linked')
        return
    for name in sorted(names):
        file = link / name / 'SKILL.md'
        if not file.samefile(source / name / 'SKILL.md'):
            raise ValueError(f'Wrong skill target: {file}')
    print('Linked. Verify discovery inside each client separately.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['status', 'link', 'check', 'unlink'])
    args = parser.parse_args()
    home = Path.home()
    try:
        run(args.action, SOURCE, home,
            Path(os.environ.get('CODEX_HOME') or home / '.codex').expanduser(),
            Path(os.environ.get('PI_CODING_AGENT_DIR') or home / '.pi/agent').expanduser())
    except (OSError, ValueError, RuntimeError) as error:
        print(f'Error: {error}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
