---
name: project-planner
description: Turn a project idea, feature request, bug report, or product requirement into a clear specification, phased implementation plan, acceptance criteria, risks, and verification plan before code is changed. Use for new projects, non-trivial changes, and unclear requirements.
---

# Project Planner Skill

Use this skill before starting a new project or a non-trivial feature.

## Workflow

1. Read the request, repository guidance, existing specification, and relevant
   code.
2. Identify users, goals, constraints, non-goals, dependencies, and open
   decisions.
3. Ask only the questions that materially change architecture, security, data
   integrity, scope, or delivery.
4. Write or update a project specification with explicit acceptance criteria.
5. Split the work into small phases with dependencies and rollback points.
6. Identify data migrations, permission changes, external services, and failure
   modes.
7. Define the smallest high-value verification plan.
8. Present the plan before implementation when the change is substantial.

## Boundaries

- Do not invent business rules silently.
- Do not mix domain-specific decisions into reusable framework skills.
- Do not implement production code while acting only as the planner.
- Mark assumptions and unresolved decisions clearly.
