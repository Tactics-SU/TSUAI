---
name: task-pvkk
description: "PVKK / ПВКК on explicit request: plan the next stage, close only the current stage with VKK and resume at step 2 after manual compact."
disable-model-invocation: true
---

# PVKK · plan before closing the current stage

Only for an explicit PVKK / ПВКК request, not ordinary VKK, a question or a request to show a command. Treat a focus as text. Default to the current task. Resolve this SKILL.md to its physical path before following links.

## Plan while the evidence is available

Read the target project's instructions and current handoff. Confirm what is done, outstanding decisions, constraints, required inputs and how to verify the next result. If the intended continuation is unclear, ask before closing. Do not invent a new task.

Show **one numbered plan**:

1. VKK of stage A: save the outcome and plan for B, retain required inputs and prepare a manual reset.
2. The first concrete action of stage B, with its input and stop condition.
3. Remaining actions and acceptance checks for B.

Reuse approved decisions. Label proposals and obtain any required approval before saving changes, committing or cleaning up. Respect the host's planning mode. Do not seek redundant approval for an unchanged plan.

## Execute only step 1 now

Save the numbered plan and approval status in the project's durable record and link it from its index where required. If no record is required or available, include the plan in the handoff and restart instruction. Preserve the inputs for step 2 **before** releasing temporary work.

Run [task-vkk](../task-vkk/SKILL.md) for stage A only, including the authorized cleanup phase. Pass the exact retention list and the project-specific way to exclude those inputs. Do not close the parent task. If blocked, record completed phases and the next recovery action. No compact prompt or stage B yet.

After success, use the [continuation template](../../templates/continuation.md) for a single manual reset instruction. Include the plan location or the actual numbered plan, mark step 1 complete and name step 2. A context reset does not start implementation. When the user resumes, verify the saved state against reality and continue at step 2 within the granted scope. Reopen decisions only if material facts changed.
