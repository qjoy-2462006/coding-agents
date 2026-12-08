# Git Workflow

Repository: determine from the target project's remote and hosting metadata.

The integration branch is project-specific. Read the repository's default
branch before starting; never assume \`main\` or \`develop\`. Work should be
done on a feature branch and merged through a pull request unless the project
explicitly uses a different reviewed flow.

## 1. Update before starting a task

\`\`\`bash
git fetch origin
git checkout <integration-branch>
git pull --ff-only origin <integration-branch>
\`\`\`

## 2. Create a task branch

Use the host/repository convention; when no convention is documented, use
\`codex/<area>-<description>\`.

\`\`\`bash
git checkout -b codex/<area>-<description>
\`\`\`

Example:

\`\`\`bash
git checkout -b feature/layout-sidebar-item
\`\`\`

## 3. Commit small completed changes

Inspect the work and stage exact paths instead of blindly staging everything.

\`\`\`bash
git status
git add <path/to/file>
git commit -m "type(scope): description"
\`\`\`

Use Conventional Commit types such as \`feat\`, \`fix\`, \`style\`, \`refactor\`,
\`docs\`, \`test\`, and \`chore\`.

## 4. Push the branch

First push:

\`\`\`bash
git push -u origin codex/<area>-<description>
\`\`\`

Later pushes:

\`\`\`bash
git push
\`\`\`

## 5. Open a pull request

1. Open the GitHub repository.
2. Select **Compare & pull request**.
3. Set the base branch to the repository's detected integration branch.
4. Add a clear title and description.
5. Assign a team member as reviewer.
6. Include tests, verification results, and any migration or security notes.

Do not merge changes that have known failing tests, unresolved security issues,
or unreviewed data migrations.

## 6. Clean up after merge

\`\`\`bash
git checkout <integration-branch>
git pull --ff-only origin <integration-branch>
git branch -d codex/<area>-<description>
\`\`\`

Delete the remote branch from GitHub after the pull request is merged.

## Safety rules

- Never commit \`.env\`, credentials, tokens, private keys, or customer PII.
- Do not use \`git add .\` when unrelated changes may be present.
- Review \`git diff\` before every commit.
- Use a migration and rollback plan for database changes.
- Keep commits small enough to review and revert safely.
