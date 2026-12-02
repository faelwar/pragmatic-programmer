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

## What's inside

```
skills/pragmatic-reviewer/
  SKILL.md                    # review workflow and report format
  references/principles.md    # principle catalog: what violations look like, and when NOT to flag
  references/pragmatic-tips.md# the 100 tips mapped to what each looks like in code
evals/                        # eval cases for `claude plugin eval`
```

## Evals

```
claude plugin eval .
```

## Credits

Tip titles are from *The Pragmatic Programmer, 20th Anniversary Edition* by David Thomas and Andrew Hunt, as published at <https://pragprog.com/tips/>. The code-review interpretations are this project's own. This project is not affiliated with the authors or publisher.

## License

[MIT](LICENSE)
