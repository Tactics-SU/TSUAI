# From a correction to a maintained skill

A repeated correction is a candidate, not yet a rule. Ask whether it would still be useful to someone on a different machine next month.

1. **Observe.** Keep one small failure and a way to recognize success. “Build passed” was ambiguous: did we also install or run the game?
2. **Distill.** Record the decision boundary. Ask for build, installation and game checks separately. Keep the specific release result in a handoff, not in every future prompt.
3. **Test.** Give another session only the draft and a synthetic case where assembly succeeds but a required runtime input is absent. It should not claim a successful launch.
4. **Separate.** Keep the general rule in one place. A project can describe its own check commands; local paths and sensitive overrides stay out of public examples. Run the [publication check](../skills/skill-publication/SKILL.md).
5. **Maintain.** During [weekly sync](../skills/weekly-sync/SKILL.md), check whether the failure still occurs and the test still catches it. Remove redundant rules when a tool enforces them. Retain the reason and the negative test.

For context resets, link to the current source of truth from a [short handoff](../templates/handoff.md). Do not use an ever-growing prompt as a substitute for project history.
