# Pragmatic Programmer

A Claude Code plugin for **read-only, design-quality code review**. It critiques a diff, PR, branch, file or module against classic engineering standards — KISS, YAGNI, DRY, SOLID, Design by Contract, Law of Demeter, orthogonality, fail-fast — and the 100 tips of *The Pragmatic Programmer* (20th Anniversary Edition).

Every finding is ranked **Critical / High / Medium / Low** and cites the principle or tip it violates, the concrete consequence, and a suggested fix. It never edits your files.

## Install

In Claude Code:

```
/plugin marketplace add faelwar/pragmatic-programmer
/plugin install pragmatic-programmer@pragmatic-programmer
```

## Usage

Just ask, for example:

- "Do a pragmatic review of my changes"
- "Is `src/billing.ts` too coupled?"
- "Review PR #42 for SOLID and over-engineering"
- "Audit the `orders` module for design issues"

Or invoke it directly with `/pragmatic-reviewer`.

## X-Men Tester (mutation testing)

The plugin also ships **`x-men-tester`**, a mutation-testing skill. Line coverage tells you a test *ran* the code; mutation testing tells you whether it would *notice* a bug. It injects small, plausible bugs (mutants) into your production code, runs your tests, and reports which mutants **survived**: the places where a real bug would ship unnoticed.

- Detects your stack and uses the native tool when available (StrykerJS, mutmut, PIT, Stryker.NET, cargo-mutants, gremlins, Infection, …), run ephemerally where possible.
- Falls back to a curated manual mutation campaign in an isolated git worktree when no tool fits.
- Requires a green baseline, estimates runtime before long runs, and never leaves your source modified.
- Reports the mutation score (overall, per file, and over covered code), the surviving mutants ranked by risk with `file:line`, the exact mutation, why the tests missed it, and a concrete test to kill it. Likely-equivalent mutants are listed separately.

Ask, for example:

- "Run the x-men tester on `src/pricing`"
- "Mutation-test my changes"
- "Are the tests for the billing module actually any good?"

Or invoke it directly with `/x-men-tester`.

## Test Smeller (xUnit Test Patterns)

**`test-smeller`** is a read-only review of your **test code** against the test smells catalogued in *xUnit Test Patterns: Refactoring Test Code* (Gerard Meszaros, Addison-Wesley, 2007):

- **Code smells:** Obscure Test, Conditional Test Logic, Hard-to-Test Code, Test Code Duplication, Test Logic in Production
- **Behavior smells:** Assertion Roulette, Erratic Test, Fragile Test, Frequent Debugging, Manual Intervention, Slow Tests
- **Project smells:** Buggy Tests, Developers Not Writing Tests, High Test Maintenance Cost, Production Bugs

Each finding names the smell **and its cause** (e.g. *Obscure Test — Mystery Guest*, *Erratic Test — Interacting Tests*), because the fix depends on the cause. Findings are ranked Critical to Low, with a `file:line`, the consequence, and the book's pattern that removes the smell (Fresh Fixture, Creation Method, Custom Assertion, Humble Object, …). Behavior smells are inferred from the code. When running the suite is cheap, it can also run it twice in random order and time it, to confirm them.

Ask, for example:

- "Find test smells in `tests/billing`"
- "Why are our tests so fragile?"
- "Review the tests in my changes against xUnit Test Patterns"

Or invoke it directly with `/test-smeller`.

## Test Evaluator (branch coverage + test-quality scorecard)

**`test-evaluator`** measures **branch coverage** with your ecosystem's native tool and scores your tests against five questions:

1. Does it test behavior through a **public interface**, rather than internal details?
2. If I **deliberately break** the code it covers, does it fail with a **clear message**? The skill checks this by breaking the code in an isolated git worktree and reading the actual failure output.
3. Is it **readable as documentation**, with a clear Arrange/Act/Assert structure?
4. Is it **FIRST**: Fast, Isolated, Repeatable, Self-validating, Timely?
5. Does it cover **boundaries and error paths**, not just the happy path?

Each criterion is rated **Strong / Adequate / Weak / Failing** with evidence at `file:line`. Uncovered branches are translated into behaviors ("`withdraw` above the balance is never tested"). The report lists the break probes, which ones were caught and the message each produced, and prioritized fixes. Coverage tools run ephemerally where possible. Where an ecosystem has no branch coverage (e.g. Go), the skill falls back to a static branch inventory labeled *estimated*. Your source is never left modified.

Ask, for example:

- "Evaluate the tests for `src/orders`"
- "What's our branch coverage, and are these tests actually good?"
- "Are my new tests FIRST?"

Or invoke it directly with `/test-evaluator`.

For an exhaustive measurement of criterion 2, use `x-men-tester`. For a deeper review of test design problems, use `test-smeller`.

## Full Review (all skills at once)

**`full-review`** runs every skill in the plugin on one target and merges the results into a single report. It resolves the target once, runs the cheap read-only reviews first (`pragmatic-reviewer`, `test-smeller`) and the expensive test runs last (`test-evaluator`, `x-men-tester`), and asks before a mutation run estimated at over ~15 minutes. Findings reported by several skills (say, a weak boundary test that is also a surviving mutant and an uncovered branch) are merged into one finding citing every source, and everything is ranked Critical to Low.

Ask, for example:

- "Do a full review of `src/orders`"
- "Run all the pragmatic-programmer skills on my changes"

Or invoke it directly with `/full-review`.

## What's inside

```
skills/pragmatic-reviewer/
  SKILL.md                    # review workflow and report format
  references/principles.md    # principle catalog: what violations look like, and when NOT to flag
  references/pragmatic-tips.md# the 100 tips mapped to what each looks like in code
skills/x-men-tester/
  SKILL.md                    # mutation-testing workflow, triage rules and report format
  references/tools.md         # per-ecosystem mutation tools: commands, scoping, result files
  references/operators.md     # mutation operator catalog and how to spot equivalent mutants
skills/test-smeller/
  SKILL.md                    # review workflow, severity and report format
  references/smells.md        # every smell and cause: signals in code, when NOT to flag, remedy
  references/patterns.md      # remedy patterns and test-automation principles
skills/test-evaluator/
  SKILL.md                    # coverage + five-criteria evaluation workflow, break probes, scorecard format
  references/rubric.md        # what each criterion checks and what earns Strong/Adequate/Weak/Failing
  references/coverage-tools.md# branch-coverage commands per ecosystem and how to read their output
skills/full-review/
  SKILL.md                    # orchestrator: target, run order, merge rules and combined report format
evals/                        # eval cases for `claude plugin eval`
```

## Evals

```
claude plugin eval . --scaffold --allow-tools Bash Write Edit --judge-model sonnet
```

`--scaffold` places each case's fixture repo and `--allow-tools` lets the skills run tests. Use the Sonnet judge: with the default Haiku judge, the long merged report from `full-review` was failed on graders it plainly satisfies.

## Credits

Tip titles are from *The Pragmatic Programmer, 20th Anniversary Edition* by David Thomas and Andrew Hunt, as published at <https://pragprog.com/tips/>. The code-review interpretations are this project's own. Test smell and pattern names are from *xUnit Test Patterns: Refactoring Test Code* by Gerard Meszaros (Addison-Wesley, 2007); the detection signals and explanations are this project's own. This project is not affiliated with any of these authors or publishers.

## License

[MIT](LICENSE)
