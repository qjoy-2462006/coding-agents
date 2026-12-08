# Project Profile Contract

Each target repository may provide an `engineering.json` at its root. The
profile is configuration, not a replacement for the project's README or PRD.

## Required fields

- `schemaVersion`: currently `1`.
- `project.name`: stable repository name.
- `project.kind`: application, library, service, learning project, or framework.
- `project.profile`: maturity/operating profile selected by the owner.
- `project.maturity`: `learning`, `internal`, `production`, or
  `shared-framework`.
- `commands`: explicit install, lint, typecheck, test, build, and deploy
  commands where applicable.
- `gates.required`: named gates that cannot be silently skipped.
- `gates.allowSilentTestSkips`: must be `false` for production projects.

## Rules

The profile must describe the repository that owns it. It must not contain
credentials, personal absolute paths, customer data, or hidden business rules.
Commands must be reviewable and bounded. A command that mutates production,
pushes a branch, or applies a migration needs an explicit approval step outside
the profile.

Learning projects may choose a lighter profile, but they must say which checks
are intentionally absent.
