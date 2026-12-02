# Branch coverage tools by ecosystem

Use the project's existing coverage setup if there is one, and make sure **branch** coverage is on. Write reports to the scratchpad where the tool allows it, and remove any artifacts you create in the repo. Flags change between versions, so check `--help` before guessing.

## Contents
- Python
- JavaScript / TypeScript
- Java / Kotlin
- C# / .NET
- Go
- Rust
- PHP
- Ruby
- C / C++
- No tool available

---

## Python — coverage.py
- **With pytest-cov (if installed):** `pytest --cov=<pkg> --cov-branch --cov-report=term-missing --cov-report=json:<scratchpad>/cov.json`
- **Plain:** `coverage run --branch --data-file=<scratchpad>/.coverage -m pytest` (or `-m unittest`), then `coverage report -m --data-file=<scratchpad>/.coverage` and `coverage json -o <scratchpad>/cov.json --data-file=...`
- **Branch data:** the `Missing` column lists partial branches as `12->15` (line 12 never jumped to 15) and `12->exit`. In the JSON output, each file's `missing_branches` array holds the same data.
- **Ephemeral:** `uvx coverage …` or a throwaway venv in the scratchpad. coverage.py must import the project, so install it into the venv in editable mode.

## JavaScript / TypeScript
- **Jest:** `npx jest --coverage --coverageReporters=text --coverageReporters=json-summary --coverageReporters=json --coverageDirectory=<scratchpad>/cov --collectCoverageFrom='<glob>'`. Istanbul tracks branches by default. Read the `% Branch` column. `coverage-final.json` has a `branchMap` and `b` hit counts per branch.
- **Vitest:** `npx vitest run --coverage --coverage.reporter=text --coverage.reporter=json --coverage.reportsDirectory=<scratchpad>/cov`. This needs `@vitest/coverage-v8` or `@vitest/coverage-istanbul`. If neither is installed, use c8 or ask.
- **Node built-in test runner:** `node --test --experimental-test-coverage` (add `--test-coverage-include='src/**'` on newer Node versions). It prints a `branch %` column and uncovered lines per file, with no dependencies. The text table lists only uncovered **lines**, so a one-line `if (x) throw …` looks covered even when the throw never ran. For exact branches, add `--test-reporter=lcov --test-reporter-destination=<scratchpad>/lcov.info`.
- **Any Node command (c8):** `npx -y c8 --reporter=text --reporter=json --report-dir=<scratchpad>/cov <test command>`. It uses V8 coverage and reports branches.
- **Mocha and others:** wrap the run with c8, or with `nyc` if it is already configured.
- **Reading lcov (any tool):** each `BRDA:<line>,<block>,<branch>,<hits>` record with hits `0` or `-` is an untested branch at that line. `BRF` and `BRH` give the branches found and hit. Prefer this over a text table's "uncovered lines" column, which hides untaken branches on lines that did run.

## Java / Kotlin — JaCoCo
- **Maven (no pom change):** `mvn -q org.jacoco:jacoco-maven-plugin:prepare-agent test org.jacoco:jacoco-maven-plugin:report`. The report is written to `target/site/jacoco/`. In `jacoco.csv`, the `BRANCH_MISSED`/`BRANCH_COVERED` columns are per class. `jacoco.xml` has `<line nr= mb= cb=>` entries, which give missed and covered branches per line.
- **Gradle:** needs the `jacoco` plugin (ask if it is absent), then run `./gradlew test jacocoTestReport`. Reports are written to `build/reports/jacoco/`.
- **Kotlin:** JaCoCo works, but Kover (`./gradlew koverXmlReport`) understands Kotlin-generated code better. Expect some compiler-generated branches (null checks, `when`) that are not real behaviors. Exclude them from the analysis and mention that.

## C# / .NET — coverlet
- `dotnet test --collect:"XPlat Code Coverage" --results-directory <scratchpad>/cov`. Most test project templates already reference `coverlet.collector`. It produces `coverage.cobertura.xml`, where `branch-rate` is set per class and `condition-coverage` per line.
- Optionally summarize with `reportgenerator` if it is installed.

## Go
- `go test -coverprofile=<scratchpad>/cover.out ./...` then `go tool cover -func=<scratchpad>/cover.out`.
- **Statement coverage only:** Go has no native branch coverage. Report the statement % and build the **static branch inventory** (SKILL.md §2.3) for the target, labeled estimated. `go tool cover -html` helps find unexecuted blocks inside `if`/`switch`.

## Rust
- `cargo llvm-cov --branch` gives branch coverage but requires a nightly toolchain. On stable, use `cargo llvm-cov` (line and region coverage) plus the static branch inventory. Install with `cargo install cargo-llvm-cov`, which is a user-level tool, not a project dependency.
- `cargo tarpaulin` gives line coverage. Its branch support is limited.

## PHP — PHPUnit
- `XDEBUG_MODE=coverage vendor/bin/phpunit --coverage-text --path-coverage` gives branch and path coverage. It requires Xdebug. PCOV gives line coverage only.

## Ruby — SimpleCov
- Branch coverage requires `enable_coverage :branch` in the SimpleCov setup. If it is not configured, ask before adding it, or run with an inline require: `ruby -r./<scratchpad>/simplecov_branch.rb -S rspec`, where that file calls `SimpleCov.start { enable_coverage :branch }`. Results go to `coverage/.resultset.json`.

## C / C++
- **gcc/gcov:** build with `--coverage`, run the tests, then run `gcovr --txt-metric branch` (newer gcovr) or `gcovr --branches`.
- **clang:** `-fprofile-instr-generate -fcoverage-mapping`, then `llvm-cov report --show-branch-summary` and `llvm-cov show --show-branches=count`.
- If this requires a rebuild the project doesn't support, use the static branch inventory.

## No tool available
Use the static branch inventory (SKILL.md §2.3). List every decision point in the target with its `file:line`, mark each side as exercised or not by tracing the tests, and label the result **estimated**.
