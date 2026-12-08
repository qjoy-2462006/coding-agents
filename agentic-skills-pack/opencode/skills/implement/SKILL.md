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
3. Work one vertical slice at a time. Use `tdd` for test-first behavior and
   `codebase-design` when the interface or seam is unclear.
4. Run focused checks after each slice, then the project's required gates.
5. Use `code-review`, `security-review`, and the matching specialized reviewers
   before declaring the work complete.
6. Capture evidence, unrun checks, residual risk, and the next unblocked ticket.

Do not silently broaden scope, rewrite unrelated files, skip a blocker, or
commit/push unless the user or the repository workflow explicitly authorizes
that operation. Follow host permissions for every mutation and external call.
