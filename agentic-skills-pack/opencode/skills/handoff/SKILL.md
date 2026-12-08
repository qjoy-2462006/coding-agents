---
name: handoff
description: Create a compact, redacted handoff for another agent or future session, including current state, evidence, open decisions, residual risk, and suggested skills. Use explicitly when work must cross a context or agent boundary.
disable-model-invocation: true
---

# Handoff

Write the smallest durable context another agent needs to continue safely. Use
the OS temporary directory unless the user explicitly requests a repository
artifact.

Include the timestamp, task objective, current branch/commit, files or tracker
references, work completed, checks and outputs, open decisions, assumptions,
risks, and suggested next skills. State that external state may have changed
and must be rechecked before action.

Do not duplicate a spec, plan, ADR, issue, or diff already captured elsewhere;
link to it. Redact API keys, passwords, private paths, customer data, and
authentication headers. Never use a handoff as permission to continue a
mutation that the user did not authorize.
