# Remedy patterns and principles

The patterns from *xUnit Test Patterns* (Meszaros, 2007) that the smell catalog uses as fixes, with one-line explanations in this project's own words. Use these names in the **Fix** line of findings, then say concretely what to change in this codebase.

## Contents
- Principles of test automation
- Test structure
- Fixture setup and teardown
- Result verification
- Test doubles
- Design-for-testability

---

## Principles of test automation
Cite these to explain *why* a fix matters.

- **Write the Tests First**: designing through tests yields testable code.
- **Design for Testability**: build seams into the SUT rather than bolting tests on afterwards.
- **Use the Front Door First**: test through the public interface; go through the back door only when necessary.
- **Communicate Intent**: a test should read as a specification of the behavior.
- **Don't Modify the SUT**: don't change production code just to make it testable in ways that alter behavior.
- **Keep Tests Independent**: each test sets up its own state and can run alone, in any order.
- **Isolate the SUT**: replace dependencies that make tests slow, nondeterministic or hard to set up.
- **Minimize Test Overlap**: each condition is verified by as few tests as practical, so one bug breaks one test.
- **Minimize Untestable Code**: push logic out of hard-to-test layers (UI, threads, frameworks).
- **Keep Test Logic Out of Production Code**
- **Verify One Condition per Test**: one reason to fail per test.
- **Test Concerns Separately**: don't verify unrelated responsibilities together.
- **Ensure Commensurate Effort and Responsibility**: the effort to write a test should be proportional to the risk it covers.

## Test structure
- **Four-Phase Test**: setup → exercise → verify → teardown, visibly separated (Arrange-Act-Assert is the same idea).
- **Single-Condition Test**: one behavior or condition per test.
- **Parameterized Test**: one test body run over a table of inputs and expected outputs, via the framework's native mechanism.
- **Testcase Class per Class / per Feature / per Fixture**: group tests by the SUT class, the feature, or the fixture they need.
- **Test Utility Method / Test Helper**: shared test code with an intention-revealing name.
- **Self-Checking Test**: the test decides pass/fail itself, with no human reading output.

## Fixture setup and teardown
- **Fresh Fixture**: each test builds the state it needs, so no state is shared.
- **Minimal Fixture**: the smallest fixture that makes the test meaningful.
- **Shared Fixture**: state reused across tests. Acceptable only for expensive, **immutable** data.
- **In-line Setup**: setup written in the test body, which is best for readability when it is short.
- **Delegated Setup**: setup moved into Creation Methods called from the test, so intent stays visible.
- **Implicit Setup**: `setUp`/`beforeEach`. Keep it to what every test in the class needs.
- **Creation Method**: a named factory for a ready-to-use test object (`aPaidOrder()`), with defaults for irrelevant fields. A **Parameterized Creation Method** accepts just the fields that matter, and an **Anonymous Creation Method** generates unique values.
- **Test Data Builder** (a common modern variant): a fluent builder with defaults, overridden per test.
- **Lazy Setup / Suite Fixture Setup / Setup Decorator**: build a Shared Fixture once per suite.
- **Database Sandbox**: each developer or test run gets its own isolated database.
- **Back Door Manipulation**: set up or verify state directly (e.g. through the DB) when the front door is impractical.
- **Automated Teardown**: track created resources and release them automatically (framework fixtures with cleanup).
- **Transaction Rollback Teardown**: run each test in a transaction that is rolled back.
- **In-line Resource**: create the file or resource the test needs inside the test instead of depending on an external one.

## Result verification
- **State Verification**: inspect the SUT's resulting state.
- **Behavior Verification**: verify the outgoing calls the SUT made (with spies or mocks). Use it only for calls that matter.
- **Custom Assertion**: a domain-specific assertion (`assertMoneyEquals`, `expectValidInvoice`) that hides comparison details and gives a clear message.
- **Delta Assertion**: assert on the change relative to the state before the action, which suits shared data.
- **Guard Assertion**: replace an `if` in a test with an assertion that fails when the precondition doesn't hold.
- **Expected Object**: build the whole expected object and compare it with one equality assertion.
- **Assertion Message**: add a message when the assertion alone wouldn't say what failed.
- **Derived Value**: compute expected values from inputs in a visibly simple way (e.g. `price * qty`), as opposed to Production Logic in Test.
- **Symbolic Constant / Generated Value**: name meaningful literals; generate irrelevant unique ones.

## Test doubles
- **Dummy Object**: passed only to satisfy a signature and never used.
- **Test Stub**: returns canned answers to the SUT's queries (controls indirect inputs).
- **Test Spy**: records calls so the test can verify them afterwards.
- **Mock Object**: pre-programmed with the calls it expects, and fails on unexpected ones. Overuse leads to Overspecified Software.
- **Fake Object**: a lightweight working implementation (an in-memory repository or fake clock).
- **Configurable vs. Hard-Coded Test Double**: configurable per test, or with fixed behavior.
- **Test-Specific Subclass**: subclass the SUT in tests to expose or override behavior without changing production code.

## Design-for-testability
- **Dependency Injection**: pass collaborators in, so tests can substitute doubles.
- **Dependency Lookup**: get collaborators from a replaceable registry or locator.
- **Humble Object**: move logic out of a hard-to-test shell (UI, thread, framework callback) into a plain object, and leave the shell too simple to need tests. Variants include Humble Dialog, Humble Executable and Humble Transaction Controller.
- **Test Hook**: listed here because it is the anti-pattern behind Test Logic in Production. Prefer Dependency Injection.
