---
name: codebase-design
description: Design or improve modules, interfaces, seams, and adapters so complexity is hidden behind a small testable surface. Use when a module is hard to change, difficult to test, shallow, tightly coupled, or crossing unclear boundaries.
---

# Codebase Design

Use a shared vocabulary for design decisions:

- **Module** — a unit with an interface and implementation.
- **Interface** — everything a caller must know, including invariants, ordering,
  error modes, configuration, and performance characteristics.
- **Depth** — how much useful behavior the caller gets per unit of interface.
- **Seam** — where behavior can be changed without editing the caller.
- **Adapter** — a concrete implementation that satisfies an interface at a
  seam.
- **Leverage** — capability reused across callers and tests.
- **Locality** — knowledge and change concentrated in one place.

Use `architecture` for system-level boundaries and cross-layer flows. Use this
skill for the module-level interface, seam, and coupling decisions inside or
between those system boundaries.

## Design method

1. Identify the changed behavior, callers, data ownership, and existing tests.
2. Apply the deletion test to suspected wrappers: if deleting the module merely
   moves complexity to every caller, it may be earning its keep; if complexity
   disappears, it is likely shallow or accidental.
3. Prefer a small interface with a deep implementation. Hide ordering,
   invariants, retries, and failure policy behind the interface when callers do
   not need to control them.
4. Do not introduce a hypothetical seam for one adapter. Two real adapters or
   a demonstrated variation justify a seam; otherwise keep the design local.
5. Put tests at the highest interface that observes the behavior. If callers
   and tests must reach through the interface, reconsider the module shape.
6. For consequential changes, sketch two viable interfaces and compare depth,
   locality, leverage, seam placement, migration cost, and failure handling.

Do not use this skill as permission for a broad refactor. Propose the smallest
deepening change that improves the current path, and separate cleanup from the
behavior needed now.

## Output

Describe the current and proposed module, interface, seam, adapters, invariants,
tests, alternatives rejected, and the evidence that the change improves
locality or leverage.
