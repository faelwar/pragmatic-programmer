# Test smell catalog

The smells and causes of *xUnit Test Patterns* (Meszaros, 2007), Part II. The names are the book's. The detection signals and "don't flag" guidance are this project's own interpretation for code review. Cite findings as **Smell — Cause**.

Families:
- **Code smells**: visible when reading test code.
- **Behavior smells**: visible when tests are run (or inferred from their causes).
- **Project smells**: visible at team or project level, through evidence in the repo.

## Contents
- Code smells: Obscure Test · Conditional Test Logic · Hard-to-Test Code · Test Code Duplication · Test Logic in Production
- Behavior smells: Assertion Roulette · Erratic Test · Fragile Test · Frequent Debugging · Manual Intervention · Slow Tests
- Project smells: Buggy Tests · Developers Not Writing Tests · High Test Maintenance Cost · Production Bugs

---

# Code smells

## Obscure Test
A reader cannot tell at a glance what the test verifies or why the expected result is right.

| Cause | Signals in code | Remedy |
|---|---|---|
| **Eager Test** | one test exercises several SUT behaviors in sequence (act, assert, act, assert…); names like `testOrderLifecycle`, `test_everything` | Single-Condition Test (split by behavior); Four-Phase Test |
| **Mystery Guest** | expected or input values come from somewhere not visible in the test: data files (`fixtures/*.json`, `.sql`, `.csv`), DB rows seeded elsewhere, env vars, a shared fixture defined far away | Fresh Fixture built inline or via Creation Method; In-line Resource; at least name the data with intent |
| **General Fixture** | a big `setUp`/`beforeEach`/conftest fixture builds more than any single test uses; tests use different slices of it | Minimal Fixture; Delegated Setup with Creation Methods per test |
| **Irrelevant Information** | many literal values and constructor arguments that do not affect the outcome, hiding the few that do | Creation Method / Test Data Builder with defaults; pass only what matters |
| **Hard-Coded Test Data** | literals repeated between setup and assertion with no stated relationship (`price: 37.5` … `expect(total).toBe(41.25)`) | Derived Value (compute the expectation from inputs); Symbolic Constant; Generated Value for irrelevant unique data |
| **Indirect Testing** | the SUT is tested through another object or the UI rather than its own interface, so failures point at the wrong place | test the object directly; Humble Object to extract logic from hard-to-reach layers |

**Don't flag:** a long test that verifies one behavior with many necessary steps (e.g. an end-to-end user journey, labeled as such); a shared fixture of immutable reference data that every test actually uses.

## Conditional Test Logic
The test contains code that may or may not execute, so you cannot be sure what was verified.

| Cause | Signals in code | Remedy |
|---|---|---|
| **Flexible Test** | `if`/`switch` on environment, time, platform, or SUT state choosing what to assert | separate deterministic tests per case; control the condition with a Test Double |
| **Conditional Verification Logic** | `if (result) { expect(...) }`, assertions inside loops over possibly-empty collections, `try { … } catch { assert … }` | Guard Assertion; Custom Assertion; Expected Object compared as a whole |
| **Production Logic in Test** | the test recomputes the expected value with the same algorithm as the SUT (loops, formulas mirroring production) | hard-code a hand-verified expected value, or a simpler independent derivation |
| **Complex Teardown** | teardown with branches, try/catch, or cleanup ordering logic | Automated Teardown; Transaction Rollback Teardown; Fresh Fixture that needs no teardown |
| **Multiple Test Conditions** | a hand-rolled loop over input/expected pairs inside one test | Parameterized Test (framework-native: `parametrize`, `it.each`, `@ParameterizedTest`, table-driven subtests) |

**Don't flag:** framework-native parameterization; Go table-driven tests using `t.Run`; helper functions containing logic that are themselves tested.

## Hard-to-Test Code
The production code resists testing, which shows up as convoluted tests.

| Cause | Signals | Remedy |
|---|---|---|
| **Highly Coupled Code** | tests must build large object graphs, patch module internals (`jest.mock` of deep paths, `monkeypatch` of private functions), or use a real DB to test a calculation | Dependency Injection / Dependency Lookup; Test Double; extract pure logic |
| **Asynchronous Code** | tests use `sleep`/polling/arbitrary timeouts to wait for the SUT | Humble Object: test the logic synchronously, keep the async shell thin |
| **Untestable Test Code** | test helpers so complex they would need their own tests, and have none | simplify; test the helpers; Test Utility Method with clear contract |

