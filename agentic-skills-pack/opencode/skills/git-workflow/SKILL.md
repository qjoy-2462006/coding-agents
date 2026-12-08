---
name: git-workflow
description: Use a safe, reviewable Git and GitHub workflow for project changes, including branch creation, focused commits, pull requests, verification, and cleanup.
---

# Git Workflow Skill

Use for every repository change that will be reviewed or shared.

## Workflow

1. Check status and current branch before changing files.
2. Update the integration branch from origin.
3. For multi-file, multi-agent, or risky work, create an isolated worktree or
   focused feature branch before editing. Verify a clean baseline and preserve
   unrelated user changes.
4. Keep unrelated work untouched.
5. Inspect the diff before staging.
6. Stage exact paths, not the entire workspace blindly.
7. Use Conventional Commit messages.
8. Run relevant tests and checks before pushing.
9. Push with upstream tracking on the first push.
10. Open a pull request into the integration branch with scope, checks,
    risks, migrations, and rollback notes.
11. Merge only after review and required checks.
12. Update the integration branch and delete the merged local branch.

## Safety

- Never commit secrets, environment files, private keys, or customer data.
- Never force-push shared branches without explicit authorization.
- Never rewrite published history to hide a mistake.
- Do not delete a branch until its work is merged or safely preserved.
- Follow the repository's GIT_WORKFLOW.md for exact commands.
- Do not treat a worktree as evidence that tests passed; verify the baseline
  and final workspace separately.
