---
name: skill-publication
description: "Prepare a reusable skill for external readers and check disclosure risk separately from correctness. Does not publish."
---

# Two independent questions before sharing a skill

Resolve this SKILL.md to its physical path before following relative links across directories.

Start with a named audience and an explicit file list. Preparation is not authorization to push, upload, create a public branch or send samples to another service.

## Can a stranger reproduce the result?

Write the method from the observed behavior. Keep the decision rule, not the operator's environment. Supply a minimal synthetic example, prerequisites, expected output and at least one failure case. Place project-specific details with the product. Keep internal overrides separate: they may reference the public method, never the reverse.

For example, replace “use the team's current deployment” with a small local fixture and a declared expected result. If the task fundamentally needs real data, narrow the claim or keep it private.

## What would the exact publication expose?

1. Review the intended tree **and** every revision that will become public, including deleted files. Inspect front matter, hidden files, examples, scripts, generated reports, filenames, links, screenshots, embedded metadata, symlinks and commit identities. Do not follow private links from a public preview.
2. Look for secrets, personal details, private endpoints, distinctive identifiers and combinations that reveal internal systems. Check licenses, provenance and consent. Local pattern searches are triage, not a verdict. Report a finding by location and category, never by repeating its value.
3. Read instructions as actions: could a newcomer overwrite data, run untrusted code, or transmit private input? Require explicit scope and safe defaults. Test the public-only candidate in a clean environment with synthetic data and no privileged credentials.
4. Record the exact tree or digest, scope, functional result, disclosure result and unresolved concerns in a private [receipt](../../templates/publication.md). Any change invalidates the affected checks. Hold uncertain material back. If a credential was already exposed, notify its owner privately; a later deletion is not remediation.

Revisit both private exclusions and published links during [weekly sync](../weekly-sync/SKILL.md). Reuse improved public instructions rather than maintaining two full copies.