Report Hard-to-Test Code as a finding against the **production** file, citing the tests that suffer.

## Test Code Duplication
The same test code is repeated across tests.

| Cause | Signals | Remedy |
|---|---|---|
| **Cut-and-Paste Code Reuse** | near-identical setup or assertion blocks across tests or files | Creation Method; Custom Assertion; Test Utility Method; Parameterized Test |
| **Reinventing the Wheel** | a new helper duplicating one that already exists in the suite's helpers or factories | reuse the existing helper; consolidate into a Test Helper |

**Don't flag:** short, readable repetition that keeps each test self-explanatory. Some duplication in tests is the price of clarity, so look for the "three strikes" level.

## Test Logic in Production
Production code contains logic that exists only for tests.

| Cause | Signals | Remedy |
|---|---|---|
| **Test Hook** | `if (process.env.NODE_ENV === 'test')`, `if TESTING:`, flags that alter behavior under test | Dependency Injection of a Test Double; Test-Specific Subclass |
| **For Tests Only** | methods/constructors only called from tests (`resetForTests()`, `_setStateForTest`), visibility widened "for testing" | Back Door Manipulation through a legitimate interface; Test-Specific Subclass; redesign |
| **Test Dependency in Production** | production modules importing test utilities, mocks or fixtures | move shared code to a production module, or invert the dependency |
| **Equality Pollution** | `equals`/`__eq__` implemented (or changed) on a domain object just so tests can compare it | Custom Assertion or Expected Object comparison in tests |

**Don't flag:** project-sanctioned seams such as `@VisibleForTesting` when the codebase uses them deliberately (note the trade-off at most). Also leave alone configuration that legitimately differs per environment.

---

# Behavior smells

## Assertion Roulette
When the test fails, you cannot tell which assertion failed or why.

| Cause | Signals | Remedy |
|---|---|---|
| **Eager Test** | many assertions about different behaviors in one test | Single-Condition Test |
| **Missing Assertion Message** | several assertions of the same kind with the same type of arguments (e.g. five `assertTrue(...)`), no message, and failure output that would not identify the culprit | Assertion Message; Custom Assertion; Expected Object compared as a whole |

**Don't flag:** multiple assertions on one result when the framework's failure output shows exactly which one failed and the values (e.g. pytest assertion rewriting, Jest `expect` diffs).

## Erratic Test
The test sometimes passes and sometimes fails without code changes.

| Cause | Signals | Remedy |
|---|---|---|
| **Interacting Tests** | tests share mutable state (module-level variables, class attributes, singletons, a Shared Fixture that tests modify); one test depends on another having run | Fresh Fixture; Keep Tests Independent; reset state in setup |
| **Interacting Test Suites** | suites/files collide on the same DB tables, files, ports or global registries | Database Sandbox; unique resources per suite |
| **Lonely Test** | a test passes only when run with others (relies on state left by earlier tests) | make its setup self-sufficient |
| **Resource Leakage** | resources opened in tests and not released (connections, temp files, servers, timers) | Automated Teardown; framework fixtures with cleanup (`yield` fixtures, `afterEach`, `using`/try-with-resources) |
| **Resource Optimism** | tests assume an external resource exists (a local DB, a file path, network, a port free, a specific timezone/locale) | In-line Resource; Fake Object; create the resource in setup |
| **Unrepeatable Test** | first run differs from later runs (e.g. inserts a unique row without cleanup) | Fresh Fixture; Transaction Rollback Teardown |
| **Test Run War** | parallel runs or developers collide on a shared resource | Database Sandbox; per-run unique names |
| **Nondeterministic Test** | uses current time, random values, unordered collections, real `sleep`/timing, thread scheduling | inject a clock / seed; Test Double for time and randomness; compare order-insensitively; await conditions instead of sleeping |

Signals of a team living with this smell: retry plugins (`pytest-rerunfailures`, `jest.retryTimes`, `@RepeatedTest`/`retry` config in CI), "flaky" comments, quarantined tests.

## Fragile Test
The test fails after a change that should not have affected it.

