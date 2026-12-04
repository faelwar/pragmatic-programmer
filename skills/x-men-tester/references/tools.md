# Mutation tools by ecosystem

For each: how to run it, how to scope it to the target, how to run it without touching the project's manifests, and where results land. Prefer the project's existing config if it has one. Flags drift between versions — if a command fails, check `--help` for the installed version rather than guessing.

## Contents
- JavaScript / TypeScript — StrykerJS
- Python — mutmut, cosmic-ray
- Java / Kotlin (JVM) — PIT
- C# / .NET — Stryker.NET
- Scala — stryker4s
- Rust — cargo-mutants
- Go — gremlins, go-mutesting
- PHP — Infection
- Ruby — mutant
- Swift — muter
- C / C++ — Mull
- Anything else — manual campaign

---

## JavaScript / TypeScript — StrykerJS
- **Run:** `npx stryker run` (uses `stryker.config.{json,mjs,js}` if present).
- **Ephemeral (no manifest change):** `npx -y -p @stryker-mutator/core -p @stryker-mutator/<runner>-runner stryker run --testRunner <runner> --mutate "<glob>"` where runner is `jest`, `vitest`, `mocha`, `karma` or `jasmine`. Add `-p @stryker-mutator/typescript-checker --checkers typescript` to drop type-invalid mutants in TS.
- **Scope:** `--mutate "src/pricing/**/*.ts"` (comma-separate globs; prefix `!` to exclude). `--incremental` reuses previous results on re-runs.
- **Results:** `--reporters json,html,clear-text` → `reports/mutation/mutation.json` (statuses: `Killed`, `Survived`, `NoCoverage`, `Timeout`, `CompileError`, `RuntimeError`, `Ignored`) and `reports/mutation/mutation.html`.
- **Sandbox:** yes — mutates a copy in `.stryker-tmp/`.

## Python — mutmut
- **Run:** `mutmut run`, then `mutmut results` (lists non-killed mutants) and `mutmut show <mutant-name>` for each diff.
- **Ephemeral:** install into the project's active venv only with consent; otherwise create a throwaway venv in the scratchpad that installs the project (`pip install -e .` plus test deps) and mutmut.
- **Scope:** `[tool.mutmut]` in `pyproject.toml` (`paths_to_mutate`, `tests_dir`) or `setup.cfg [mutmut]`. If the project has no config, pass the equivalent CLI options supported by the installed version (`mutmut run --help`) rather than writing config into their repo.
- **Results:** `mutmut results`; per-mutant diff via `mutmut show`. mutmut 3 works from a copy in `mutants/` (add nothing to the repo; delete `mutants/` and `.mutmut-cache` afterwards if they were created and the user did not already have them).
- **Notes:** mutmut 3 needs fork support (Linux/macOS; on Windows use WSL). Uses pytest by default.

## Python — cosmic-ray (alternative)
- `cosmic-ray new-config config.toml` → `cosmic-ray init config.toml session.sqlite` → `cosmic-ray exec config.toml session.sqlite` → `cr-report session.sqlite` (and `cr-html session.sqlite > report.html`). Keep the config and session files in the scratchpad.

## Java / Kotlin — PIT (pitest)
- **Maven:** `mvn -q org.pitest:pitest-maven:mutationCoverage -DtargetClasses='com.acme.pricing.*' -DtargetTests='com.acme.pricing.*Test' -DoutputFormats=XML,HTML` — runs without editing `pom.xml`. JUnit 5 requires the `pitest-junit5-plugin`; if it's not configured, it must be added to the plugin's dependencies (ask first).
- **Gradle:** requires the `info.solidsoft.pitest` plugin in the build script (ask first), then `./gradlew pitest`.
- **Results:** `target/pit-reports/mutations.xml` (Maven) or `build/reports/pitest/` (Gradle); statuses `KILLED`, `SURVIVED`, `NO_COVERAGE`, `TIMED_OUT`, `MEMORY_ERROR`, `RUN_ERROR`.
- **Sandbox:** yes — mutates bytecode in memory.
- **Kotlin:** works on the bytecode; expect some unviable/equivalent mutants from compiler-generated code (null-checks, data class methods) — triage them as equivalent.

## C# / .NET — Stryker.NET
- **Run:** `dotnet stryker` from the test project directory (or `--project <name>.csproj` / `--solution`).
- **Ephemeral:** `dotnet tool install --tool-path "<scratchpad>/tools" dotnet-stryker` then run `"<scratchpad>/tools/dotnet-stryker"` — avoids a local tool manifest.
- **Scope:** `--mutate "**/Pricing/*.cs"`; `--since:main` for changed code only.
- **Results:** `--reporter json --reporter html` → `StrykerOutput/<timestamp>/reports/`.

## Scala — stryker4s
- `sbt stryker` with the `sbt-stryker4s` plugin (needs `project/plugins.sbt` entry — ask first). Scope with `stryker4s.mutate` in `stryker4s.conf`. Reports in `target/stryker4s-report/`.

## Rust — cargo-mutants
- **Run:** `cargo mutants` (install with `cargo install --locked cargo-mutants` — a user-level tool, not a project dependency).
- **Scope:** `--file src/pricing.rs` (repeatable), `--in-diff <diff-file>` for changed code only, `--list` to preview count before running, `-j <n>` for parallel jobs.
- **Results:** `mutants.out/` — `caught.txt`, `missed.txt`, `timeout.txt`, `unviable.txt`, `outcomes.json`, and per-mutant diffs. Use `--output <scratchpad>` to keep it out of the repo.
- **Sandbox:** yes — builds in a temp copy.

## Go — gremlins
- **Run:** `gremlins unleash [path]` (install `go install github.com/go-gremlins/gremlins/cmd/gremlins@latest`).
- **Scope:** the package path argument; `--exclude-files` regex; `--dry-run` to preview.
- **Results:** `--output <file.json>`; statuses `KILLED`, `LIVED`, `NOT COVERED`, `TIMED OUT`, `NOT VIABLE`.
- **Alternative:** `go-mutesting` (avito-tech fork) — `go-mutesting ./pricing/...`.

## PHP — Infection
- **Run:** `vendor/bin/infection` (or the PHAR, which avoids a composer change: download `infection.phar` into the scratchpad).
- **Needs coverage:** Xdebug or PCOV enabled, or phpdbg.
- **Scope:** `--filter=src/Pricing/`, `--git-diff-lines --git-diff-base=main` for changed lines, `--threads=max`.
- **Results:** `--logger-html=<path>` and the `logs` section in `infection.json5` (`json`, `text`); statuses `killed`, `escaped` (= survived), `uncovered`, `timeout`, `errored`.

## Ruby — mutant
- `bundle exec mutant run --include lib --require <lib> --use rspec -- 'Pricing*'` (needs `mutant` and `mutant-rspec`/`mutant-minitest` in the bundle — ask first). Free for open source; commercial projects need a license — mention this and offer the manual campaign instead.

## Swift — muter
- `muter init` (writes `muter.conf.yml` — put it in the scratchpad if possible, or ask) then `muter`. Scope via `exclude` / `--files-to-mutate`. Requires macOS + Xcode.

## C / C++ — Mull
- Requires building with Clang plus the Mull compiler plugin (`-fpass-plugin=...mull-ir-frontend`), then `mull-runner <test-binary>`. Setup is invasive; unless the project already has it wired, use the manual campaign.

## Anything else
No mature tool (Elixir, Dart, Lua, shell, SQL…), or the tool won't run → manual campaign (SKILL.md §4) with `references/operators.md`.
