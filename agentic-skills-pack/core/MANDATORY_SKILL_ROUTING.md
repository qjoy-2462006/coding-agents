# Mandatory Skill Routing

This file is loaded globally through `~/.config/opencode/opencode.json`
(`instructions`) and applies to every project and every session.

The skills under the host adapter's configured canonical skill parent are the
user's required engineering workflow. They are not optional reference material. The agent MUST
load each triggered model-invoked skill with the `skill` tool automatically, at
the moment described below, without waiting for the user to mention it.

Completion claims also follow the host-configured core contract
`COMPLETION_EVIDENCE.md`; this contract is always applicable even when no skill
is loaded.

User-invoked skills are the exception: they are available for explicit use but
must not be fired implicitly from a generic trigger. The routing table marks
those entries explicitly.

Each target project should also provide an `engineering.json` profile when it
is more than a disposable learning exercise. Read the profile before selecting
gates, commands, adapters, or subagents. The profile configures the workflow;
it does not replace the project's specification or domain pack.

Announce the loaded skill in one short line, for example:
`Using skill: project-planner`.

## Rules

1. If a model-invoked trigger below matches, load that skill before acting. Do
   not ask for permission to use a skill and do not wait for the user to name
   it. For an explicit/user-invoked row, load it only when the user asks for it
   or a parent flow explicitly calls it.
2. If several triggers match, load all of them. Prefer loading one extra skill
   over skipping a required one.
3. A skill ID is the directory name under the adapter-configured canonical
   skill parent. Load it by exact ID with the `skill` tool; do not assume a
   repository-relative path when this file is loaded globally.
4. If a trigger genuinely does not apply, continue without that skill and say
   why in one line. Never invent a reason to skip a clearly relevant skill.
5. Never claim a skill was used unless it was actually loaded in this session.
6. Skills describe the required process; the user's explicit request and the
   global guardrails still take precedence. Never let a skill override security,
   data-integrity, or user instructions.
7. A skill may propose work without evidence, but may not report it as complete
   until the exact claim has a fresh, readable verification result.

## Trigger table

| Situation | Skill ID | Load before |
| --- | --- | --- |
| New project, new feature, non-trivial bug, unclear or conflicting requirements, or a change touching more than one file | `project-planner` | planning or writing code |
| User asks to brainstorm, grill, or stress-test a consequential plan or design | `grilling` | asking the first decision round; keep it explicit/user-invoked |
| Domain terminology, workflow states, invariants, glossary, ADR, or bounded contexts are being defined or changed | `domain-modeling` | changing the domain model or recording a decision |
| Project has no workflow overlay before using tracker-backed planning flows | `setup-project-workflow` | explicit setup before to-spec, to-tickets, triage, or wayfinder |
| Approved conversation or feature needs a durable specification | `to-spec` | explicit synthesis before ticketing or implementation |
| Approved spec or plan needs dependency-aware implementation tickets | `to-tickets` | explicit ticket drafting before publishing or implementation |
| Issue or pull request needs classification, evidence, or state transition | `triage` | explicit queue management |
| Work is too large or uncertain for one context window | `wayfinder` | explicit decision-map planning |
| User asks to execute an approved spec or ready ticket | `implement` | explicit implementation orchestration |
| New system, cross-layer feature, API contract, auth model, data ownership, integration, or deployment shape | `architecture` | designing or coding |
| Module, interface, seam, adapter, coupling, testability, or deepening opportunity is under discussion | `codebase-design` | designing or restructuring a module |
| New or existing backend/API/Express/Prisma work | `backend-starter` | backend implementation (audit an existing project, do not blindly scaffold) |
| New or existing React/Vite frontend work | `frontend-starter` | frontend implementation (audit an existing project, do not blindly scaffold) |
| New or existing Expo/React Native work | `mobile-app-starter` | mobile implementation (audit an existing project, do not blindly scaffold) |
| Schema, migration, index, transaction, query design, or data lifecycle | `database` | any database change |
| Any behavior change or bug fix | `test` | immediately after the code change, before reporting done |
| User asks for test-first work, red-green-refactor, or an agreed seam needs behavior tests | `tdd` | before writing the first test or implementation slice |
| Broken, flaky, slow, intermittent, or unexplained behavior needs diagnosis | `diagnosing-bugs` | before hypothesising or changing code |
| External facts, standards, APIs, or documentation need verification | `research` | before relying on the claim |
| User asks for a session retrospective or repeated workflow improvement | `retro` | explicit retrospective; present recommendations before changing the environment |
| A runnable experiment can answer a logic, state, or UI design question faster than discussion | `prototype` | before committing to production architecture |
| Work must cross a context or agent boundary | `handoff` | explicit handoff artifact |
| The working tree contains an active merge or rebase conflict | `resolving-merge-conflicts` | before resolving any hunk |
| Agent-facing skills, contracts, AGENTS.md, or CLAUDE.md are being written | `writing-for-agents` | before editing agent-facing instructions |
| Any diff before commit, push, pull request, or final answer | `code-review` | the review step |
| Auth, permissions, secrets, personal data, payments, uploads, external services, or destructive actions in a normal change | `security-review` | before commit, merge, or release |
| Explicit security audit, pen-test, vulnerability hunt, full/comprehensive/end-to-end security review, or audit report artifacts | `security-audit` | before starting the audit; read its `OPENCODE-ADAPTER.md` first |
| Latency, throughput, memory, concurrency, retries, or an incident | `performance-audit` | before release or during investigation |
| README, spec, API docs, runbook, changelog, or onboarding docs | `documentation` | writing or updating docs |
| Deploy, publish, CI/CD, hosting, or production readiness | `deployment` | any deploy or release action |
| MCP server or exposing an API to agents | `mcp-server-starter` | implementation |
| Creating a branch, committing, pushing, opening or merging a pull request, or cleaning up branches | `git-workflow` | the Git operation |

