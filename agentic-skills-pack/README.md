# Agentic Skills Pack

This pack is the canonical, reusable, domain-neutral engineering framework.

## Layers

1. core — global safety, quality, profile, permission, continuity, and evidence rules.
2. opencode/skills — portable SKILL.md workflows for implementation tasks.
3. agents — reusable subagent prompts for planning, review, audit, and release.
4. codex — notes for mounting the same skills in Codex.
5. schemas/templates/profiles — machine-readable contracts and maturity choices.

## Design rules

- Keep business-domain rules out of generic skills.
- Prefer small skills with one clear responsibility.
- Apply security and authorization at backend boundaries.
- Use transactions for multi-record invariants.
- Bound retries, polling, recursion, and background work.
- Never swallow errors or commit secrets.
- Test critical behavior, failures, boundaries, and regressions.
- Review the final diff and report verification gaps.
- Do not claim completion without fresh evidence for the exact claim; use the
  completion contract and execution ledger for multi-task work.

## Usage

Start with the target repository's `engineering.json` profile, then use
project-planner, architecture, and the relevant implementation skill. Use
`grilling` before consequential decisions when requirements are not settled;
use `domain-modeling` when project language or invariants are changing; use
`tdd` for test-first behavior changes, `diagnosing-bugs` for hard failures, and
`codebase-design` when module seams or interfaces are unclear. Use
`setup-project-workflow` once before the explicit `to-spec`, `to-tickets`,
`triage`, or `wayfinder` flows; use `implement` only for approved specs or ready
ticket frontiers. `research`, `retro`, `prototype`, `handoff`,
`resolving-merge-conflicts`, and `writing-for-agents` cover surrounding
engineering work without changing project policy silently. Use
repo-cartographer for multi-project inventory; use test-reviewer, verifier,
security-auditor, dependency-auditor, migration-reviewer, and release-manager
at the applicable gates. Add a separate domain pack only when a project needs
domain-specific rules.

Run the dependency-free repository checks from the framework root:

```bash
python3 tools/engctl.py inventory /path/to/project
python3 tools/engctl.py doctor /path/to/project
python3 tools/engctl.py verify /path/to/coding-agents
```

Use `../../templates/execution-ledger.md` under the target project's configured
scratch directory when work spans multiple tasks, agents, or context windows.

For the repository branch and pull request process, read GIT_WORKFLOW.md.
