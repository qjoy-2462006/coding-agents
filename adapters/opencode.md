# OpenCode Adapter

Use the canonical skill parent directory and the project profile. Keep agent
role prompts under the canonical `agentic-skills-pack/agents` directory.

The host configuration must enforce the effective permission profile. Prompt
text such as “do not modify production code” is not a substitute for a host
permission deny rule.

When configuring a local installation, verify that the source path exists,
belongs to the expected revision, and is not a personal-only path in a shared
configuration. Use `engctl doctor` after installation.

Permission action identifiers are host-version specific. The installed
OpenCode 1.18.34 binary on the reference machine uses `bash` for shell access
and `task` for nested agents, so `host-verify` rejects the `shell` and
`subagent` aliases for this adapter. Re-check the host binary and update the
adapter before upgrading to a release that uses the newer action vocabulary.
