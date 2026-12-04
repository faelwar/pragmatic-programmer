---
name: full-review
description: Runs every skill in the pragmatic-programmer plugin on one target and merges their results into a single report — pragmatic-reviewer (design review of the production code), test-smeller (xUnit test smells), test-evaluator (branch coverage + test-quality scorecard) and x-men-tester (mutation testing). Resolves the target once, runs the cheap read-only reviews first and the expensive test runs last, de-duplicates findings that several skills report, and ranks everything by severity. Use only when the user asks for all of them together — "full review", "full audit", "run all the pragmatic-programmer skills", "review the code and the tests", "everything in the plugin" — not when they ask for one kind of review, which the individual skill handles.
---

# Full Review

An orchestrator. It owns **no review rules of its own**: each part is done by invoking the named skill and following that skill's instructions exactly, including its ground rules (read-only, never leave the code modified, green baseline, cost estimates). This file only decides the target, the order, and how the four reports become one.

## 1. Resolve the target once

Resolve it the way the individual skills do (a diff / "my changes", a PR, a branch, a file, folder or module). Then split it:

- **Production code** — goes to `pragmatic-reviewer` and is what `test-evaluator` and `x-men-tester` measure.
- **Tests that exercise it** — go to `test-smeller` and are what `test-evaluator` scores.

If the target has no tests, say so, run only `pragmatic-reviewer`, and report the missing tests as the main finding. If it has no production code (tests only), skip `pragmatic-reviewer` and `x-men-tester`.

If the user names nothing and there is no diff, ask what to review. Never default to the whole repo: `x-men-tester` scales with mutants × suite time.

## 2. Run the skills in this order

Invoke each with the Skill tool, passing the resolved target so it does not ask again.

1. **`pragmatic-reviewer`** on the production code. Read-only, fast.
2. **`test-smeller`** on the tests. Read-only, fast.
3. **`test-evaluator`** on the production code and its tests. Runs the suite with coverage and does break probes in an isolated copy.
4. **`x-men-tester`** on the production code. The most expensive step.

Rules between steps:

- **Share what you already learned.** Context read in step 1 (callers, project rules), the stack and test command found in step 3, and the baseline run all carry forward; do not redo them.
- **A red or flaky baseline in step 3 stops steps 3–4.** Report it and finish with the read-only results; ask whether to continue once it is fixed.
- **Before step 4, give the cost estimate** that `x-men-tester` produces and let the user narrow or skip it if it exceeds ~15 minutes. If they skip it, say so in the report.
- If any step fails or is skipped, keep going with the others and record why under *Not run*.

Keep each skill's full report out of the final answer; collect its findings for §3.

## 3. Merge

- **De-duplicate.** The skills overlap on purpose — the same weak boundary test can surface as a test-evaluator criterion-5 finding, a surviving mutant, and an uncovered branch. Merge these into one finding that cites every source; the strongest evidence leads (an observed survivor or missed probe beats an inferred smell).
- **One severity scale.** Map each skill's rating to Critical / High / Medium / Low using that skill's own severity definitions; for test-evaluator ratings, a Failing criterion's findings are at least High and a Weak one's at least Medium. When merged findings disagree, keep the higher severity.
- **Rank by risk.** Within a level: things that let bugs ship unnoticed (surviving mutants, assertions that cannot fail, missed probes) first, then design problems that make the code hard to change, then readability and speed.

## 4. Report format

```markdown
# Full Review — <target>

**Verdict:** <one line covering code and tests, e.g. "Design is sound; tests give false confidence — 6 survivors in pricing rules">
**Scope:** <N production files, M test files; diff vs <base> / module path>

| Measure | Result |
|---|---|
| Design findings (pragmatic-reviewer) | <c/h/m/l counts> |
| Test smells (test-smeller) | <c/h/m/l counts> |
| Branch coverage (test-evaluator) | <x% — measured | estimated> |
| Test-quality scorecard (test-evaluator) | <rating per criterion, compact> |
| Mutation score (x-men-tester) | <x% (killed/total), or "not run — reason"> |

## Findings

### 1. [CRITICAL] <short title>
- **Found by:** <skill(s)> — <smell / principle / criterion / mutant id as each names it>
- **Where:** `path/to/file.ts:42`
- **Evidence:** <the strongest concrete evidence: survivor, failed probe, uncovered branch, code excerpt>
- **Consequence:** <what goes wrong, for whom>
- **Fix:** <one concrete change that resolves every merged source>

### 2. [HIGH] ...
(ordered Critical → Low)

## Worth keeping
- <good practices any skill called out; optional>

## Not run / open questions
- <skipped steps and why, unverifiable points, questions for the author>

## Housekeeping
- <confirmation that the working tree is identical to the start, from the skills' own checks>
```

Number every finding so the user can say "fix #3". Omit empty sections. If everything is clean, say so plainly; do not manufacture findings. Offer the individual reports in full if the user wants the detail behind a finding.
