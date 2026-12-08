---
name: setup-project-workflow
description: Configure a project-local workflow overlay for issue tracking, triage labels, domain documents, and scratch artifacts. Use once before to-spec, to-tickets, triage, or wayfinder when the project has no workflow configuration.
disable-model-invocation: true
---

# Setup Project Workflow

Discover the repository's existing workflow before writing configuration. This
is a prompt-driven setup flow: explore, present findings, ask for decisions,
then write only what the user confirms.

## Explore

Inspect the Git remote, branch workflow, `engineering.json`, `AGENTS.md`,
`CLAUDE.md`, `GLOSSARY.md`, `GLOSSARY-MAP.md`, ADR directories, `docs/agents/`,
and `.scratch/`. Detect whether a tracker or local issue convention already
exists. Never assume GitHub, GitLab, or a particular directory layout.

## Configure

Use the recommended answer first and ask one decision at a time:

1. Tracker: GitHub, GitLab, local markdown, or another documented system.
2. Triage categories and states. Preserve existing label vocabulary when it is
   already in use; otherwise propose `bug`, `enhancement`, and the standard
   needs-triage/needs-info/ready-for-agent/ready-for-human/wontfix states.
3. Artifact locations for the glossary, ADRs, agent docs, and scratch tickets.
4. Whether external pull requests are included in triage.

Write `docs/agents/workflow.json` only after the user confirms the proposal.
Do not overwrite an existing overlay; show a migration proposal instead. Do
not create tracker issues, labels, comments, or links during setup.

## Completion

Report the detected workflow, confirmed choices, overlay path, and any manual
follow-up needed to connect a tracker. Validate the overlay against the
project's workflow schema.