| Cause | Signals | Remedy |
|---|---|---|
| **Interface Sensitivity** | tests drive the SUT through an interface that changes often (UI selectors, positional CLI output, private methods) | test through a stable API; Humble Object; page objects / Test Utility Methods that localize the coupling |
| **Behavior Sensitivity** | tests depend on behavior unrelated to what they verify | Minimal Fixture; Creation Methods so unrelated behavior is configured in one place |
| **Overspecified Software** | mocks verify every call, argument and call order, including incidental ones; `toHaveBeenCalledTimes` everywhere; `verifyNoMoreInteractions` | use stubs for queries and mocks only for the outgoing commands that matter; State Verification where possible |
| **Sensitive Equality** | comparing `toString()`/`str()`/`repr()`/serialized JSON, or broad snapshots, to verify an object | compare the relevant fields; Expected Object; Custom Assertion |
| **Data Sensitivity** | tests depend on the contents of a shared database or data set that other tests or people change | Fresh Fixture; Database Sandbox |
| **Fragile Fixture** | changing a Standard/Shared Fixture for one test breaks other tests | Minimal Fixture per test; Creation Methods |
| **Context Sensitivity** | depends on date/time, locale, timezone, OS, or other environment state | inject the context (clock, locale); Test Double |

**Don't flag:** snapshot tests of small, stable, intentionally-specified output (e.g. a CLI help text) when the project uses them deliberately.

## Frequent Debugging
Failures need manual debugging to locate the cause, because they are not precise enough to point at the defect. Signals: only coarse-grained (integration/E2E) tests for complex logic; missing unit tests around frequently-buggy modules; failures that point at large flows. Remedy: add fine-grained unit tests (Missing Unit Test); Defect Localization through Single-Condition Tests.

## Manual Intervention
A person must do something for the test to run or to be judged.

| Cause | Signals | Remedy |
|---|---|---|
| **Manual Fixture Setup** | READMEs or comments that say "start X / load Y before running tests" | Fresh Fixture or a Setup Decorator / Suite Fixture Setup that provisions it |
| **Manual Result Verification** | tests that print output with no assertions ("check the log") | add assertions; Self-Checking Test |
| **Manual Event Injection** | tests that wait for someone to click, plug in, or trigger something | Test Double for the event source |

## Slow Tests
The suite takes long enough that people avoid running it.

| Cause | Signals | Remedy |
|---|---|---|
| **Slow Component Usage** | unit tests hit a real DB, network, filesystem or framework container | Fake Object / Test Double; In-memory database for unit layer |
| **General Fixture** | heavy per-test setup that most tests don't need | Minimal Fixture; Shared Fixture for genuinely immutable expensive data |
| **Asynchronous Test** | real `sleep`s or long timeouts | Humble Object; fake timers / injected clock |
| **Too Many Tests** | one suite runs everything with no faster subset | split into fast/slow subsets; run the fast suite on every change |

---

# Project smells

Report these only with evidence from the repository.

## Buggy Tests
Tests that are themselves wrong, so they give wrong verdicts. Evidence: assertions that compare a value with itself, expected values copied from the actual output, tests with no assertions. Often caused by Obscure Test, Fragile Test and Hard-to-Test Code.

## Developers Not Writing Tests
Evidence: production changes in recent history with no test changes; modules with no tests. Causes from the book: Not Enough Time, Hard-to-Test Code, Wrong Test Automation Strategy. Mention this smell only when the git history shows the pattern, and frame it around the code, not the people.

## High Test Maintenance Cost
Evidence: test files among the most frequently changed files; changes to one production file routinely touching many test files. Usually downstream of Fragile Test, Obscure Test and Test Code Duplication. Report the upstream smells as findings and mention this one in the verdict.

## Production Bugs
Bugs escape despite the suite. Causes:

| Cause | Evidence in repo |
|---|---|
| **Infrequently Run Tests** | tests not run in CI, or only on a nightly/manual job |
| **Lost Test** | `@skip`/`xit`/`it.skip`/`@Ignore`/`@Disabled`/`t.Skip` without a tracked reason; commented-out tests; test files the runner's glob doesn't match; test classes missing the annotation/prefix the runner needs |
| **Missing Unit Test** | complex logic covered only by coarse tests |
| **Untested Code** | modules or branches with no test reaching them |
| **Untested Requirement** | a stated behavior (README, spec, ticket) with no test |
| **Neverfail Test** | a test that cannot fail: assertions inside a `try` whose `catch` swallows the failure, assertions in a callback/promise not awaited or never invoked, `expect(x)` with no matcher call, asserting on a mock's own return value, missing `expect.assertions(n)` in async callback tests |

Neverfail Test and Lost Test are usually **Critical** because they give false confidence.
