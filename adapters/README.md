# Host Adapters

The canonical skills and agents live under `agentic-skills-pack/`. Adapters
describe how a host discovers those files and how permission profiles map to
host capabilities. They must not duplicate the canonical instructions.

## Installation invariants

- Pin the source revision or release version.
- Keep the core, skills, and agents directories from the same revision.
- Never rely on a personal absolute path as the only installation mechanism.
- Preserve the host's existing configuration; update only the intended scope.
- Default reviewers to read-only and deny secrets, network, shell, and
  destructive operations unless explicitly authorized.
- Keep project-specific domain packs in the project repository.

See `permission-profiles.json` and the host-specific notes in this directory.
