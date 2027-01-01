---
name: task-vkk
description: "VKK / ВКК on explicit request: wrap up, check scoped cleanup, then prepare a manual context reset. Not a plan for a new stage."
disable-model-invocation: true
---

# VKK · wrap-up → cleanup → compact

Use for an explicit VKK / ВКК request or step 1 of PVKK. A question or a request for a command is not execution. The optional focus is plain text; default to the current task. Resolve this SKILL.md to its physical path before following links.

1. **Wrap up first.** Read and apply [task-wrap-up](../task-wrap-up/SKILL.md) with the same scope and the target project's trusted [policy](../../templates/project-policy.md). Include the decisions, durable results, active jobs and anything the next stage needs. If resuming after a partial run, verify the existing receipt and continue from the first unfinished step. Never repeat a push or deletion to reconstruct status.
2. **Check cleanup authority and scope.** Use the project's designated cleanup procedure. Where the owner has authorized both phases through this invocation, continue without asking again. The skill itself grants no permission to delete. Check ownership, exact targets, live consumers, future dependencies and saved results before any action. Keep shared data, other tasks and required inputs. A successful handoff is not a cleanup receipt.
3. **Verify independently.** Reconcile remaining objects and their owners against the handoff. Report removed, retained with reasons, exclusions and unknowns. Follow the project's acceptance criteria. With no cleanup procedure, do not invent deletion commands: proceed only if you verified there is nothing to clean or the owner explicitly chose to retain everything and no mandatory project check is outstanding.
4. **Stop or hand over.** If a required result, permission or check is unresolved, report the blocker and precise recovery step. Do not offer a reset. Otherwise give one short restart instruction with the goal, accepted decisions, boundaries, verified state, durable references, retained work and next action. For PVKK use its saved plan and resume at step 2.

Where supported, give a single ready-to-paste `/compact <instruction>` line. Otherwise give the equivalent opening prompt for a fresh session. The user performs the reset; do not start a new task, invoke compact or assume the next session has permission to act.
