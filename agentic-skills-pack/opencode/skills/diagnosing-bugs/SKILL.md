---
name: diagnosing-bugs
description: Diagnose hard bugs, regressions, intermittent failures, and performance incidents with a tight reproducible feedback loop before proposing a fix. Use when behavior is broken, throwing, flaky, slow, or unexplained.
---

# Diagnosing Bugs

Do not begin with a plausible theory. First build a small, deterministic signal
that goes red on the user's exact symptom and can later go green after the fix.

## Diagnosis loop

1. Redact secrets from commands, logs, fixtures, traces, and captured output.
2. Build the tightest available loop: a failing test, CLI fixture, HTTP script,
   browser assertion, replay, throwaway harness, or bounded property loop.
3. Reproduce the exact symptom multiple times and minimise the input, code path,
   configuration, and data until every remaining part is load-bearing.
4. Write three to five ranked hypotheses before testing any one of them.
5. Test hypotheses with the smallest discriminating experiment. Instrument only
   the relevant seam and remove temporary instrumentation after the diagnosis.
6. For asynchronous or flaky behavior, wait on a bounded condition or observable
   state with a timeout and diagnostic output; do not use arbitrary fixed sleeps
   as proof of readiness.
7. Fix the smallest root cause, then run the original red loop and a focused
   regression suite.
8. Record residual risk, unvalidated environments, and what would make the bug
   recur.

If no red-capable loop can be built, stop and say what was attempted. Ask for a
redacted artifact, access to the reproducing environment, or explicit approval
for temporary instrumentation. Do not fill the evidence gap with speculation.

If the user asked for diagnosis only, stop after the evidence-backed root cause
and remediation recommendation. Do not change code or production state without
explicit authorization to fix the bug.

## Safety

Keep retries, polling, fuzz iterations, log collection, and reproduction loops
bounded. Do not mutate production data to reproduce a bug. Use a disposable
fixture or an isolated environment, and state any approximation.

## Completion

Report the exact reproducer, minimised case, ranked hypotheses, experiments,
root cause, fix, regression evidence, checks not run, and residual risk.
