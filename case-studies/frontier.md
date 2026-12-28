# Case study: what did “the pack builds” actually mean?

[TSU Frontier at 5d07052](https://github.com/Tactics-SU/TSUFrontier/tree/5d070525b73ea4ae480e27b8a717d03624c33c86) has two client variants. The question during publication was whether an outside contributor could check a change without our development environment.

**First assumption:** publish the package metadata and tell readers to build. **Counterexample:** four components came from local files and another used a project-specific mirror. Similar versions in a source repository did not establish byte equivalence.

We separated two contracts:

- Anyone with Python 3.11+ can validate the variant definitions. From that checkout run `python3 tools/pack.py check`, then `python3 -m unittest discover -s tests`. Expect 46 and 48 components, including five local inputs in each. The two variants should agree on 32 server mods.
- Assembly needs five authorized JARs with the recorded SHA-256 values. A deliberately incorrect first input was rejected before output creation. The build with correct inputs reproduced the original configuration and remaining components; embedding the fifth file locally changed the index and its parent hash.

This was not a clean download of all dependencies or a gameplay test. The public [build notes](https://github.com/Tactics-SU/TSUFrontier/blob/5d070525b73ea4ae480e27b8a717d03624c33c86/docs/build.md) preserve that distinction.

**Reusable agent instruction:** “For each claim, name the inputs a new contributor must possess, the observable result and one thing the check cannot prove.” Try applying it to the next build report you receive.
