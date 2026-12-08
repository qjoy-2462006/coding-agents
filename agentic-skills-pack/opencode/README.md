# OpenCode Adapter

Use the reusable skills under skills/ and the shared subagent prompts under
../agents/.

## Skills

Each skill directory contains a SKILL.md manifest and workflow instructions.
Load the skills selected by `core/MANDATORY_SKILL_ROUTING.md`; do not wait for
the user to name a skill.

## Security audit

`skills/security-audit/` is the Cloudflare six-phase vulnerability audit (MIT).
Read its `OPENCODE-ADAPTER.md` before running it. It maps the skill's `research`
role to the `explore` subagent and `general` to `general`, and defaults to
source-only review until an OS-enforced sandbox is configured. `UPSTREAM.md`
records the source commit and update procedure.

## Subagents

The shared agent prompts cover:

- planning
- architecture
- test review
- verification
- security audit
- performance audit
- documentation
- deployment readiness
- release review

Keep project-specific requirements in the project's own specification or domain
pack. Do not turn the global skills into a single application's instructions.
