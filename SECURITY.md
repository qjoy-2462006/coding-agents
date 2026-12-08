# Security Policy

## Scope

This repository contains instructions and verification tooling for AI-assisted
engineering. It does not grant agents access to secrets, production systems, or
destructive tools.

## Required handling

- Treat `.env`, tokens, API keys, private keys, database URLs, and customer data
  as secrets even when they are local-only.
- Revoke and rotate exposed credentials before investigating downstream impact.
- Keep audit output outside the target repository unless the project explicitly
  ignores the complete output directory.
- Keep reviewer agents read-only and deny network, shell, and secret access by
  default.
- Never describe an unvalidated candidate as a confirmed finding.

Do not open a public issue containing credentials, private data, exploit code
against a live system, or unredacted logs.
