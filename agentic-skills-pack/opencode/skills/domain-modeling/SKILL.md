---
name: domain-modeling
description: Sharpen a project's domain language and decisions by challenging ambiguous terms, testing concrete scenarios, and maintaining a glossary or ADRs. Use when domain terminology, workflows, invariants, or bounded contexts are being defined or changed.
---

# Domain Modeling

Make the project's language precise before the code spreads an ambiguity. This
skill is for changing or sharpening the domain model, not merely reading a
glossary for context.

## Workflow

1. Locate `GLOSSARY.md`, `GLOSSARY-MAP.md`, existing ADRs, the project profile,
   and any domain pack. Read the relevant material before proposing a term.
2. Separate domain concepts from implementation names. Challenge overloaded
   words by proposing precise alternatives and asking which meaning is wanted.
3. Stress-test relationships and state transitions with concrete normal,
   boundary, failure, and concurrent scenarios.
4. Cross-check the proposed model against the code and tests. Surface
   contradictions instead of silently choosing one interpretation.
5. Update the glossary inline when a term is resolved. Keep it free of
   implementation details.
6. Offer an ADR only when the decision is hard to reverse, surprising without
   context, and the result of a real trade-off. Record the alternatives and
   reason, not a transcript of the discussion.

## Project separation

The global pack remains domain-neutral. Domain terms, workflows, invariants,
and context-specific ADRs belong in the target project or its domain pack. If a
project has multiple bounded contexts, use a glossary map and keep each
context's vocabulary close to its code and decisions.

## Output

Report the canonical terms, relationships, invariants, contradictions found,
files updated, and unresolved questions. Never present an implementation detail
as a domain fact.
