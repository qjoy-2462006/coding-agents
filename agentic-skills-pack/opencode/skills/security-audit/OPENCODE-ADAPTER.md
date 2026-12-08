# OpenCode Adapter for security-audit

Read this file before starting a run of `security-audit`.

## Role mapping

The skill is platform-neutral. In OpenCode:

- The **parent** is the current primary agent. It owns the run and is the only
  writer of shared run files (`run-metadata.json`, `architecture.md`,
  `coverage-ledger.json`, `findings.json`, `REPORT.md`,
  `FINDINGS-DETAIL.md`, `NEEDS-VALIDATION.md`).
- The **Task tool** is the `subagent` tool. Launch each delegated role in its own
  child session. Independent roles may be launched in parallel in one message.
- A **`research` agent** maps to the built-in `explore` subagent. It is
  read-only, returns structured facts, and never writes files.
- A **`general` agent** maps to the built-in `general` subagent. It may inspect
  and write only inside the `scratch/` directory assigned to it. It must not
  edit target source, shared run files, retained artifacts, or another agent's
  directory.
- Do not substitute the pack's reviewer subagents (`verifier`,
  `security-auditor`, and similar) for `research` or `general` hunters. A fresh
  `general` child session is the verifier for candidate validation and record
  verification.

When a prompt in the skill says `subagent_type: general` or `research`, use the
OpenCode role above and keep the rest of the prompt verbatim.

## Operating mode

- Full audit mode only when the user explicitly asks for a security audit,
  pen-test, vulnerability hunt, full/comprehensive/end-to-end review, or audit
  report artifacts.
- Otherwise use guidance mode and do not create an output directory or run the
  six phases.

## Execution policy

This machine has no verified OS-enforced sandbox profile for target code.

- Do not run target-controlled builds, tests, processes, browsers, emulators,
  fuzzers, or fixture processing.
- Source inspection and read-only static review are allowed.
- If a decisive fact requires execution, record the lead as `needs_validation`
  with the exact missing fact and a safe validation plan. Never claim the result
  was observed.
- Node.js v26 is available for the zero-dependency validators.

## Output

- Default output directory: `~/security-audit-skill/<repo-name>/run-<N>`,
  outside the target repository.
- Create the directory only in full audit mode after the user confirms the
  target and profile.
- Run the validators from the skill directory:
  `node validate-coverage-ledger.cjs <coverage-ledger.json>` and
  `node validate-findings.cjs <findings.json>`, plus the test files when
  changing the skill.

## Reporting

Report the skill directory used, target commit and dirty state, profile, output
directory, findings by verdict, validators run, and every check that could not
run because of the source-only policy.
