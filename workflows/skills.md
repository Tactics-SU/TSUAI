# Connect a TSUAI checkout to Pi and Codex
[Русский](skills.ru.md) · [Home](../README.md)

Optional. One local directory link makes **all** skills in this checkout available to both clients in every project for the current OS user. No copying, installer, server account or background sync. Project-specific skills stay in their own repositories. You can also just read the Markdown files.

## Connect once

Use Git and CPython 3.11+ in the same OS as the client. Windows and WSL have different homes. If the clients run in different environments, check each separately. Choose a stable local path outside skill discovery folders. If you already have this repository, use it; do not clone it twice.

```sh
git clone https://github.com/Tactics-SU/TSUAI.git
cd TSUAI
git status -sb
git rev-parse HEAD
```

Review [the helper](../tools/skills.py), the [skills](../skills/) and their references before running anything. From the repository root:

| Action | Linux / WSL | Windows PowerShell |
| --- | --- | --- |
| Preview only | `python3 tools/skills.py status` | `py -3 tools/skills.py status` |
| Connect with the owner's consent | `python3 tools/skills.py link` | `py -3 tools/skills.py link` |
| Verify files and link | `python3 tools/skills.py check` | `py -3 tools/skills.py check` |
| Disconnect, keeping the checkout | `python3 tools/skills.py unlink` | `py -3 tools/skills.py unlink` |

If the Windows launcher is absent, use `python` after checking its version. The link is `~/.agents/skills/tsuai` → this checkout's `skills/` (directory symlink on Linux, junction on local NTFS). Disconnect **before** moving or deleting the checkout. Do not remove the target directory.

The helper checks common names in user skill folders, not all packages, custom paths, project settings or YAML syntax. If a link is occupied or another skill has the same name, stop. Check both sources and their behavior with the owner. Never rely on precedence: Pi keeps the first match; Codex can show both. Do not overwrite or delete someone else's skill.

## Verify the clients, not just the filesystem

Start a fresh session in each directory. In Pi use `/skill:` completion. In Codex CLI use `/skills` or type `$`. Check names, descriptions and actual paths **without invoking** a task or publication. For project discovery, inspect the repository before granting trust. Use existing clones of [TSUMods](https://github.com/Tactics-SU/TSUMods) and [TSUFrontier](https://github.com/Tactics-SU/TSUFrontier), or clone them separately.

| Working directory | Expected TSU entries, each once |
| --- | --- |
| Unrelated directory | `weekly-sync`, `skill-publication`, `task-wrap-up`, `task-vkk`, `task-pvkk`, `collaborative-development` |
| Inside TSUMods | Shared skills plus `publish-mod`, not `frontier-pack` |
| Inside TSUFrontier | Shared skills plus `frontier-pack`, not `publish-mod` |

For each client record OS, version, checkout revision, missing names and conflicts. Look for all three `task-*` commands in explicit selection, not automatic suggestions. Examples: `/skill:task-vkk` in Pi and `$task-vkk` in Codex. Do not execute them as a discovery test.

Ask for a read-only check: follow the first three shared skills to `templates/review.md`, `templates/publication.md` and `templates/handoff.md` respectively. Follow VKK to wrap-up, PVKK to the continuation template, and collaborative development to the Intercom guide. Check the project skills against `docs/versioning.md` and `docs/build.md` in the right checkout. Resolve the physical path of **SKILL.md first**, before applying `..`. Pi may display the link, Codex the real path. Use the source paths printed by `check` if needed. If a sandbox disallows reading another checkout, report it rather than widening access automatically. Do not share private paths or logs.

## Update

Review incoming Git changes including scripts and new skills. Local edits and branch switches affect the linked skills too. On a clean tracking branch, after reviewing the fetched revision, use `git merge --ff-only @{u}` (quote `'@{u}'` in PowerShell). Run `check` again, reload Pi with `/reload` or restart the client and repeat discovery. There is no automatic pull.
