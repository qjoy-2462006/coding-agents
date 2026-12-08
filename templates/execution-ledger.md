# Execution Ledger

Task: <spec, ticket, or objective>
Workspace: <repository/worktree>
Started: <ISO-8601 timestamp>

Never record secrets, tokens, passwords, private keys, customer data, or full
authentication headers. Redact command arguments and output before saving.

## Current frontier

- Ready task: <one task>
- Acceptance criteria: <observable outcomes>
- Blocked by: <links or `none`>
- Next task: <one task or `none`>

## Slice log

| Slice | Files | Evidence | Spec review | Quality/security review | Status |
| --- | --- | --- | --- | --- | --- |
| <name> | <paths> | <command/result> | <pass/findings> | <pass/findings> | <ready/blocked/done> |

## Decisions and open questions

- Decision: <what was decided and why>
- Open: <question, owner, and what it changes>

## Handoff

- Checks not run: <command and reason>
- Residual risk: <known uncertainty>
- External state to re-check: <remote, tracker, deployment, or runtime>
