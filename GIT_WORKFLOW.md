# Git Workflow

Repository:

The shared integration branch is \`develop\`. Work should be done on a feature
branch and merged through a pull request.

## 1. Update before starting a task

\`\`\`bash
git checkout develop
git pull origin develop
\`\`\`

## 2. Create a task branch

Use the format \`feature/<area>-<description>\`.

\`\`\`bash
git checkout -b feature/<area>-<description>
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
git push -u origin feature/<area>-<description>
\`\`\`

Later pushes:

\`\`\`bash
git push
\`\`\`

## 5. Open a pull request

1. Open the GitHub repository.
2. Select **Compare & pull request**.
3. Set the base branch to \`develop\`.
4. Add a clear title and description.
5. Assign a team member as reviewer.
6. Include tests, verification results, and any migration or security notes.

Do not merge changes that have known failing tests, unresolved security issues,
or unreviewed data migrations.

## 6. Clean up after merge

\`\`\`bash
git checkout develop
git pull origin develop
git branch -d feature/<area>-<description>
\`\`\`

Delete the remote branch from GitHub after the pull request is merged.

## Safety rules

- Never commit \`.env\`, credentials, tokens, private keys, or customer PII.
- Do not use \`git add .\` when unrelated changes may be present.
- Review \`git diff\` before every commit.
- Use a migration and rollback plan for database changes.
- Keep commits small enough to review and revert safely.
