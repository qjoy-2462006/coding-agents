---
name: implement
description: Execute an approved specification or ready ticket graph in small vertical slices, using TDD where appropriate and closing with review evidence. Use explicitly when the user asks to implement a spec or ticket.
disable-model-invocation: true
---

# Implement

Implement approved work, not an imagined feature. Require a spec or a ready
ticket; if one is missing, stop and route to `to-spec` or `to-tickets`.

## Execution

1. Read the target project profile, spec, ticket, glossary, ADRs, domain pack,
   and repository workflow.
2. Select the ready frontier and confirm its acceptance criteria, scope,
   blockers, and public test seam.
3. Create or resume a progress ledger in the resolved scratch location:
   workflow overlay, project profile, ignored project-local scratch, then OS
   temporary directory. Record the selected ticket, acceptance criteria, files
   in scope, and current evidence before changing code.
4. Work one vertical slice at a time. Use `tdd` for test-first behavior and
   `codebase-design` when the interface or seam is unclear.
5. Run focused checks after each slice, then review each completed slice in two
   passes: specification compliance first, code quality/security second.
6. Update the ledger after each slice with files, checks, review findings,
   decisions, and the next ready ticket.
7. Use `code-review`, `security-review`, and the matching specialized reviewers
   before declaring the work complete.
8. Apply `core/COMPLETION_EVIDENCE.md`; capture evidence, unrun checks, residual
   risk, and the next unblocked ticket.

Do not silently broaden scope, rewrite unrelated files, skip a blocker, or
commit/push unless the user or the repository workflow explicitly authorizes
that operation. Follow host permissions for every mutation and external call.
Redact secrets and customer data from the ledger and evidence output.
