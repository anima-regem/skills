# Garbage signals

Tells that usually mean garbage, and look-alikes that usually do not. A tell is a reason to check, not a verdict. Confirm the decisive flaw against the work's purpose before calling it.

| Category | Tells worth checking | Usually only flawed |
| --- | --- | --- |
| **Wrong problem** | The summary restates the request but the diff touches something else. A "fix" that only silences the symptom. A plan that answers an easier question than the one asked. | Scope slightly narrower than asked, stated openly, with the rest listed. |
| **False foundation** | Calls an API, flag or file that does not exist. Numbers with no source or that do not add up. A design built on a constraint the user never set. | One wrong parameter in an otherwise correct call. |
| **Fake evidence** | Tests that mock the unit under test, assert on the mock, or pass with the implementation deleted. Benchmarks on toy input. Citations that do not contain the quoted claim. A mockup screenshot shown as the working product. | A real test with a weak assertion that can be tightened. |
| **Hidden failure** | `except: pass`, default values that mask missing data, retries that end in silent success, "done" with an unrun command. | A logged error with no retry where one would help. |
| **Cost without payoff** | A framework, service or abstraction layer for a single call site. Three new dependencies for a one-function job. A process step nobody reads. | Slightly more code than needed, easy to trim. |
| **Already solved, worse** | A hand-rolled parser, date library or auth flow where the project or platform already has a working one. A new component that duplicates an existing one with fewer states. | A small wrapper over the existing piece that adds a real need. |
| **Unusable result** | Fails on the real input. Output nobody can read or act on. An animation or UI far below the quality bar that was agreed upfront. A report that buries the answer. | Rough edges in a draft explicitly labeled as one. |

## Examples

**Own output.** You wrote a migration and its test passes. Re-reading it, the test creates the new table itself before asserting the table exists, so it passes with the migration deleted. Verdict: garbage (fake evidence). Say so, delete the test, write one that runs the migration on a copy of the real schema.

**Another agent.** A subagent reports "all 40 endpoints load-tested, p95 under 50 ms." Its script hits `/health` 40 times. Verdict: garbage (fake evidence and wrong problem). Reject it, quote the loop, and specify which endpoints and payloads a passing run must cover.

**User proposal.** The user asks for a nightly job that copies the production database to a shared drive "as a backup," on the same disk that holds the database. A backup on the failing disk does not survive the failure it exists for. Verdict: garbage (false foundation). Say so first, propose an off-machine target, and if they still want the local copy after hearing it, build it and label it as a convenience copy rather than a backup.

**Not garbage.** A teammate's PR uses a pattern you find verbose, and one edge case returns the wrong status code. It does its job, and the bug is a one-line fix. Verdict: flawed. List the fix; leave the style alone.

## Phrasing

Lead with the verdict and the reason, aimed at the work.

| Weak | Direct |
| --- | --- |
| "Great start! A few thoughts you might consider..." | "This is garbage: the cache key ignores the user id, so every user sees the first user's data." |
| "I wonder if we could maybe revisit the approach?" | "This plan is garbage for the stated goal. It needs a server we agreed not to run. Here is a route without one." |
| "Done! (Note: tests not run.)" | "My first attempt was garbage: it never ran. Here is the fixed version and the passing output." |
| "You're an idiot for proposing this." | Attack the work, never the person. State the flaw and the better route. |
