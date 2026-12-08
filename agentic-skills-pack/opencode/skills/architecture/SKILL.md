---
name: architecture
description: Design or review a maintainable application architecture, including boundaries, data flow, APIs, authentication, authorization, persistence, integrations, deployment shape, and failure handling.
---

# Architecture Skill

Use when a project is new, when a feature crosses multiple layers, or when an
existing design is difficult to extend safely.

## Required analysis

- System boundaries and user-facing responsibilities
- Frontend, backend, worker, database, storage, and integration boundaries
- API contracts and versioning
- Authentication and backend authorization
- Tenant or organization isolation when applicable
- Transaction boundaries and consistency requirements
- Data ownership and lifecycle
- External service timeouts, retries, and failure handling
- Observability, auditability, and operational ownership
- Deployment and rollback shape

## Output

Produce a concise architecture note with:

- Context and goals
- Proposed components and responsibilities
- Key data flows
- Important invariants
- Security boundaries
- Alternatives considered
- Risks and follow-up decisions
- Verification plan

Prefer the simplest architecture that satisfies the requirements. Keep domain
rules in the project's domain specification, not in this generic skill.
