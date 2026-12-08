---
name: triage
description: Triage issues or pull requests through explicit category and state transitions, verify the reported claim, and produce an agent-ready brief. Use explicitly when managing a project's work queue.
disable-model-invocation: true
---

# Triage

Treat triage as a state machine, not an inbox label sweep. Read the workflow
overlay before querying or mutating a tracker.

## Roles and states

Use exactly one category and one state per item. The default categories are
`bug` and `enhancement`; the default states are `needs-triage`, `needs-info`,
`ready-for-agent`, `ready-for-human`, and `wontfix`. Use project mappings when
they differ, and flag conflicting labels instead of guessing.

## Process

1. Show unlabeled items, needs-triage items, and needs-info items with new
   reporter activity, oldest first.
2. For a selected issue or PR, read its full body, comments, labels, metadata,
   and diff when applicable. Search for existing implementations and prior
   rejected requests.
3. Verify the reported bug or claimed change with a bounded, relevant check.
4. Recommend category/state and explain the evidence. Grill only the missing
   decisions, then write a durable agent or human brief.
5. Show the exact label/comment/state mutation and wait for confirmation before
   publishing it. Any AI-generated tracker comment must begin with an explicit
   AI-generated disclaimer.

Do not triage into the global framework's own repository unless that is the
configured target. Do not create labels or close issues as an incidental step.

## Completion

Report the evidence, recommended transition, unanswered questions, and whether
anything was actually written to the tracker.
