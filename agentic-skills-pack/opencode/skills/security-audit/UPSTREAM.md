# Upstream Record

- Source: https://github.com/cloudflare/security-audit-skill
- Skill: `skills/security-audit`
- Upstream commit: `c1c8a8c1471069fb0e188eeaff69b8e8db6564a8`
- Commit date: 2026-09-14
- Installed: 2026-11-09
- License: MIT (see `LICENSE`)

## Local adaptation

The upstream skill content is copied unchanged except for one pointer appended at
the end of `SKILL.md` that tells the agent to read `OPENCODE-ADAPTER.md` first.
That adapter explains how OpenCode maps the skill's platform-neutral `research`
and `general` roles, which delegation tool to use, and the local execution
policy.

Local policy decisions (see `OPENCODE-ADAPTER.md`):

- Explicit audit requests only for full audit mode.
- Source-only review by default; no target builds, tests, or processes until an
  OS-enforced sandbox is configured.
- Reports default to `~/security-audit-skill/<repo>/run-<N>`.

## Update procedure

1. Clone or fetch the upstream repository.
2. Copy `skills/security-audit/*` over this directory.
3. Re-apply the `SKILL.md` adapter pointer and keep `OPENCODE-ADAPTER.md`,
   `UPSTREAM.md`, and `LICENSE`.
4. Update the commit hash and install date above.
5. Run the validators:
   `node validate-findings.test.cjs && node validate-coverage-ledger.test.cjs`.
6. Restart OpenCode so the skill content is reloaded.
