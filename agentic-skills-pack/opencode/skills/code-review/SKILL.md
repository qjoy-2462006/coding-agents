---
name: code-review
description: Perform an independent, evidence-based review of a change for correctness, specification conformance, maintainability, error handling, data integrity, and test adequacy. Use when reviewing a diff or pull request before merge.
---

# Code Review Skill

Review the requested diff, not an imagined implementation.

## Workflow

1. Read repository instructions and the requested behavior.
2. Inspect status and diff, including affected tests and migrations.
3. Trace one representative path from input to side effect.
4. Check authorization, validation, error paths, resource cleanup, and
   concurrency where relevant.
5. Compare behavior with acceptance criteria.
6. Check tests for critical success, failure, and boundary cases.
7. Run available formatter, linter, type-check, build, and targeted tests.
8. Report findings by severity and exact location.

## Output

- Blocking findings first
- Non-blocking risks second
- Tests and checks run
- Remaining uncertainty
- A short approval or request-for-changes conclusion

Do not make production changes unless the user explicitly asks for fixes.
