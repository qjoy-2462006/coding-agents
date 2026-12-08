---
name: writing-for-agents
description: Create or improve skills, agent contracts, AGENTS.md, CLAUDE.md, and other documents consumed by agents with precise triggers and progressive disclosure. Use when agent-facing instructions are being written or edited.
---

# Writing for Agents

An agent-facing document is an executable process description. Make the agent
reach the right material at the right time without flooding every context with
reference text.

## Writing rules

- Put a discriminating trigger and the defining constraint in the description.
- Front-load the leading action and list distinct branches explicitly.
- Separate steps from reference material. Keep conditional detail behind a
  clearly named pointer and explain when to read it.
- Use one authoritative location for each rule; do not duplicate instructions
  across skills, contracts, and steering files.
- State permissions, scope, non-goals, evidence, failure behavior, and stopping
  conditions where they change decisions.
- Keep examples minimal, runnable, redacted, and consistent with the current
  host adapter.

When editing a skill, preserve its frontmatter, invocation policy, and exact
folder/name match. If the host provides a `skill-creator` capability, read it
before creating a new skill; otherwise use this pack's manifest and routing
checks as the creation gate. When editing an agent contract or steering file,
check every pointer target and the global/project scope.

## Review

Ask whether a reader can identify when to use the document, what it must do,
what it must not do, and how to know it worked without reading unrelated files.
Remove generic advice, stale commands, invented facts, and duplicate policy.
