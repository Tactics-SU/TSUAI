---
name: task-wrap-up
description: "Prepare a verifiable handoff or context reset without losing local work, ownership or outstanding decisions."
---

# Hand off a task without replaying the conversation

Resolve this SKILL.md to its physical path before following relative links across directories.

Ask who takes over and what they can access. A summary is not a request to commit, clean up, publish or restart work.

1. State the goal, accepted decisions and non-goals. Keep proposals separate. Identify the repository, branch and exact revision. Record uncommitted changes separately; never claim a clean clone contains them.
2. List observable outcomes with a command or durable reference for each. Distinguish built, tested, published and deployed. Record skipped checks and known defects.
3. Identify running jobs, owners, a safe status check and the condition for releasing temporary work. Verify necessary results exist independently. Do not delete anything as part of this skill.
4. Capture reusable knowledge in a proposed update to the relevant guide, not in every future prompt. Keep one-off observations in the [handoff](../../templates/handoff.md). Redact personal data, credentials and unrelated history.
5. Test the first action from the recipient's perspective. Can they locate the revision, check the last result and see where to stop? If not, name what is missing. Do not assume the previous session or its permissions will carry over.

Return the handoff and a single short restart prompt. Example: “Read the handoff; verify the recorded revision and test result; investigate the failing variant only. Do not publish.” Do not trigger a reset yourself.
