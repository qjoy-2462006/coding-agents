---
name: retro
description: Review a completed coding session and recommend improvements to the agent environment, checks, navigation, and standards. Use when the user asks for a retrospective or after a workflow repeatedly goes wrong.
disable-model-invocation: true
---

# Retrospective

Improve the environment, not the feature that was just delivered. Review the
specified session or the current session and rank concrete improvements by
severity and leverage.

## Inspect

- Navigation: missing pointers, hidden dependencies, repeated rediscovery.
- Automated checks: existing lint, typecheck, test, CI, and pre-commit commands;
  wire a mechanical check before writing a prose rule.
- Standards: rules a reviewer should enforce only when a deterministic check
  cannot express them.
- Information access: read-only logs, fixtures, APIs, or tools the agent could
  safely use.
- Tool economy and no-ops: expensive calls or instructions that do not change
  behavior.

For every candidate, show the observed evidence, likely prevention, owner,
blast radius, and whether it belongs in a check, a skill, a steering document,
or nowhere. Present recommendations first; do not modify the environment until
the user chooses them.
