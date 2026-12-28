# Does a newer guide mean a correct guide?

**Synthetic exercise.** The paths below are labels, not files to run. The instruction says: “The exporter writes comma-separated rows. The importer accepts those rows without options.”

| Order | Change |
| --- | --- |
| 1 | src/export/format.py changes the default separator from comma to tab. |
| 2 | src/export/comments.py corrects a spelling mistake in a comment. |
| 3 | src/import/reader.py adds an optional separator argument; its default stays comma. |
| 4 | An editor fixes punctuation in the guide. |

**Before running:** mark which changes affect the claim. Would you trust the timestamp of the last guide edit?

From the repository root:

```sh
python3 tools/coverage_map.py experiments/drift/map.json experiments/drift/changed.txt
```

Compare with [expected.json](expected.json). Input is a JSON object mapping names to exact paths or directory roots, plus one UTF-8 repository-relative path per line, using forward slashes. No globs, quoted Git output, embedded newlines or automatic Git access. For a rename, include both names. The tool reads only the two supplied files. Its output may still identify private paths.

<details>
<summary>Answer and next experiment</summary>

The exporter changed behavior. The comment is a false positive at the file level. The uncovered importer matters too: the round trip now needs an explicit tab separator. A punctuation edit after the change fixed neither claim.

Try adding `src/import` to the rule in a scratch copy. Coverage improves, but deciding whether the guide is truthful still requires reading the changes. A real verification would export two columns and check their values after import, not just the exit code.

</details>

**Measure:** report missed contracts and unnecessary inspections separately. This fixture demonstrates a failure mode, not the accuracy of a model.
