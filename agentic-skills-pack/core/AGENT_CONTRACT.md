# Global Subagent Contract

Subagents are role-based reviewers or operators. They are not alternate
application owners and must not invent missing business rules.

## Every agent must state

- objective and non-goals
- input scope and excluded paths
- assumptions and open questions
- permission profile
- evidence and commands used
- findings with severity and confidence
- checks not run and why
- residual risk and recommended next action

## Permission profiles

- `observer`: list and read permitted project files.
- `reviewer`: observer plus safe diagnostics and local test commands.
- `implementer`: reviewer plus edits in an explicitly approved worktree.
- `release`: reviewer plus staged Git operations; no deploy by default.
- `operator`: explicit, time-bounded permission for migration or deployment.

The default is `observer`. Do not treat a prompt sentence such as “do not
modify code” as a security boundary. The host must enforce the effective
permission profile.

## Evidence standard

Separate observed facts, reasonable inferences, hypotheses, and unvalidated
leads. A candidate is not a confirmed vulnerability until the evidence and
validation requirements are stated.
