---
name: to-spec
description: Synthesize the current conversation and repository context into a testable project specification. Use explicitly when a discussed feature or change needs a durable spec before tickets or implementation.
disable-model-invocation: true
---

# To Spec

Turn what is already known into a specification. Do not restart the interview;
use `grilling` when load-bearing decisions are still unresolved.

## Before writing

- Read the project profile, workflow overlay, relevant glossary, ADRs, domain
  pack, repository instructions, and existing related specs.
- State the problem from the user's perspective and distinguish facts,
  decisions, assumptions, and open questions.
- Identify the highest public seams to test. Ask for confirmation only when the
  seam changes scope, architecture, security, or data integrity.

## Spec structure

Write concise sections for:

- Problem statement
- User-facing solution
- User stories
- Acceptance criteria and important failure paths
- Implementation decisions (no brittle file-path promises)
- Testing decisions and public seams
- Out of scope
- Risks, assumptions, and further notes

Create a local draft first. Publish to the configured tracker only after the
user approves the content and the target. If no tracker is configured, save the
draft under the project's documented scratch/spec location and report that it
was not published.

## Completion

Report the spec path or tracker reference, unresolved questions, proposed next
step (`to-tickets` or implementation), and what was not published.
