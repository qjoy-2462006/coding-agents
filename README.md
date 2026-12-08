# Global Engineering System

Reusable, project-neutral skills, subagents, contracts, and verification tools
for AI-assisted software engineering.

This repository is intentionally not an application template. It defines the
engineering process around an application while leaving product rules,
credentials, deployment targets, and business terminology to each project.

## Design

The system has four layers:

1. **Core contracts** — safety, evidence, permissions, routing, continuity, and reporting.
2. **Skills** — portable workflows for planning, implementation, review, test,
   security, data, operations, and release.
3. **Subagents** — narrowly scoped roles that produce evidence-backed reports.
4. **Project overlays** — a project profile and optional domain pack selected by
   the target repository.

The canonical content lives under `agentic-skills-pack/`. Host integrations
should adapt this content instead of maintaining separate copies.

## Quick start

```bash
python3 tools/engctl.py inventory .
python3 tools/engctl.py doctor .
python3 tools/engctl.py verify .
python3 tools/engctl.py profile /path/to/project --maturity internal
python3 tools/engctl.py host-verify . --config ~/.config/opencode/opencode.json
# For the legacy OpenCode V1 CLI, add: --permission-vocabulary opencode-v1
```

`engctl` is dependency-free and deliberately read-only. It reports repository
identity, tracked secret-like paths, project metadata, skill/agent manifest
problems, CI/test evidence, and verification gaps.

`host-verify` checks the OpenCode-side wiring as well: every canonical agent
must be registered as a `subagent`, its config shape and action vocabulary must
match the selected host runtime, and its effective permissions must deny edits
and nested subagents. V1 reads `agent` plus a `permission` map; V2 reads
`agents` plus a `permissions` array. The default V2 profile denies shell access
for every reviewer subagent. Measured on Desktop 2.4.x: `deny` removes the
shell tool from a subagent, while `ask` does **not** block a background
subagent call and behaves as allow. Run tests and diagnostics from the main
session or an explicitly opted-in agent; use `--shell-policy` only when that
trade-off is intentional. Restart OpenCode after changing its config, skills,
instructions, or agents so the new configuration is loaded.

The workflow also merges proven cross-harness practices into the existing
owner skills: intent-first planning, strict red-green-refactor, systematic
debugging, per-slice review, progress ledgers across compaction, and fresh
evidence before completion claims. These patterns are merged into this pack;
they are not installed as a second plugin.

## Repository layout

```text
agentic-skills-pack/
  core/                 global contracts and routing
  opencode/skills/      canonical portable skills
  agents/               platform-neutral subagent prompts
  codex/                Codex adapter notes
schemas/                machine-readable contracts
templates/              project and domain-pack templates
profiles/               maturity profiles for different project types
adapters/               host discovery and permission policy notes
tools/                  dependency-free inventory and verification CLI
docs/                   system design and adoption guidance
.github/workflows/      repository quality gate
engineering.json        this repository's project profile
```

## Project separation

Global skills must not contain POS, hotel, translation, inventory, or other
business rules. A target repository adds `engineering.json` and, when needed,
an explicit domain pack. The global system owns the workflow and evidence
contract; the project owns its product behavior.

## Supported host adapters

- OpenCode — canonical `SKILL.md` directories and agent prompts.
- Codex — expose the core and skills parent directories through the host's
  capability configuration.
- Cursor, Cline, and Copilot — use the adapter contract and generated links or
  copies; do not edit canonical skill content by hand.

## Quality gates

Every change to this repository must pass the local unit tests and
`engctl verify .`. Project repositories choose a maturity profile, but a
production profile must provide formatter, lint, type-check, build, test,
security, migration, and release evidence without silent skips.

## Safety

Agents are read-only by default. Mutation, credentials, network access,
deployment, database migrations, and destructive operations require an explicit
permission profile and a narrow project scope. Never commit `.env`, tokens,
private keys, customer data, or generated runtime state.

See [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md),
[core/PROJECT_PROFILE_CONTRACT.md](agentic-skills-pack/core/PROJECT_PROFILE_CONTRACT.md),
[core/AGENT_CONTRACT.md](agentic-skills-pack/core/AGENT_CONTRACT.md), and
[core/COMPLETION_EVIDENCE.md](agentic-skills-pack/core/COMPLETION_EVIDENCE.md).
