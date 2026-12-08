---
name: code-review
description: Perform an independent, evidence-based review of a change for correctness, specification conformance, maintainability, error handling, data integrity, and test adequacy. Use when reviewing a diff or pull request before merge.
---

# Code Review Skill

Review the requested diff, not an imagined implementation.

## Workflow

1. Read repository instructions and the requested behavior.
2. Inspect status and diff, including affected tests and migrations.
3. Run a specification pass: compare the change line by line with the request,
   acceptance criteria, plan, and non-goals. Report missing or extra behavior.
4. Run a quality pass: trace one representative path from input to side effect
   and check authorization, validation, error paths, resource cleanup, and
   concurrency where relevant.
5. Check tests for critical success, failure, and boundary cases. Confirm that
   new regression tests would have failed before the fix when that evidence is
   available.
6. Run available formatter, linter, type-check, build, and targeted tests.
7. Report findings by severity and exact location, separating specification
   findings from quality findings.

## Output

- Blocking findings first
- Non-blocking risks second
- Tests and checks run
- Remaining uncertainty
- A short approval or request-for-changes conclusion

Do not approve a change because it is plausible or because an agent reported
success. Approval requires fresh evidence from the final workspace.

Do not make production changes unless the user explicitly asks for fixes.
