---
name: to-tickets
description: Break a specification or approved plan into small tracer-bullet tickets with explicit blocking edges and independently verifiable outcomes. Use explicitly before multi-session or multi-agent implementation.
disable-model-invocation: true
---

# To Tickets

Convert a spec into a dependency-aware work graph, not a checklist of
horizontal layers.

## Draft the graph

1. Read the approved spec, project profile, workflow overlay, glossary, ADRs,
   and related code paths.
2. Split the work into narrow vertical slices that cross the necessary layers
   and are demoable or verifiable on their own.
3. Give every ticket a title, outcome, acceptance criteria, test seam, scope,
   risks, and `Blocked by` list.
4. Handle wide mechanical refactors with expand → migrate batches → contract;
   do not pretend they are independent vertical slices.
5. Identify the ready frontier: tickets whose blockers are complete.

Present the proposed granularity and blocking edges before publishing. Ask
whether tickets are too coarse or too fine and whether any edge is a genuine
gate. Publish only after approval, using local markdown or the configured
tracker. Never close or rewrite a parent issue as a side effect.

## Completion

Report the ticket graph, ready frontier, publish target, and any tickets held by
unresolved decisions.