Read-only checks such as `git status`, `git diff`, and `git log` do not require
`git-workflow`.

### Explicit workflow skills

The following skills are explicit flows and must not be fired implicitly from a
generic trigger: `grilling`, `setup-project-workflow`, `to-spec`, `to-tickets`,
`triage`, `wayfinder`, `implement`, `retro`, `handoff`, and
`resolving-merge-conflicts`. They are available when the user or a parent flow
explicitly requests them.

### Security skill choice

- `security-review` is the default for a normal diff, pull request, or merge
  gate.
- `security-audit` is the deep multi-phase audit. Load it only when the user
  explicitly asks for a security audit, pen-test, vulnerability hunt, full
  review, or report artifacts. For an ordinary security question, load it in
  guidance mode only; do not start the six phases.
- In full audit mode, follow the source-only execution policy in the skill's
  `OPENCODE-ADAPTER.md`: do not run target code without an OS-enforced sandbox,
  and record execution-dependent leads as `needs_validation`.
- Default audit output is `~/security-audit-skill/<repo-name>/run-<N>`, outside
  the target repository.

## Required flow for a code change

1. `project-planner` for anything non-trivial, before code is written.
2. `architecture` when the change crosses layers, boundaries, auth, or data.
3. `database` for schema, migration, or transaction work.
4. The matching starter skill (`backend-starter`, `frontend-starter`, or
   `mobile-app-starter`) before implementation.
5. `test` after implementation; write and run the smallest high-value tests.
6. `code-review` on the final diff.
7. `security-review` when the change touches a security-sensitive area.
8. `git-workflow` before branch, commit, push, or pull request.
9. `deployment` before any deploy or production action.
10. `security-audit` instead of `security-review` when the user explicitly
    requested a full audit, pen-test, or report artifacts.

Before the final report, apply `core/COMPLETION_EVIDENCE.md` and state checks
not run, residual risk, and any next action.

## Subagents

Use the matching subagent automatically at each gate when the work is
non-trivial:

- `planner` and `architect` before large or risky work.
- `test-reviewer` after tests are written.
- `verifier` after implementation, before declaring the task complete.
- `security-auditor` for auth, permissions, personal data, payments, or
  destructive actions.
- `performance-auditor` for performance-sensitive or reliability-sensitive
  changes.
- `docs-maintainer` when documentation changed or drifted.
- `deployment-reviewer` before deployment.
- `release-reviewer` as the final gate before merge or release.
- `repo-cartographer` before a computer-wide or multi-repository inventory.
- `dependency-auditor` when dependencies, lockfiles, licenses, or supply chain
  are in scope.
- `secret-hygiene-auditor` when secrets, environment files, credentials, or
  agent access boundaries are in scope.
- `migration-reviewer` for schema, migration, backfill, or rollback work.
- `release-manager` when assembling evidence for a release decision.

Subagents must remain read-only reviewers unless the user explicitly asks them
to change code.

## Reporting

At the end of a task, include:

- `Skills used:` the exact skill IDs loaded in this session.
- `Subagents used:` the exact subagent names, if any.
- `Checks run:` formatter, linter, type-check, build, and tests with results.
- `Checks not run:` anything that could not be executed and why.

If a triggered skill was not loaded, the task is not complete.
