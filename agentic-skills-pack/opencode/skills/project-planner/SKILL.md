---
name: project-planner
description: Turn a project idea, feature request, bug report, or product requirement into a clear specification, phased implementation plan, acceptance criteria, risks, and verification plan before code is changed. Use for new projects, non-trivial changes, and unclear requirements.
---

# Project Planner Skill

Use this skill before starting a new project or a non-trivial feature.

## Workflow

1. Read the request, repository guidance, existing specification, and relevant
   code before asking questions already answered by the project.
2. Write down what is known, what is assumed, and the one unresolved decision
   that would materially change scope, security, data integrity, or delivery.
3. For non-trivial work, present the viable approaches, recommend one, and get
   approval of the approach and short design before implementation. Small,
   explicit changes may proceed directly when there is one sensible path.
4. Identify users, goals, constraints, non-goals, dependencies, and open
   decisions; ask only questions that change the build.
5. Write or update a project specification with explicit acceptance criteria,
   failure behavior, and anti-goals.
6. Split the work into small vertical slices with dependencies and rollback
   points. Keep the next ready frontier visible.
7. Identify data migrations, permission changes, external services, and failure
   modes, then define the smallest high-value verification plan.
8. Record the approved design and decisions so a later plan or agent does not
   restart the conversation from memory.

## Boundaries

- Do not invent business rules silently.
- Do not mix domain-specific decisions into reusable framework skills.
- Do not implement production code while acting only as the planner.
- Mark assumptions and unresolved decisions clearly.
- Do not force a heavyweight design ceremony onto a small, fully specified
  change.
