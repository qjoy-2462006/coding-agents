# Codex Adapter

The skills in this repository use the portable SKILL.md format. Keep the
canonical skill content under opencode/skills so OpenCode and Codex do not
drift into different rules.

## Skills

Expose these parent directories to the Codex environment when configuring a
project or a versioned global installation:

- agentic-skills-pack/core
- agentic-skills-pack/opencode/skills

Do not use a personal absolute path as the only installation mechanism. Record
the source revision and adapter version, and prefer a managed checkout or
versioned copy when the host cannot mount directories directly.

The agent can then discover the individual skill directories and their
SKILL.md files. Select skills explicitly in prompts when deterministic use is
needed.

## Subagents

Reusable role prompts live under agentic-skills-pack/agents. Use those prompts
when delegating planning, architecture, testing, verification, security,
performance, documentation, deployment, or release work.

The prompts are intentionally platform-neutral. The Codex multi-agent runtime
controls delegation and concurrency; the role files define the task boundary
and expected report.

For a target project, read its `engineering.json` profile first. The profile
selects maturity gates and commands; it does not replace the project PRD or
domain pack.

## Safety

Keep the project-specific domain specification in the target project. Do not
copy domain rules into this global pack. Do not expose secrets, personal data,
or irreversible mutation tools to an agent without explicit authorization and
auditability.

See the official OpenAI Skills and Agents documentation for the current host
configuration and capability-directory mechanism.
