---
name: research
description: Investigate an engineering question against high-trust primary sources and produce a cited, uncertainty-aware finding. Use when documentation, API facts, standards, or external behavior must be verified.
---

# Research

Follow each important claim to the source that owns it: official
documentation, source code, standards, first-party APIs, or reproducible local
evidence. Treat secondary summaries as leads, not authority.

## Workflow

1. Define the question, decision it informs, scope, date sensitivity, and
   excluded sources.
2. Gather primary sources and record URLs, versions, dates, and relevant
   sections. Prefer several independent sources when the claim is consequential.
3. Separate observed facts, inferences, recommendations, and unresolved
   uncertainty. Do not turn a missing source into a confident conclusion.
4. Redact secrets, private URLs, customer data, and credentials from notes.
5. Write a concise Markdown finding when an artifact is requested, with a
   conclusion, evidence table, caveats, and next action. Do not silently change
   production code or configuration as a result of research.

## Completion

Report sources consulted, claims supported, claims not verified, date/version
assumptions, and how the finding affects the decision.
