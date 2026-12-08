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
