# Completion Evidence Contract

No agent may claim that work is complete, fixed, safe, or passing without
fresh evidence for the exact claim.

This is a process and reporting contract, not a host security boundary. Host
permissions must still enforce file, shell, network, secret, and destructive
operation limits. `engctl` can validate the shape of an evidence artifact, but
it cannot prove that a command was truthful without independently rerunning it.

## Gate

Before a completion claim:

1. Identify the claim and the command, test, diff, or observable check that
   proves it.
2. Run the complete relevant check in the current workspace and environment.
3. Read the full result and record the exit status, failure count, or observed
   state.
4. Compare the result with the acceptance criteria, not just with the happy
   path.
5. Report checks that were not run, environmental limits, residual risk, and
   the next action when evidence is incomplete.

Evidence from an earlier session, an agent's report, a passing lint command, or
an unchanged screenshot is not proof of a new claim. Re-run the narrowest
high-value check after the final change.

Never put API keys, passwords, tokens, private keys, customer data, or full
authentication headers in a ledger. Redact command arguments and output before
recording them. Store ledgers in an ignored project scratch directory or the OS
temporary directory, never in a tracked source path.

## Scope

- Discussion and brainstorming may produce proposals without completion
  evidence, but must label them as proposals.
- Implementation requires focused behavior checks plus the project's required
  gates.
- Security, permission, migration, deployment, and release claims require the
  corresponding specialized checks and an explicit list of unverified
  environments.
- A green test suite proves only the behaviors and boundaries it exercises.

## Report shape

```text
Outcome: <what changed or what was observed>
Evidence: <commands/checks and result>
Not run: <checks skipped and why>
Residual risk: <known uncertainty>
Next action: <only if work remains>
```

Do not turn a missing check into a confidence statement. Stop at the evidence
boundary and ask for the missing access, artifact, or approval when it changes
the safety of the action.
