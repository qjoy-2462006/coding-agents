# Global Engineering Guardrails

These rules apply to every project using this skills pack.

## Security and data boundaries

- Derive tenant or organization identity from the authenticated session.
- Enforce authorization on the backend; frontend visibility is not security.
- Validate inputs at every external boundary.
- Keep secrets in environment or platform secret storage, never in source.
- Treat personal, financial, authentication, and customer data as sensitive.
- Record security-relevant mutations in an audit trail where the domain needs it.

## Data integrity

- Use database transactions for multi-record business operations.
- Make state transitions explicit and reject invalid transitions.
- Use unique constraints for identifiers that must not duplicate.
- Store immutable snapshots when later changes must not rewrite historical facts.
- Define migration and rollback behavior before production deployment.

## Reliability

- Bound retries, polling, pagination, and background loops.
- Release connections, locks, files, subscriptions, and temporary resources on
  every exit path.
- Never swallow errors or ignore non-success responses.
- Use timeouts for external calls and report failures with useful context.

## Verification

- Prefer high-value behavior tests over broad low-value coverage.
- Include failure cases and boundary conditions for security and data integrity.
- Run formatter, linter, type-check, build, and relevant tests before merging.
- Review the final diff and document checks that could not be run.
- Do not claim completion, safety, or correctness without fresh evidence for
  the exact claim. Follow the configured core contract's
  `COMPLETION_EVIDENCE.md`.

## Context and execution continuity

- For multi-task or multi-session work, keep a small progress ledger in the
  configured project scratch directory. Resolve the location in this order:
  workflow overlay scratchDir, a project profile scratchDir, an ignored
  project-local scratch path, then the OS temporary directory.
- Record the current task, acceptance criteria, files changed, checks run,
  open decisions, and the next ready task after each slice.
- After compaction or handoff, re-read the ledger and re-check external state;
  never infer completion from memory alone.
- Redact secrets, credentials, customer data, and authentication headers from
  ledger paths, commands, and captured output.

## Change management

- Keep generic skills domain-neutral.
- Put domain rules in a domain pack instead of duplicating them in every skill.
- Follow the repository's documented branch and pull request workflow.
