---
name: test
description: Write and run a small, high-value set of tests for the code being changed. Focus on critical business logic, public APIs, edge cases, regressions, and bug fixes — not exhaustive coverage. Prefer behavior-focused tests over implementation details. Reuse and extend existing tests instead of creating duplicates. Keep the test suite fast and maintainable. Run only the relevant tests when possible, and report failures with concise explanations. Use when the user asks to add tests, write tests, test a feature, verify a bug fix with a test, or after implementing a change that should be covered by tests.
---

# Test Skill

Read the selected domain pack before choosing high-value scenarios. Generic
testing principles belong here; domain invariants, state transitions, and
security cases belong in the domain pack.

For domains involving authentication, payments, inventory, personal data,
multi-tenancy, or concurrent writes, include failure-path and isolation tests.
Prefer integration tests for database constraints and transaction boundaries.
Do not mark a workflow safe because only its frontend behavior was tested.

Write and run a small, high-value test suite for the code being changed. This
skill is meant to be invoked by the main agent after writing or modifying code,
or manually when the user asks for tests.

## Principles

1. **High value only** — test critical business logic, public APIs, edge cases,
   regressions, and bug fixes. Do NOT write tests for every function or field
   just to increase coverage. Low-value or redundant tests are worse than no
   tests — they slow the suite and create maintenance burden.
2. **Behavior over implementation** — assert on outputs, side effects, HTTP
   status codes, and rendered UI text. Do NOT assert on internal call counts,
   private state, or exact class names unless the user explicitly asks.
3. **Reuse first** — read the existing test files before writing new ones.
   Extend helpers, fixtures, and mocks already in the project. Never create a
   duplicate test for the same behavior.
4. **Fast suite** — run only the relevant tests when possible (targeted file
   paths, `-t` name filters). Avoid triggering full-suite runs for a small
   change unless the user asks or the change touches shared code.
5. **One suite per layer** — match the project's existing framework (Vitest,
   Jest, pytest, etc.). Do not introduce a second test framework.

## Workflow

1. **Identify the change** — read the diff (`git diff` / `git status`) or ask
   the user what was just changed. Determine the blast radius: which public
   behaviors could break.
2. **Inventory existing tests** — glob for test files covering the same area.
   Note helpers/setup you can reuse.
3. **Choose the smallest high-value set** — for each critical behavior, decide:
   - Is there already a test? Extend it rather than adding a new one.
   - Is this behavior critical (auth, money, data loss, public API contract)?
     If not, skip it.
4. **Write the tests** — clear arrange/act/assert, one behavior per test,
   descriptive names that state the behavior (not the method name).
5. **Run only the relevant tests** — e.g. `npx vitest run src/auth`, `npm test
   -- auth`, `pytest tests/test_auth.py`. Do not run the entire suite unless
   the change is cross-cutting.
6. **Fix failures honestly** — if a test fails:
   - First confirm the test is wrong (bad expectation) → fix the test.
   - If the code is wrong → report it to the main agent / user; do not silently
     change production code unless the user asked you to fix the bug.
   - Never weaken an assertion just to make the suite green.
7. **Report concisely** — list: tests added/extended, tests run, pass/fail
   counts, and for any failure a one-paragraph explanation of root cause and
   what you recommend.

## What NOT to do

- Do not write snapshot tests for trivial UI unless the project already uses
  them heavily.
- Do not mock everything — prefer real objects for pure logic; mock only at
  true boundaries (network, clock, filesystem).
- Do not add coverage thresholds or CI config unless asked.
- Do not refactor production code as part of writing tests unless the user
  asks; tests-first sometimes reveals a need for refactoring, but surface that
  as a recommendation.
