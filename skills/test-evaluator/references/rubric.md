# Evaluation rubric

For each criterion: what to check, the signals in code, and what each rating requires. Rate the suite in scope, and cite the tests that drive any rating below Strong.

| Rating | General meaning |
|---|---|
| **Strong** | Meets the criterion consistently. Exceptions are rare and trivial. |
| **Adequate** | Mostly meets it. A few isolated gaps with contained cost. |
| **Weak** | A pattern of gaps that reduces the suite's value in this dimension. |
| **Failing** | The gaps are systematic, or one of them gives false confidence. |

---

## 1. Behavior through a public interface, not internal details

**Check:** whether the tests use the API that production callers use (exported functions, public methods, HTTP endpoints, CLI) and assert **observable outcomes**: return values, state visible through the public API, emitted events, and outgoing calls that matter at the boundary.

**Signals of testing internals:**
- Reading or writing private state: `obj._field`, `obj.__dict__`, `(obj as any).secret`, reflection (`setAccessible(true)`, `Whitebox`), `@VisibleForTesting` members used only by tests, `rewire`, or Python name-mangled `_Class__attr`.
- Calling private or underscore-prefixed helpers directly instead of the public method that uses them.
- Mocking parts of the unit under test itself (partial mocks or spies on the SUT's own methods, `jest.spyOn(sut, 'privateHelper')`).
- Asserting the exact sequence or count of internal collaborator calls when only the outcome matters (`toHaveBeenCalledTimes` on query methods, `verifyNoMoreInteractions`).
- Tests that would break under a pure refactoring that leaves behavior unchanged (renaming a private method, changing an internal data structure).

**Not a problem:**
- Mocking or verifying **outgoing commands at architectural boundaries**: email sent, message published, repository saved. These are observable behavior.
- Testing an internal module that is itself a well-defined unit with its own interface.

**Ratings:** Strong: tests survive internal refactors. Adequate: a few tests touch internals for convenience. Weak: a pattern of private-state assertions or self-mocking. Failing: most tests are coupled to implementation, so refactoring means rewriting the tests.

## 2. Deliberately broken code fails with a clear message

**Evidence:** the probe table from SKILL.md §4. Supplement it with static reading where probes did not reach.

**A clear failure message:**
- names the behavior, through a descriptive test name or an assertion message;
- shows expected versus actual values in domain terms;
- points at the right place, meaning the failing test is the one about the broken behavior and not a downstream crash.

**An unclear failure message:**
- boolean assertions on compound expressions (`assert x == y and z`, `assertTrue(a.equals(b))`, `expect(a === b).toBe(true)`, `assert.equal(cond, true)`), which report only `false != true`;
- `assert.ok(result)` or `toBeTruthy()` on values whose content matters;
- whole-object snapshot diffs for a one-field change;
- failures that surface as an exception in unrelated code because the test never asserted the broken value itself.

**Static signals of tests that cannot catch breaks:** no assertion at all; assertions inside `try` blocks whose `catch` swallows the failure; assertions in callbacks that are never awaited or never run; asserting only that "no exception was thrown" or that the result "is not None" or "is defined".

**Ratings:** Strong: every probe was caught with a clear message. Adequate: every probe was caught, with some unclear messages. Weak: at least one probe on important behavior was missed, or most messages were unclear. Failing: several probes were missed, or a test that cannot fail covers core behavior.

## 3. Readable as documentation, with clear Arrange/Act/Assert

**Check:** whether someone who has never seen the code can learn the behavior from the tests.

**Signals of good readability:**
- Test names state the condition and outcome: `withdraw_more_than_balance_is_rejected`, or `it('rejects a withdrawal larger than the balance')`.
- Three visible phases: Arrange (setup), Act (one call to the behavior under test), Assert. They can be separated by blank lines or comments, or by `given/when/then`.
- Only data that matters to the outcome is visible. Irrelevant setup is hidden behind well-named builders or factories.
- Expected values are visibly related to inputs (`100 * 0.9`) or obviously hand-checked.

**Signals of poor readability:**
- Names like `test1`, `testWithdraw`, `works`, `should work`, or `handles edge cases`.
- Several act/assert cycles in one test (a test that walks through a whole scenario step by step).
- Setup that lives far away (a large shared `beforeEach`, fixture files) and decides the outcome.
- Loops or conditionals in the test body. Native parameterization is fine.
- Magic numbers with no visible link to the inputs.

**Ratings:** Strong: the tests read like a specification. Adequate: they are mostly clear, with some vague names or mixed phases. Weak: you have to read the implementation to understand many tests. Failing: the tests obscure intent throughout.

## 4. FIRST

Rate each letter ✓ / ✗ / ? (unknown) and roll up the result. One ✗ on I, R or S caps the rating at Weak. Two or more ✗ means Failing.

| Letter | Check | Evidence |
|---|---|---|
| **Fast** | Unit tests run in milliseconds and the suite runs quickly enough to run on every change. | Measured run time (§2) and the slowest tests (`pytest --durations`, `jest --verbose`, Surefire reports). Look for real `sleep`/`setTimeout` waits, real network, DB or filesystem calls in unit tests, and heavy per-test setup. |
| **Isolated** | Each test sets up its own state and can run alone and in any order. | Module-level or static mutable state touched by tests, shared fixtures that tests modify, tests that pass in the suite but fail alone, and reliance on external services. If cheap, run a single test alone and run the suite in random order. |
| **Repeatable** | The same result every time, everywhere. | Real clock (`Date.now`, `datetime.now`, `LocalDate.now`), unseeded randomness, timezone or locale dependence, ordering of unordered collections, network, and retry or flaky settings in CI. |
| **Self-validating** | The test decides pass or fail with no human judgment. | Missing assertions, results only printed or logged, assertions that cannot fail, and tests marked "check manually". |
| **Timely** | Tests are written with, or before, the code they cover. | Git history: whether commits that change source also change tests, and whether some source files have no tests. Mark it `?` when there is no history. Never speculate about people. |

## 5. Boundaries and error paths, not just the happy path

**Check against the code**, not just the tests. For each behavior in scope, list the following and mark which are tested:

- **Boundaries:** for every comparison against a threshold, test at the threshold, just below it and just above it. Also test empty collections, a single element, many elements, zero, negative values, maximum values and overflow, and null, undefined or None where the type allows them.
- **Error paths:** each `throw`/`raise` and rejected promise, each error return or error result, each validation failure, and each `catch` block. The test should also assert the error's type or message where callers depend on it.
- **Alternate branches:** each `else`, each `switch`/`match` arm, and each short-circuit side.

**Evidence:** the uncovered branches from SKILL.md §2 (hard evidence), together with boundaries that are covered but tested only on one side. Branch coverage can be 100% while the exact threshold value is never tested. Check every comparison operator.

**Ratings:** Strong: every error path and boundary in core logic is tested, and branch coverage of the core logic is at least about 90%. Adequate: there are minor gaps outside the core logic. Weak: there are untested error paths or one-sided boundaries in the core logic. Failing: the tests are happy-path only, or branch coverage of the core logic is below about 60%.

Treat these coverage figures as guides, not targets. Explain the rating in terms of the behaviors that are left untested.
