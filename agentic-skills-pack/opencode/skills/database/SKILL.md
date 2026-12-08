---
name: database
description: Design, review, migrate, and verify relational database schemas, constraints, indexes, transactions, data lifecycle, and rollback plans for application projects.
---

# Database Skill

Use for schema design, migrations, persistence changes, data imports, query
reviews, and production database readiness.

## Rules

- Model ownership and tenant boundaries explicitly.
- Use primary keys, foreign keys, unique constraints, and check constraints for
  invariants that the database can enforce.
- Store money without floating-point arithmetic.
- Store timestamps with an explicit timezone policy.
- Use indexes based on real access patterns and explain expensive queries.
- Use transactions for multi-record business operations.
- Define lock and concurrency behavior for contested writes.
- Keep migrations forward-safe, reviewable, and reversible where practical.
- Never silently destroy or rewrite historical facts.
- Define retention, deletion, export, and backup behavior for sensitive data.

## Migration workflow

1. Read the existing schema and migration history.
2. Identify affected reads, writes, constraints, and integrations.
3. Write the migration and rollback or recovery plan.
4. Add focused tests for constraints and transaction behavior.
5. Run migration checks against a disposable or test database.
6. Report data-loss risks and checks that could not be run.
