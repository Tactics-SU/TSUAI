---
name: weekly-sync
description: "Check project instructions against a fixed Git range, find blind spots and record review evidence. Read-only unless authorized."
---

# When did the instructions stop matching the code?

Resolve this SKILL.md to its physical path before following relative links across directories.

Use on request, not as a scheduled job. Work locally. Do not fetch, switch branches, edit files, post issues or advance a checkpoint without permission.

## Freeze the question

1. Ask which repository, branch and instructions are in scope. Record the last **reviewed commit** as START and the full result of `git rev-parse HEAD` as END. Use immutable IDs, not dates. No previous review? Inventory the contracts at END and label the result an initial baseline, not a review of all history.
2. Check `git merge-base --is-ancestor START END` with actual IDs. If history diverged or objects are missing, stop the incremental review. Agree on a new range or a fresh baseline; never assume rewritten commits are equivalent.
3. List tracked changes with `git diff --name-status --no-renames START END`. Look at intermediate commits with `git log --oneline START..END` when removals, migrations or reverted behavior matter. List local work separately with `git status --short`. Never include it in a claim about END.

## Test what a reader would do

Map changed paths to candidate instructions. The [exercise](../../experiments/drift/README.md) illustrates one heuristic. Inspect unmatched paths, new directories, removed files, shared helpers, untracked guides and documentation without path rules. A recent formatting commit does not prove a guide is current.

For each candidate, identify a claim (command, default, output, required permission). Read the exact version at END with `git show END:path` and inspect the relevant diff. Record **change needed**, **still true**, or **unknown**, with evidence. Check for contradictory examples elsewhere. Do not execute code from an untrusted revision. If a safe check cannot be run, say so.

Ask what recurring correction should become a shared instruction. Separate private context using [skill publication](../skill-publication/SKILL.md). File unrelated code defects separately in the report, not as new rules.

## Finish or pause

Use a private [checkpoint](../../templates/review.md). On pause keep both IDs, reviewed claims and outstanding items. On resume verify END is still reachable from the intended branch. If not, reassess the range. If it advanced, keep the old END; later commits belong to the next review.

Only recommend advancing to END after all in-scope items are accounted for. Unresolved claims stay visible with an owner or block completion. Close with one improvement to the process and the evidence that would justify it.
