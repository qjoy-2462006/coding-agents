---
name: tdd
description: Drive a behavior change or bug fix through a red-green-refactor loop at an agreed public seam. Use when the user asks for test-first work, red-green-refactor, integration tests, or a regression test for a behavior.
---

# Test-Driven Development

Use tests as a feedback loop for behavior, not as a transcription of the
implementation. Work in small vertical slices: one failing test, the smallest
implementation that passes it, then a separately reviewable refactor.

## Before the first test

- Read the project profile, relevant domain glossary, ADRs, and existing tests.
- Identify the highest public interface or seam that can observe the behavior.
- State what each proposed seam catches and what it cannot catch. Ask for
  confirmation when the seam materially changes scope, architecture, or data
  integrity.
- Choose an independent expected result from the specification, a worked
  example, or a known-good fixture. Do not recompute the expected value through
  the same logic as the implementation.

## The loop

1. Write one behavior-focused test that fails for the reported reason.
2. Run it and preserve the failure signal. Confirm it fails because the
   behavior is missing or wrong; a test that merely fails to load is not a
   useful red state.
3. Implement only enough to make that test pass.
4. Run the focused test and the nearest relevant suite.
5. Refactor only after green, keeping the public behavior unchanged.
6. Add the next slice only when the previous slice is green.

Never replace a missing red signal with confidence from manual testing. If the
test passes before the change, revise the test or choose a better public seam.

Prefer real objects and integration boundaries over mocks. Do not test private
methods, internal call counts, snapshots that merely restate constants, or
database internals when a public interface can prove the behavior.

## Completion

Report the seams tested, behaviors covered, failure paths covered, checks run,
and important behavior not covered. A green test suite is evidence for the
tested behavior, not proof that untested boundaries are safe.
