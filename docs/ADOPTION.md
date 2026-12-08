# Adoption Guide

## 1. Install the global pack

Expose these directories to the host agent without copying product rules:

```text
agentic-skills-pack/core
agentic-skills-pack/opencode/skills
agentic-skills-pack/agents
```

Prefer a versioned checkout or release archive over absolute-path symlinks. A
host adapter may create links or generated copies, but it must record the
source version and target location.

## 2. Add a project profile

Copy `templates/engineering.json` into the target repository and replace every
placeholder. Choose one of the supplied maturity profiles or document a local
profile. Do not put credentials, secrets, or business rules in the profile.

To generate a conservative proposal without writing files:

```bash
python3 /path/to/coding-agents/tools/engctl.py profile /path/to/project \
  --maturity internal --security-sensitive
```

Writing a new profile requires an explicit flag and never overwrites an
existing one:

```bash
python3 /path/to/coding-agents/tools/engctl.py init /path/to/project \
  --maturity internal --security-sensitive --write
```

## 3. Add a domain pack when needed

Copy `templates/domain-pack/` into the target project when the agent needs
business invariants, workflow states, permissions, or domain-specific tests.
The global pack must remain domain-neutral.

## 4. Run the doctor

```bash
python3 /path/to/coding-agents/tools/engctl.py inventory /path/to/project
python3 /path/to/coding-agents/tools/engctl.py doctor /path/to/project
python3 /path/to/coding-agents/tools/engctl.py host-verify \
  /path/to/coding-agents --config ~/.config/opencode/opencode.json
# Use --permission-vocabulary opencode-v1 for the legacy CLI runtime.
```

V1 and V2 also use different config shapes: V1 reads `agent` with a
`permission` map; V2 reads `agents` with a `permissions` array. `host-verify`
rejects the wrong shape because the host would otherwise ignore it silently.

Resolve tracked secret-like paths and missing project identity before adding
automation. Warnings such as missing CI may be accepted only when the selected
project profile explicitly allows them.

Run `host-verify` again after changing the OpenCode config or the canonical
agent pack. Restart OpenCode after those changes; a running process may retain
the previous instructions, skills, agent registry, and permission profile.

## 5. Select gates by maturity

- Learning: basic smoke check and visible limitations.
- Internal: lint, tests, security review, and controlled release evidence.
- Production: lint, type-check, build, tests, security, migration, rollback,
  deployment, and release evidence.
- Shared framework: manifest validation, deterministic tests, adapter checks,
  and clean-clone installation verification.

## 6. Configure the optional workflow overlay

Before using tracker-backed planning flows, run the explicit
`setup-project-workflow` skill. It should create `docs/agents/workflow.json`
only after confirming the tracker, triage labels, glossary/ADR locations, and
scratch directory. The overlay is optional; projects may use local markdown or
another documented tracker.

The reusable template is `templates/workflow.json`, and its machine-readable
contract is `schemas/workflow-overlay.schema.json`. Never let a workflow skill
create issues, labels, comments, or links without explicit user confirmation.

## 7. Keep evidence inspectable

Every agent report should identify scope, files reviewed, commands run, results,
unrun checks, assumptions, and residual risk. Store large audit artifacts
outside the target repository unless the project explicitly ignores the full
artifact directory.

## 8. Use the convergence workflow without a second plugin

The pack merges useful cross-harness workflow patterns into its existing
skills. For non-trivial work, expect intent and approach alignment, small
vertical slices, red-green-refactor where behavior changes, a progress ledger
in the configured scratch directory, two-pass review, and fresh completion
evidence. Small, fully specified changes may use a lighter path.

Read the installed pack's canonical `COMPLETION_EVIDENCE.md` before claiming
that work is fixed, safe, or complete. The host adapter must expose that core
contract at the same version as the routing and guardrail instructions.

Use `templates/execution-ledger.md` as the starting shape for multi-task work;
place the filled ledger under the project's configured scratch directory.
