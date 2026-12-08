# OpenCode Adapter

Use the canonical skill parent directory and the project profile. Keep agent
role prompts under the canonical `agentic-skills-pack/agents` directory.

The host configuration must enforce the effective permission profile. Prompt
text such as “do not modify production code” is not a substitute for a host
permission deny rule.

When configuring a local installation, verify that the source path exists,
belongs to the expected revision, and is not a personal-only path in a shared
configuration. Use `engctl doctor` after installation.

Permission action identifiers are host-version specific. OpenCode V1 uses
`bash` for shell access and `task` for nested agents. OpenCode V2, including
the Desktop 2.4.x runtime, uses `shell` and `subagent`. Agent-level permission
arrays are validated literally, so do not rely on alias conversion when the
rules are nested under `agents.<name>.permissions`.

The runtimes also read different config shapes. V1 reads the singular `agent`
key with a per-agent `permission` map and rejects `permissions` arrays. V2
reads the plural `agents` key with a per-agent `permissions` array and silently
ignores `permission` maps. A mismatched key is ignored rather than rejected, so
`host-verify` reports it instead of producing a false pass.

The current profile targets OpenCode V2 and enforces Option A: pure reviewers
have `shell: deny`, while test and diagnostic reviewers have `shell: ask`.
Use the V1 vocabulary explicitly when verifying the older CLI:

```bash
python3 tools/engctl.py host-verify . \
  --config ~/.config/opencode/opencode.json \
  --permission-vocabulary opencode-v1
```

After changing the config, restart OpenCode and run the default V2 check again.
