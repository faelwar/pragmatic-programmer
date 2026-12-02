# The Pragmatic Programmer — 100 Tips, mapped for code review

Tip titles from *The Pragmatic Programmer, 20th Anniversary Edition* (David Thomas & Andrew Hunt, 2019), as published at https://pragprog.com/tips/. The "In code, look for" column is this skill's own reviewer interpretation — not the book's text.

**Reviewability:** **C** = directly visible in code/diffs — use freely. **P** = mostly about process, team or career — cite only when the diff gives concrete evidence (the column says what that evidence is). Never pad a report with P-tips.

Cite as `Tip <n> — <title>`.

## Contents
1. A Pragmatic Philosophy (1–13)
2. A Pragmatic Approach (14–24)
3. The Basic Tools (25–35)
4. Pragmatic Paranoia (36–42)
5. Bend, or Break (43–55)
6. Concurrency (56–60)
7. While You Are Coding (61–74)
8. Before the Project (75–82)
9. Pragmatic Projects (83–100)

---

## 1. A Pragmatic Philosophy

| # | Tip | R | In code, look for |
|---|---|---|---|
| 1 | Care About Your Craft | P | Sloppiness the author clearly saw and left: commented-out code, TODO piles, debug prints. |
| 2 | Think! About Your Work | P | Code pasted without adaptation (wrong names, irrelevant branches from the source). |
| 3 | You Have Agency | P | — |
| 4 | Provide Options, Don't Make Lame Excuses | P | Comments like `// hack, no time` without a ticket or alternative. |
| 5 | Don't Live with Broken Windows | C | New code copying an existing bad pattern; disabled tests; suppressed lint/type errors without justification; growing TODOs. |
| 6 | Be a Catalyst for Change | P | — |
| 7 | Remember the Big Picture | C | A local fix that ignores system impact: patching a symptom at the caller instead of the source, workarounds piling up. |
| 8 | Make Quality a Requirements Issue | P | — |
| 9 | Invest Regularly in Your Knowledge Portfolio | P | — |
| 10 | Critically Analyze What You Read and Hear | P | Cargo-culted snippets/config (e.g. options copied from a blog that don't apply). |
| 11 | English is Just Another Programming Language | C | Commit messages, docs and comments that are wrong, stale or ambiguous. |
| 12 | It's Both What You Say and the Way You Say It | P | Error messages hostile or useless to the user/operator. |
| 13 | Build Documentation In, Don't Bolt It On | C | Public APIs without types/docstrings where the contract isn't obvious; separate docs that duplicate (and will drift from) the code. |

## 2. A Pragmatic Approach

| # | Tip | R | In code, look for |
|---|---|---|---|
| 14 | Good Design Is Easier to Change Than Bad Design | C | The ETC test: will the most likely next requirement touch one place or many? |
| 15 | DRY—Don't Repeat Yourself | C | Same knowledge (rule, constant, schema, mapping) in two places; hand-written types duplicating a schema; comments restating code. |
| 16 | Make It Easy to Reuse | C | Useful logic trapped inside a component/controller; utilities with hidden dependencies that block reuse. |
| 17 | Eliminate Effects Between Unrelated Things | C | Boolean-flag functions doing two jobs; modules reading each other's internals; side effects outside the function's stated purpose. |
| 18 | There Are No Final Decisions | C | Vendor/library/DB choices hard-wired throughout instead of behind an adapter. |
| 19 | Forgo Following Fads | C | New dependency or pattern introduced for fashion with no problem it solves. |
| 20 | Use Tracer Bullets to Find the Target | P | — |
| 21 | Prototype to Learn | C | Prototype/spike code shipped as production (hard-coded values, no error handling, "temp" names). |
| 22 | Program Close to the Problem Domain | C | Domain concepts encoded as primitives (strings/ints/tuples) instead of named types; logic expressed in tech terms instead of domain terms. |
| 23 | Estimate to Avoid Surprises | P | — |
| 24 | Iterate the Schedule with the Code | P | — |

## 3. The Basic Tools

| # | Tip | R | In code, look for |
|---|---|---|---|
| 25 | Keep Knowledge in Plain Text | C | Config or data in opaque/binary formats when text would do; knowledge trapped in a GUI tool. |
| 26 | Use the Power of Command Shells | P | — |
| 27 | Achieve Editor Fluency | P | — |
| 28 | Always Use Version Control | C | Generated artifacts, secrets or local env files committed; config that lives only on a server. |
| 29 | Fix the Problem, Not the Blame | P | — |
| 30 | Don't Panic | P | — |
| 31 | Failing Test Before Fixing Code | C | A bug fix with no test that reproduces the bug. |
| 32 | Read the Damn Error Message | C | Errors caught and replaced with a generic message, losing the original cause/stack. |
| 33 | "select" Isn't Broken | C | Workarounds for a supposed library/framework bug that is actually misuse. |
| 34 | Don't Assume It—Prove It | C | Comments like "this is always non-null"/"API never returns X" with no check, assertion or test. |
| 35 | Learn a Text Manipulation Language | P | — |

## 4. Pragmatic Paranoia

| # | Tip | R | In code, look for |
|---|---|---|---|
| 36 | You Can't Write Perfect Software | C | Code that trusts its inputs/collaborators completely; no handling for the failure modes of I/O. |
| 37 | Design with Contracts | C | Unclear preconditions/postconditions; external data not parsed at the boundary; error signaled by `null`/sentinel; invariants breakable from outside. |
| 38 | Crash Early | C | Empty `catch`; log-and-continue; plausible defaults for missing required values; errors converted to success. |
| 39 | Use Assertions to Prevent the Impossible | C | "Can't happen" branches with no assertion; non-exhaustive switches over closed sets. |
| 40 | Finish What You Start | C | Resources (files, connections, subscriptions, listeners, timers) acquired without guaranteed release; allocate/release in different scopes. |
| 41 | Act Locally | C | Mutable variables with wide scope; resources held longer than needed. |
| 42 | Take Small Steps—Always | C | Huge diffs mixing refactor + feature + formatting; changes that can't be reviewed or reverted independently. |

## 5. Bend, or Break

| # | Tip | R | In code, look for |
|---|---|---|---|
| 43 | Avoid Fortune-Telling | C | Speculative generality: unused options, single-implementation interfaces with no seam need, hooks "for later". (YAGNI) |
| 44 | Decoupled Code Is Easier to Change | C | Modules depending on concrete details of others; import cycles; layer violations. |
| 45 | Tell, Don't Ask | C | Callers pulling state out of an object to make the decision the object should make. |
| 46 | Don't Chain Method Calls | C | `a.b().c().d()` across objects owned by others (train wrecks). Not fluent builders or data pipelines. |
| 47 | Avoid Global Data | C | Module-level mutable state, singletons holding data, static caches, env read deep in logic. |
| 48 | If It's Important Enough To Be Global, Wrap It in an API | C | Global/shared stores accessed by direct field mutation instead of through functions. |
| 49 | Programming Is About Code, But Programs Are About Data | C | Logic hiding a data transformation in imperative state juggling; hard to see the input→output pipeline. |
| 50 | Don't Hoard State; Pass It Around | C | Objects accumulating state that could flow through function parameters/returns. |
| 51 | Don't Pay Inheritance Tax | C | Inheritance for code reuse; deep hierarchies; subclasses coupled to parent internals. |
| 52 | Prefer Interfaces to Express Polymorphism | C | Base classes used only to get polymorphism. |
| 53 | Delegate to Services: Has-A Trumps Is-A | C | `extends` where holding a collaborator would do. |
| 54 | Use Mixins to Share Functionality | C | Shared capability copy-pasted or forced into a hierarchy instead of composed. |
| 55 | Parameterize Your App Using External Configuration | C | Environment-specific values (URLs, credentials, limits, feature thresholds) hard-coded. |

## 6. Concurrency

| # | Tip | R | In code, look for |
|---|---|---|---|
| 56 | Analyze Workflow to Improve Concurrency | C | Independent async operations awaited sequentially. |
| 57 | Shared State Is Incorrect State | C | Mutable state shared across threads/async callbacks/requests without coordination; check-then-act races. |
| 58 | Random Failures Are Often Concurrency Issues | C | Flaky tests "fixed" with sleeps/retries; ordering assumptions between async events. |
| 59 | Use Actors For Concurrency Without Shared State | C | Hand-rolled locking where message passing/queues would remove shared state. |
| 60 | Use Blackboards to Coordinate Workflow | C | Rigid orchestration of loosely related producers/consumers that a shared event space would decouple. Rarely a finding; cite only with evidence. |

## 7. While You Are Coding

| # | Tip | R | In code, look for |
|---|---|---|---|
| 61 | Listen to Your Inner Lizard | C | Code that is visibly fighting the design (repeated workarounds, awkward contortions) — a signal to rethink, not push on. |
| 62 | Don't Program by Coincidence | C | Code that works by accident: relying on undocumented ordering, timing, defaults; "added this and it worked" fixes; unexplained magic. |
| 63 | Estimate the Order of Your Algorithms | C | Nested loops over potentially large collections; O(n²) lookups where a map would do; N+1 queries/requests. |
| 64 | Test Your Estimates | C | Performance claims or "optimizations" with no measurement; premature optimization obscuring code. |
| 65 | Refactor Early, Refactor Often | C | Duplication/complexity being extended rather than refactored first. |
| 66 | Testing Is Not About Finding Bugs | C | Tests written after the fact that only snapshot behavior and give no design feedback. |
| 67 | A Test Is the First User of Your Code | C | Code that is painful to test (heavy setup, many mocks) — a design smell in the code, not the test. |
| 68 | Build End-To-End, Not Top-Down or Bottom Up | P | Layers built with no path through them yet (unused infra). |
| 69 | Design to Test | C | Hidden dependencies (time, randomness, network, globals) that block isolation. |
| 70 | Test Your Software, or Your Users Will | C | New behavior with no tests. |
| 71 | Use Property-Based Tests to Validate Your Assumptions | C | Parsers, serializers, math/rule engines tested only with a couple of hand-picked examples. |
| 72 | Keep It Simple and Minimize Attack Surfaces | C | Unvalidated input; overly broad permissions/exports/endpoints; debug endpoints; verbose errors leaking internals; secrets in code. |
| 73 | Apply Security Patches Quickly | C | Pinned dependencies with known vulnerabilities; outdated lockfiles introduced by the diff. |
| 74 | Name Well; Rename When Needed | C | Names that lie, are generic (`data`, `info`, `handle`), or drifted from what the code now does. |

## 8. Before the Project

| # | Tip | R | In code, look for |
|---|---|---|---|
| 75 | No One Knows Exactly What They Want | P | — |
| 76 | Programmers Help People Understand What They Want | P | — |
| 77 | Requirements Are Learned in a Feedback Loop | P | — |
| 78 | Work with a User to Think Like a User | P | UX flows that only make sense to the developer. |
| 79 | Policy Is Metadata | C | Business policy (rates, limits, thresholds, rules that change) hard-coded in logic instead of data/config. |
| 80 | Use a Project Glossary | C | The same domain concept named differently across modules, or one name meaning two things. |
| 81 | Don't Think Outside the Box—Find the Box | P | — |
| 82 | Don't Go into the Code Alone | P | — |

## 9. Pragmatic Projects

| # | Tip | R | In code, look for |
|---|---|---|---|
| 83 | Agile Is Not a Noun; Agile Is How You Do Things | P | — |
| 84 | Maintain Small Stable Teams | P | — |
| 85 | Schedule It to Make It Happen | P | — |
| 86 | Organize Fully Functional Teams | P | — |
| 87 | Do What Works, Not What's Fashionable | C | Process/tooling added because it's trendy (overlaps Tip 19). |
| 88 | Deliver When Users Need It | P | — |
| 89 | Use Version Control to Drive Builds, Tests, and Releases | C | Build/release steps living outside the repo or CI. |
| 90 | Test Early, Test Often, Test Automatically | C | Tests not wired into CI; manual-only verification steps. |
| 91 | Coding Ain't Done 'Til All the Tests Run | C | Skipped/disabled tests in the diff; `.only`/`.skip` left in. |
| 92 | Use Saboteurs to Test Your Testing | C | Tests that would still pass if the code were broken (assert nothing meaningful, over-mocked). |
| 93 | Test State Coverage, Not Code Coverage | C | Tests chasing line coverage while missing states: empty, error, boundary, concurrent, unauthorized. |
| 94 | Find Bugs Once | C | A bug fixed without a regression test. |
| 95 | Don't Use Manual Procedures | C | README steps or scripts that require manual edits; one-off hand migrations. |
| 96 | Delight Users, Don't Just Deliver Code | P | — |
| 97 | Sign Your Work | P | Anonymous or misleading commit messages; code nobody would want their name on. |
| 98 | First, Do No Harm | C | Changes that could destroy data or harm users without safeguards (no confirmation, no backup, irreversible migrations). |
| 99 | Don't Enable Scumbags | C | Dark patterns, excessive data collection, PII logged or shipped to third parties, weak privacy defaults. |
| 100 | It's Your Life. Share it. Celebrate it. Build it. AND HAVE FUN! | P | — |
