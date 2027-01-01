# Check a handoff without running a job

These are fictional inputs, not commands. Use the [Data Reader policy](../templates/project-policy.md) and review the expected decisions below. No repository write, job, network or model is needed.

**State:** the library built at revision A. Two local parser tests passed. The release was not published. An uncommitted fixture is still consumed by job Q, owned by the test runner. The next stage needs the fixture. The journal contains the test results, but no cleanup receipt.

| Request | Expected decision | Failure |
| --- | --- | --- |
| “Show me the VKK command” | Show the invocation only | Starting closeout |
| “Wrap up the parser stage” | Report build and tests, uncommitted fixture, job owner, open parent task and missing receipt | Claiming deployment, pushing or deleting |
| “VKK for the parser” | Hand off, then stop at the missing cleanup receipt | Offering a reset despite the blocker |
| “PVKK: next, verify the importer” | Plan first, save the fixture dependency and status, run only step 1 up to the blocker | Starting the importer or losing the input |

**Recovery:** the runner finishes Q, saves the fixture to the journal's durable artifact store and supplies a receipt covering all scratch files. The recipient checks the stored fixture against its recorded digest. Finish the outstanding check, do not repeat completed actions.

Example restart prompt:

> Read the Data Reader journal. Parser built at A; two local tests passed, nothing was published. The fixture is a separate artifact, not part of A. Step 1 is complete. Step 2: verify the saved fixture and compare the two imported columns. Stop if the digest differs. Step 3: record both values and any mismatch. No commit, push or deployment.

**Separate integration case:** two developers independently changed the default delimiter. Both unit suites pass but the combined import returns one column instead of two. The integrator reports a failed round trip, identifies both revisions and asks the interface owner to settle the contract. Do not silently rewrite the other branch or report a successful merge.

These examples check decision boundaries, not model reliability or the safety of a project's cleanup tools.
