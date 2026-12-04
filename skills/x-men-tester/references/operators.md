# Mutation operators

The catalog for manual campaigns, and the vocabulary for describing mutants in the report regardless of engine. Apply **one** operator per mutant. Prefer the operators marked ★ — they model the bugs humans actually write and have the best signal-to-noise ratio.

| Operator | Example | Typical blind spot it exposes |
|---|---|---|
| ★ Boundary (relational) | `>=` → `>`, `<` → `<=` | no test at the exact threshold |
| ★ Negate condition | `if (ok)` → `if (!ok)` | branch outcome never asserted |
| ★ Remove guard / early return | delete `if (!user) throw …` | invalid-input path untested |
| ★ Return value | `return total` → `return 0` / `null` / `[]` / `""` / `true`↔`false` | caller result never asserted, only "no crash" |
| ★ Arithmetic | `+`↔`-`, `*`↔`/`, `%` → `*` | computed values not checked precisely |
| ★ Constant / off-by-one | `n` → `n + 1`, `0.9` → `0.8`, `1` → `0` | magic numbers in rules not pinned down |
| ★ Logical connector | `&&` ↔ `||` | only one sub-condition ever varied in tests |
| Remove statement / call | delete `repo.save(x)`, `cache.invalidate()` | side effects not verified |
| Exception | change thrown type/message; swallow (`catch → return default`) | tests check "raises" but not what |
| Increment / decrement | `i++` → `i--` | loop behavior untested (watch for timeouts) |
| Unary / sign | `-x` → `x` | sign errors in money/coordinates |
| Collection | `.filter(p)` → identity; `.first()` ↔ `.last()`; sort order flipped | collection contents not asserted |
| Null / optional | `x ?? d` → `x`; `x?.y` → default | absent-value path untested |
| String literal | `"active"` → `""` | status/enum strings unchecked |
| Default argument | change default param value | default path never exercised |
| Async / ordering | drop an `await`; reorder two independent-looking statements | race-sensitive behavior unpinned |

## Choosing sites (manual campaigns)

Roughly, per function under test: every boundary comparison (★ Boundary), every guard clause (★ Remove guard), each distinct return (★ Return value), and arithmetic in business rules (★ Arithmetic / Constant). Then side-effecting calls (Remove statement). That typically yields 3–8 mutants per meaningful function.

Skip: logging and metrics calls, pure formatting, `toString`/`repr`, generated code, and code already flagged as unreachable.

## Spotting equivalent mutants

A mutant is equivalent when no input can make it behave differently. Common shapes:
- Loop bounds where `<` and `!=` coincide because the index only ever increments by 1 from below.
- Mutating a value that is overwritten before it is read.
- Changing `>=` to `>` where the equal case is impossible given an earlier guard.
- Removing a call that is idempotent and already guaranteed elsewhere (e.g. a redundant `sort` before a `min`).
- Changes in a branch whose two sides produce identical results.

If you cannot argue equivalence in one sentence, it is not equivalent — report it as a survivor.
