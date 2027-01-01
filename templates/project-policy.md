# Project closeout policy

Optional fields for the target project's trusted instructions. This template does not authorize actions. Specify the policy once and link to it from the project's AGENTS.md; do not fork the common skills.

- Scope: projects, repositories, kinds of request and exceptions.
- Evidence: durable handoff, index, required checks and how to report incomplete work.
- Git: what each explicit invocation means, if anything, for commit and push. Default: neither. Separate publication, deployment and access decisions.
- Cleanup: owner, procedure, exact inventory, how to preserve live inputs, authority, verification and acceptable outcomes. Default: no deletion.
- Continuation: plan location, manual reset or new-session prompt, next action and stop conditions.

## Fictional example: Data Reader

For the Data Reader project, report the branch and revision, never commit or push on closeout. Record the test outcome in the authorized project journal. The test runner owns its scratch files; verify its cleanup receipt, do not delete files manually. Keep any failing input until the maintainer releases it. If the receipt is missing, report the blocker. For a new stage put the numbered continuation in the same journal.
