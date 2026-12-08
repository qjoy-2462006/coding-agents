# Skills and Subagents Index

## Global core

- core/MANDATORY_SKILL_ROUTING.md — mandatory auto-load triggers for skills and
  subagents
- core/GLOBAL_GUARDRAILS.md — security, integrity, reliability, verification,
  and change-management rules
- core/PROJECT_PROFILE_CONTRACT.md — per-project machine-readable profile
- core/AGENT_CONTRACT.md — permission and evidence contract for subagents
- core/COMPLETION_EVIDENCE.md — fresh evidence gate before completion claims

## Skills

- project-planner — requirements, scope, phases, acceptance criteria
- grilling — explicit decision-tree interview before consequential work
- domain-modeling — project vocabulary, scenarios, glossary, and ADR discipline
- setup-project-workflow — configure the optional project workflow overlay
- to-spec — synthesize an approved conversation into a durable specification
- to-tickets — create tracer-bullet tickets with blocking edges
- triage — verify and move issues through category/state transitions
- wayfinder — map large uncertain work as decision tickets
- implement — execute approved specs or ready ticket frontiers
- architecture — boundaries, data flow, authorization, transactions, operations
- codebase-design — deep modules, interfaces, seams, adapters, and locality
- backend-starter — TypeScript API foundation
- frontend-starter — React frontend foundation
- mobile-app-starter — Expo mobile foundation
- database — schema, constraints, migrations, and rollback
- test — high-value behavior testing
- tdd — red-green-refactor at an agreed public seam
- diagnosing-bugs — reproduce, minimise, hypothesise, fix, and regress hard bugs
- research — primary-source research with citations and uncertainty
- retro — improve agent environment, checks, navigation, and standards
- prototype — disposable experiments for logic or UI decisions
- handoff — redacted cross-session continuation context
- resolving-merge-conflicts — intent-led conflict resolution and verification
- writing-for-agents — precise agent-facing documents and progressive disclosure
- security-review — security and privacy review
- security-audit — full six-phase vulnerability audit with a coverage ledger and
  independently validated findings (Cloudflare, MIT)
- code-review — correctness and maintainability review
- performance-audit — performance and reliability review
- documentation — README, SPEC, API docs, and runbooks
- deployment — deployment lifecycle and production readiness
- git-workflow — branch, commit, pull request, and cleanup
- mcp-server-starter — MCP server integration

## Subagents

- planner — plan and requirements review
- architect — architecture review
- test-reviewer — test coverage and failure-path review
- verifier — independent specification and correctness review
- security-auditor — security and privacy audit
- performance-auditor — performance and reliability audit
- docs-maintainer — documentation consistency review
- deployment-reviewer — production readiness review
- release-reviewer — final merge and release gate
- repo-cartographer — repository and tooling inventory
- dependency-auditor — dependency and supply-chain review
- secret-hygiene-auditor — secret exposure and rotation-readiness review
- migration-reviewer — database migration and rollback review
- release-manager — release evidence assembly and final decision

All skills are domain-neutral. Add project-specific business rules in the
project repository or a separate domain pack.

## Tooling

- `../../tools/engctl.py` — dependency-free inventory, doctor, and contract
  verification commands
- `../../schemas/` — project, skill, and agent manifest schemas
- `../../templates/execution-ledger.md` — continuity ledger for multi-task work
- `../../templates/domain-pack/` — domain-specific rules template
