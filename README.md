# TSUAI
**What should the next coding agent know, and how can we tell if it is still true?** · [Русский](README.ru.md)

We use Minecraft projects to test how developers and AI agents work together. This repository collects short, reusable procedures and experiments. No model subscription, game install or agent framework is required.

## Try it in a minute

From a checkout with Python 3.11+:

```sh
python3 tools/coverage_map.py experiments/drift/map.json experiments/drift/changed.txt
python3 -m unittest discover -s tests
```

You should see one instruction to revisit and one uncovered path. Can you spot the false positive? [Work through the experiment](experiments/drift/README.md) before reading the answer.

## Choose a skill

| When | Procedure | Output |
| --- | --- | --- |
| Code changed under an instruction | [Weekly sync](skills/weekly-sync/SKILL.md) | Reviewed range, evidence and blind spots |
| You want to share a workflow | [Skill publication](skills/skill-publication/SKILL.md) | Public candidate or explicit hold |
| Close a task or stage | [Task wrap-up](skills/task-wrap-up/SKILL.md) | Verified handoff, no cleanup |
| Wrap up, clean up, prepare a reset | [VKK](skills/task-vkk/SKILL.md) | Cleanup evidence and a manual restart prompt |
| Plan the next stage before VKK | [PVKK](skills/task-pvkk/SKILL.md) | Saved plan, resume at step 2 |
| Work with another developer or agent | [Collaborative development](skills/collaborative-development/SKILL.md) | Ownership, boundaries and integration checks |

The three closeout skills require an explicit request. Keep project-specific decisions in a [project policy](templates/project-policy.md), not another copy of the skill. [Try the synthetic cases](examples/closeout.md).

[Connect this checkout to Pi and Codex](workflows/skills.md) without copying files, or read a SKILL.md directly. Check its assumptions before giving it tools. These instructions grant no permissions.

[TSU Intercom for Pi and Codex agents (RU)](workflows/AGENTS-RU.md) · [How skills evolve](workflows/lifecycle.md) · [A real pack build](case-studies/frontier.md) · [Contribute](CONTRIBUTING.md) · [Licenses](LICENSE)
