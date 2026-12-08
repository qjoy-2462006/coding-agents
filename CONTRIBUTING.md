# Contributing

## Scope

Changes must improve the reusable engineering system rather than encode one
application's business rules. Put product-specific behavior in the target
project's profile or domain pack.

## Change process

1. Check `git status`, the current branch, and the remote before editing.
2. Create a focused `codex/<area>-<description>` or project-approved feature
   branch.
3. Make the smallest coherent change and update its contract or reference.
4. Run the unit tests, `python3 tools/engctl.py doctor .`, and
   `python3 tools/engctl.py verify .`.
5. Inspect the final diff and report checks that were not run.

Stage exact paths. Never use this repository to store credentials, customer
data, `.env` files, generated runtime state, or host-specific absolute paths.

## Skill changes

Every skill requires a valid `SKILL.md` with a discriminating `name` and
`description`. Add references only when they are used by the workflow. Add a
test or deterministic validator when the skill has a machine-checkable
invariant.

## Agent changes

Every agent must declare its role, scope, evidence contract, and permission
boundary. Review agents are read-only unless a separate explicit mutation
profile is selected.
