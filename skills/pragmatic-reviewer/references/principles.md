# Principles catalog

Each entry: what it protects, what a violation looks like in code, and when **not** to flag it. Cite principles by the name in the heading.

## Contents
- ETC — Easier To Change (the meta-principle)
- KISS · YAGNI
- DRY · Orthogonality
- SOLID (SRP, OCP, LSP, ISP, DIP)
- Design by Contract · Fail Fast / Crash Early
- Law of Demeter · Tell, Don't Ask
- Composition over Inheritance
- Command–Query Separation · Principle of Least Astonishment
- Separation of Concerns · High Cohesion / Low Coupling
- Explicit over Implicit · Single Source of Truth · Boy Scout Rule

---

## ETC — Easier To Change
**Protects:** the ability to change the system cheaply. Every other principle is a special case of this one.
**Violation:** a likely change (new tariff, new field, new provider) requires touching many unrelated places.
**Use it:** as the tie-breaker when two principles conflict — choose the option that makes the most likely future change cheapest.

## KISS — Keep It Simple
**Protects:** comprehension; fewer moving parts, fewer bugs.
**Violation:** clever one-liners that need a comment to decode; generic frameworks for a single use; deep indirection (factory → builder → strategy) for one behavior; configuration for things that never vary.
**Don't flag:** necessary complexity that mirrors the domain (e.g. real tariff rules). Simple ≠ short.

## YAGNI — You Aren't Gonna Need It
**Protects:** against paying now for speculative futures (Tip 43, Avoid Fortune-Telling).
**Violation:** unused parameters/options "for later"; interfaces with one implementation and no test seam; plugin systems with one plugin; abstract base classes with one child.
**Don't flag:** seams the project's architecture mandates (e.g. adapters around external libs), or abstractions that exist to make the code testable.

## DRY — Don't Repeat Yourself
**Protects:** a single authoritative representation of each piece of **knowledge** (Tip 15).
**Violation:** the same business rule, validation, constant, mapping or schema in two places that must change together; a type hand-written alongside a schema it duplicates; comments restating code (knowledge duplicated in prose).
**Don't flag:** coincidental similarity — two snippets that look alike but encode different knowledge and will evolve independently. Merging them creates coupling. Prefer "three strikes" before extracting.

## Orthogonality
**Protects:** independence — changing A should not affect B (Tip 17, Eliminate Effects Between Unrelated Things).
**Violation:** a UI change requiring a data-layer change; a module that reads another's internals; a function with a boolean flag selecting two unrelated behaviors; global config mutated at runtime.
**Test it:** "If I change the requirement behind this function, how many modules change?" More than one = suspect.

## SOLID

### SRP — Single Responsibility
**Violation:** a unit that changes for more than one reason/stakeholder (fetches + transforms + renders + logs). Names with "And", "Manager", "Util", "Helper" are hints, not proof.
**Don't flag:** small functions that do one cohesive job in several steps.

### OCP — Open/Closed
**Violation:** adding a new variant requires editing a growing `switch`/`if` chain scattered across several places.
**Don't flag:** a single, local switch over a closed set (e.g. a discriminated union with exhaustive check) — that is often the simplest correct design.

### LSP — Liskov Substitution
**Violation:** a subtype that throws "not supported", strengthens preconditions, weakens postconditions, or forces callers to `instanceof`-check.
**Severity hint:** usually High — it silently breaks polymorphic callers.

### ISP — Interface Segregation
**Violation:** clients forced to depend on (or mock) methods they don't use; fat props/options objects passed everywhere.

### DIP — Dependency Inversion
**Violation:** high-level policy importing low-level details directly (business logic calling `axios`, `fs`, a DB driver, `Date.now()`), making it untestable and hard to swap.
**Don't flag:** leaf code at the edge of the system whose job *is* the detail.

## Design by Contract
**Protects:** explicit agreements between caller and callee (Tip 37).
- **Preconditions:** what the routine requires — validated at trust boundaries, asserted (not re-validated defensively everywhere) internally.
- **Postconditions:** what it guarantees — return shapes honored on every path.
- **Invariants:** what is always true of an object/state — not breakable via public mutation.
**Violation:** functions accepting anything and "doing their best"; `null`/`undefined`/empty-string returned to mean error; external data trusted without parsing; invariants broken by exposed mutable fields; a changed signature or semantics without adapting callers.
**Don't flag:** missing runtime checks on internal calls already guaranteed by the type system.

## Fail Fast / Crash Early
**Protects:** against corrupted state propagating (Tips 38–39).
**Violation:** empty `catch {}`; `catch` that logs and continues as if it succeeded; defaulting missing config to a plausible value; `?? 0` hiding a missing required number; "this should never happen" with no assertion.
**Don't flag:** deliberate graceful degradation with an explicit, observable fallback path (logged/metric'd and tested).

## Law of Demeter (Don't Chain Method Calls)
**Protects:** modules from knowing the structure of distant objects (Tips 45–46).
**Violation:** `order.customer.address.city.toUpperCase()` reaching through several objects owned by others; callers that ask for data then make the decision the owner should make.
**Don't flag:** fluent APIs/builders returning `this`, pipelines over plain data (`items.map().filter()`), or plain DTO/record navigation where the structure *is* the contract.

## Tell, Don't Ask
**Violation:** `if (account.getBalance() >= x) account.setBalance(account.getBalance() - x)` — logic that belongs inside the object lives in the caller.

## Composition over Inheritance
**Protects:** against inheritance tax (Tips 51–54).
**Violation:** inheriting to reuse code rather than to express a true is-a; deep hierarchies; subclasses overriding to disable parent behavior; base classes with protected state used by children.
**Prefer:** interfaces/protocols for polymorphism, delegation for reuse, mixins/traits for shared capabilities.

## Command–Query Separation
**Violation:** a "getter" with side effects (caches, mutates, logs as business event); a command whose return value callers depend on for a hidden query.

## Principle of Least Astonishment
**Violation:** a function whose name promises one thing and does another (`validate()` that also saves); mutating an argument; surprising defaults; asymmetric APIs (`open` without `close`).

## Separation of Concerns · High Cohesion / Low Coupling
**Violation:** presentation code containing business rules; data access spread through UI; modules whose parts have nothing to do with each other; dependency cycles; layers bypassed.

## Explicit over Implicit
**Violation:** behavior driven by hidden globals, ambient singletons, implicit ordering of side effects, or magic strings matched elsewhere.

## Single Source of Truth
**Violation:** the same state stored in two places that must be kept in sync manually (e.g. server data copied into a client store and edited there).

## Boy Scout Rule
Leave the code a little better — but **don't** demand unrelated refactors in a focused change. Suggest them as Low findings or follow-ups.
