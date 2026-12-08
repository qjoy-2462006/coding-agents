---
name: wayfinder
description: Map a large multi-session effort as decision tickets until the route to a spec or implementation is clear. Use explicitly when the destination is too large or uncertain for one agent session.
disable-model-invocation: true
---

# Wayfinder

Find the route before executing it. Wayfinding produces decisions, not
implementation deliverables.

## Map

1. Name the destination in one or two lines. It may be a spec, a decision, or
   a change whose route is currently unclear.
2. Create an index with destination, notes, decisions so far, not-yet-specified
   questions, and out-of-scope items.
3. Create child decision tickets, each sized for one fresh context window and
   labelled by type: research, prototype, grilling, or task.
4. Claim one ticket before working it. Use names in human-facing text; keep
   issue IDs and URLs inside links rather than using them as the only identity.
5. Resolve the frontier one decision at a time. Use native tracker blocking when
   available, otherwise use the local overlay's documented `Blocked by` form.

Do not start implementation while the map still contains a load-bearing
decision. When the route is clear, hand off to `to-spec`, `to-tickets`, or
`implement` and report the remaining execution work.
