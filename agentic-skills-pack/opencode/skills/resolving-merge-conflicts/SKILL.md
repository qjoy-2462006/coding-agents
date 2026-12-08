---
name: resolving-merge-conflicts
description: Resolve an active Git merge or rebase conflict by tracing both sides to intent, preserving required behavior, and verifying each hunk. Use explicitly when the working tree contains unresolved conflicts.
disable-model-invocation: true
---

# Resolving Merge Conflicts

Resolve by intent, not by choosing the top or bottom half. Preserve the user's
uncommitted work and never hide uncertainty behind a broad reset or abort.

## Workflow

1. Inspect `git status`, the conflict list, merge/rebase state, and the commits
   on both sides. Read repository instructions and the originating spec.
2. For each hunk, identify the invariant or behavior each side protects and
   search callers/tests before deciding.
3. Resolve one hunk at a time, keeping conflict markers out of staged files.
   Do not use `git reset --hard`, `git checkout --`, or `git merge --abort` as a
   shortcut.
4. Run focused syntax/tests and inspect the staged diff. Check for lost imports,
   duplicated logic, accidental deletions, and behavior from both sides.
5. Present unresolved semantic choices and wait for the user when intent cannot
   be inferred. Finish the merge/rebase only when the user explicitly asks or
   the repository workflow authorizes it.

## Completion

Report each resolved hunk's rationale, checks run, remaining conflicts, and
whether the operation was completed or intentionally left in progress.
