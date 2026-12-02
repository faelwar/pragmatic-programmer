# Pragmatic Reviewer

A Claude Code plugin for **read-only, design-quality code review**. It critiques a diff, PR, branch, file or module against classic engineering standards — KISS, YAGNI, DRY, SOLID, Design by Contract, Law of Demeter, orthogonality, fail-fast — and the 100 tips of *The Pragmatic Programmer* (20th Anniversary Edition).

Every finding is ranked **Critical / High / Medium / Low** and cites the principle or tip it violates, the concrete consequence, and a suggested fix. It never edits your files.

## Install

In Claude Code:

```
/plugin marketplace add faelwar/pragmatic-reviewer
/plugin install pragmatic-reviewer@pragmatic-reviewer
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

## Test Smells (xUnit Test Patterns)

**`test-smells`** is a read-only review of your **test code** against the test smells catalogued in *xUnit Test Patterns: Refactoring Test Code* (Gerard Meszaros, Addison-Wesley, 2007):

- **Code smells:** Obscure Test, Conditional Test Logic, Hard-to-Test Code, Test Code Duplication, Test Logic in Production
- **Behavior smells:** Assertion Roulette, Erratic Test, Fragile Test, Frequent Debugging, Manual Intervention, Slow Tests
- **Project smells:** Buggy Tests, Developers Not Writing Tests, High Test Maintenance Cost, Production Bugs

Each finding names the smell **and its cause** (e.g. *Obscure Test — Mystery Guest*, *Erratic Test — Interacting Tests*), because the fix depends on the cause. Findings are ranked Critical to Low, with a `file:line`, the consequence, and the book's pattern that removes the smell (Fresh Fixture, Creation Method, Custom Assertion, Humble Object, …). Behavior smells are inferred from the code. When running the suite is cheap, it can also run it twice in random order and time it, to confirm them.

Ask, for example:

- "Find test smells in `tests/billing`"
- "Why are our tests so fragile?"
- "Review the tests in my changes against xUnit Test Patterns"

Or invoke it directly with `/test-smells`.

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
skills/test-smells/
  SKILL.md                    # review workflow, severity and report format
  references/smells.md        # every smell and cause: signals in code, when NOT to flag, remedy
  references/patterns.md      # remedy patterns and test-automation principles
evals/                        # eval cases for `claude plugin eval`
```

## Evals

```
claude plugin eval .
```

## Credits

Tip titles are from *The Pragmatic Programmer, 20th Anniversary Edition* by David Thomas and Andrew Hunt, as published at <https://pragprog.com/tips/>. The code-review interpretations are this project's own. Test smell and pattern names are from *xUnit Test Patterns: Refactoring Test Code* by Gerard Meszaros (Addison-Wesley, 2007); the detection signals and explanations are this project's own. This project is not affiliated with any of these authors or publishers.

## License

[MIT](LICENSE)
