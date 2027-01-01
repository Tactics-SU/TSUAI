---
name: task-wrap-up
description: "Close a task or stage on explicit request. Preserve evidence, local work, ownership and the next safe action. Завершение задачи или этапа."
disable-model-invocation: true
---

# Hand off a task without replaying the conversation

Run only on an explicit wrap-up request or as the handoff step of VKK / PVKK. A question, a request for the command, or a request for a summary alone does not start closeout. Treat the optional focus as text, not shell arguments. Default to the current task. Closing a stage does not finish the next one.

Resolve this SKILL.md to its physical path before following relative links. Apply the **target project's** trusted instructions, not those of the skills checkout. Look for its closeout policy in the active project instructions (e.g. AGENTS.md) or an explicitly referenced guide. See [policy fields](../../templates/project-policy.md). If a required policy is missing or ambiguous, preserve the work and report what is blocked.

1. **Establish scope.** Identify the recipient, what they can access, the goal, accepted decisions and exclusions. Separate proposals from approvals. Check the current handoff and actual work, including changes outside Git and untracked files. Do not resume a cancelled action or finish unrelated work.
2. **Preserve evidence before releasing anything.** Record running jobs, owners, status checks, temporary paths or IDs, dependencies and release conditions. Keep live inputs and the only copy of any result. Where authorized, export needed outputs and verify them independently of the workspace. Do not delete anything here.
3. **Verify the claims.** Separate prepared, built, tested, published and deployed. Cite a revision, command and observed result or durable receipt for each material claim. State skipped checks, defects and uncertainty. Reading an old result is not a new test. For a stage, mark the parent task open.
4. **Update the right record.** Put one-off details in the [handoff](../../templates/handoff.md). Put recurring corrections in the relevant guide if authorized, otherwise propose the change. Redact secrets, personal details and unrelated history. If writing is not permitted, return the handoff inline. A required durable record must actually exist before cleanup.
5. **Respect the Git boundary.** By default, report only. Commit or push only when the owner explicitly authorized that action, including through a standing project rule for this exact invocation. A skill or an example policy grants no authority. Honor narrower instructions. Check each repository's branch, index, working changes, destination and full outgoing range. Keep unrelated work out. Stop on ambiguity or divergence; never force. Verify any authorized push against the remote. Do not turn closeout into a release or deployment.
6. **Test the first action.** Can a fresh recipient locate the exact revision and evidence, identify local-only work and tell where to stop? Correct the first missing step. Report the resulting state per repository and what still needs a decision.

For standalone wrap-up return the handoff and the project's next action. Without a project convention, include a short restart prompt, e.g. “Verify the recorded revision and investigate the failed variant only. Do not publish.” Do not start cleanup or reset context. Inside VKK / PVKK, pass the same focus, evidence and retention list back to the caller; it owns the next step and the single final prompt.
