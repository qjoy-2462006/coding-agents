---
name: prototype
description: Build a disposable prototype to answer a concrete logic, state-model, or UI design question before committing to production architecture. Use when a runnable experiment is more informative than discussion.
---

# Prototype

A prototype is throwaway code that answers one question. The question chooses
the shape of the artifact; do not build a miniature production system.

## Rules

1. State the question, assumptions, and success signal at the top of the
   prototype.
2. Choose a logic/state or UI branch. If ambiguous, ask or state the assumption.
3. Keep state in memory by default, use no real credentials, and avoid
   production data. Use an isolated scratch directory or branch.
4. Make it trivial to run and surface the full relevant state after actions or
   variant changes.
5. Skip polish, abstractions, persistence, and broad tests unless they are part
   of the question.
6. When the question is answered, record the verdict and validated decision in
   the spec or ADR. Keep only the decision in the main implementation; do not
   merge throwaway code into the production branch.
