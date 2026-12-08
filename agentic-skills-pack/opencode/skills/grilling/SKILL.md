---
name: grilling
description: Interview the user to resolve load-bearing decisions in a plan, design, or ambiguous requirement before implementation. Use when the user asks to brainstorm, grill, stress-test, or clarify a consequential choice.
disable-model-invocation: true
---

# Grilling

Build shared understanding before action. This is a decision workflow, not an
implementation skill and not a license to make choices on the user's behalf.

## Method

1. State the objective, constraints, non-goals, and decisions already settled.
2. Draw the decision tree mentally and find the current frontier: questions
   whose prerequisites are already known.
3. Ask one round of frontier questions. Number them, explain why each matters,
   and recommend an answer when there is a sensible default.
4. Wait for the user's answers before asking questions that depend on them.
5. Repeat until no load-bearing decision remains unresolved.

Separate facts from decisions. Inspect the repository, configuration, or
primary sources for facts instead of asking the user to supply facts that can
be checked. Ask the user for preferences, risk tolerance, scope, and decisions
that only they can make.

## Boundaries

- Do not write production code, create tickets, or publish documents while
  only grilling.
- Do not turn every preference into a question; ask only questions that change
  architecture, security, data integrity, scope, or delivery.
- If the user asks to capture resolved domain language or a durable trade-off,
  use `domain-modeling` and update the project's glossary or ADR only after the
  term or decision is actually settled.

## Completion

Finish with a compact decision record containing settled decisions, rejected
alternatives, remaining assumptions, and the next executable step. State that
implementation has not started unless the user explicitly asks to proceed.
