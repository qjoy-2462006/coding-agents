# Skill Convergence Plan

## Goal

Strengthen the global engineering pack by adapting useful, project-neutral
engineering disciplines from [mattpocock/skills](https://github.com/mattpocock/skills)
without installing a duplicate skill set or importing its tracker, branch, or
host assumptions.

## Scope of this phase

- Add `grilling`, `domain-modeling`, `tdd`, `diagnosing-bugs`, and
  `codebase-design` as portable skills.
- Keep `grilling` explicit/user-invoked; keep the other disciplines available
  when their task boundary is met.
- Treat `GLOSSARY.md`, ADRs, issue trackers, and project-specific domain packs
  as optional project overlays.
- Update global routing and the canonical index.
- Add manifest and routing verification without executing target projects.

## Non-goals

- Do not install the upstream repository as a second plugin.
- Do not copy upstream files verbatim.
- Do not force every project to use GitHub Issues, a glossary, ADRs, or a
  particular branch strategy.
- Do not add domain rules to the global pack.

## Acceptance criteria

1. Every new skill has valid frontmatter, a discriminating description, and a
   clear boundary from existing skills.
2. The routing table names when each new skill is loaded and prevents accidental
   automatic grilling.
3. Existing `project-planner`, `architecture`, `test`, `performance-audit`, and
   `code-review` remain the owners of their current responsibilities.
4. `engctl verify` passes and the unit suite covers the new manifest set.
5. The OpenCode skill parent discovers the new directories after restart.
6. No project code, secrets, credentials, or external tracker state changes.

## Phase 2 completed in this change

- Added workflow flows: `setup-project-workflow`, `to-spec`, `to-tickets`,
  `triage`, `wayfinder`, and `implement`.
- Added surrounding engineering flows: `research`, `retro`, `prototype`,
  `handoff`, `resolving-merge-conflicts`, and `writing-for-agents`.
- Added the optional workflow overlay schema and template.
- Kept external tracker writes behind draft and confirmation boundaries.

## Phase 3: cross-harness workflow convergence

This phase adapts useful Superpowers patterns without installing or copying a
second plugin:

| Source pattern | Existing owner in this pack | Merged behavior |
| --- | --- | --- |
| Brainstorming before build | `project-planner` | Known/assumed facts, approach choice, design approval, small-task escape hatch |
| Strict TDD red-green-refactor | `tdd`, `test` | Red signal must fail for the intended reason; green evidence remains scoped |
| Systematic debugging | `diagnosing-bugs` | Ranked hypotheses, bounded condition waits, minimized reproducer |
| Per-task ledger | `to-tickets`, `implement`, core guardrails | Scratch-ledger continuity across compaction and handoff |
| Two-stage review | `code-review`, `implement` | Specification compliance pass followed by quality/security pass |
| Verification before completion | core contract, routing, implementation | Fresh evidence required for every completion claim |
| Isolated workspaces | `git-workflow` | Worktree/branch discipline for multi-agent or risky work |

The pack remains the system of record for permissions, host adapters, domain
overlays, project profiles, and release gates. The merged patterns do not add
automatic brainstorming to every trivial request, and they do not override
host-enforced permission profiles.
