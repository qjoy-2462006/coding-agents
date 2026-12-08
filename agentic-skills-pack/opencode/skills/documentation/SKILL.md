---
name: documentation
description: Create and maintain accurate project specifications, READMEs, API documentation, runbooks, changelogs, and developer onboarding material without stale or invented facts.
---

# Documentation Skill

Use when creating a project, changing behavior, adding an integration, or
preparing a release.

## Required documents

Select only what the project needs:

- Project specification and decision record
- README with setup, commands, and architecture
- Environment variable reference with safe placeholders
- API contract and examples
- Migration and rollback notes
- Deployment and incident runbook
- Changelog or release notes

## Rules

- Derive instructions from the actual repository and verified behavior.
- Mark assumptions and unresolved decisions.
- Never include real secrets, customer data, or private credentials.
- Keep examples minimal, runnable, and consistent with the current code.
- Update docs in the same change as user-visible behavior.
- Remove stale commands, paths, and platform claims.
- Link to the project's Git and review workflow.
