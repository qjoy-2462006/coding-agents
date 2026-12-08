#!/usr/bin/env python3
"""Dependency-free inventory and verification for engineering repositories."""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Iterable


MAX_FILES = 10_000
MAX_DEPTH = 10
COMMAND_TIMEOUT_SECONDS = 15
IGNORED_DIRS = {
    ".git", ".hg", ".svn", "node_modules", "vendor", "venv", ".venv",
    ".next", ".nuxt", "dist", "build", "coverage", ".cache", ".pytest_cache",
    ".ruff_cache", ".mypy_cache", ".kilo", "target", "__pycache__",
}
SAFE_NAME = re.compile(r"^[a-z0-9](?:[a-z0-9-]{0,62}[a-z0-9])?$")
REQUIRED_CORE_DOCS = (
    "AGENT_CONTRACT.md",
    "GLOBAL_GUARDRAILS.md",
    "MANDATORY_SKILL_ROUTING.md",
    "COMPLETION_EVIDENCE.md",
)
OPENCODE_ACTIONS = {
    "opencode-v1": {"shell": "bash", "subagent": "task"},
    "opencode-v2": {"shell": "shell", "subagent": "subagent"},
}
# A config document must use the shape its runtime actually reads. V1 keeps
# `agent` (singular) with a `permission` map; V2 reads `agents` (plural) with a
# `permissions` rule array. The mismatched key is silently ignored by the host,
# so it must be rejected here instead of producing a false pass.
OPENCODE_CONFIG_SHAPES = {
    "opencode-v1": {"agents": "agent", "rules": "permission"},
    "opencode-v2": {"agents": "agents", "rules": "permissions"},
}
SHELL_POLICIES = {"configured", "all-ask", "all-deny"}


class ScanLimitError(RuntimeError):
    pass


def is_secret_like_name(name: str) -> bool:
    lowered = name.lower()
    if lowered == ".env" or (lowered.startswith(".env.") and lowered != ".env.example"):
        return True
    if lowered in {
        "secret", "secrets", "secret.json", "secrets.json",
        "credential", "credentials", "credential.json", "credentials.json",
    }:
        return True
    if re.match(r"^id_rsa(?:[._-].*)?$", lowered):
        return True
    return lowered.endswith((".pem", ".key", ".p12"))


def run_git(root: Path, args: list[str]) -> tuple[int, str]:
    try:
        completed = subprocess.run(
            ["git", "-C", str(root), *args],
            capture_output=True,
            text=True,
            timeout=COMMAND_TIMEOUT_SECONDS,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        return 2, str(exc)
    return completed.returncode, completed.stdout.strip() or completed.stderr.strip()


def iter_files(root: Path, max_files: int = MAX_FILES) -> Iterable[Path]:
    if not root.is_dir():
        raise ValueError(f"not a directory: {root}")
    count = 0
    for current, dirs, files in os.walk(root, topdown=True, followlinks=False):
        current_path = Path(current)
        relative_parts = current_path.relative_to(root).parts
        if len(relative_parts) > MAX_DEPTH:
            dirs[:] = []
            continue
        dirs[:] = sorted(
            directory for directory in dirs
            if directory not in IGNORED_DIRS
            and not (current_path / directory).is_symlink()
        )
        for filename in sorted(files):
            path = current_path / filename
            if path.is_symlink():
                continue
            count += 1
            if count > max_files:
                raise ScanLimitError(f"file limit exceeded: {max_files}")
            yield path


def parse_frontmatter(path: Path) -> dict[str, str]:
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeError):
        return {}
    if not lines or lines[0].strip() != "---":
        return {}
    fields: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        key, separator, value = line.partition(":")
        if separator:
            fields[key.strip()] = value.strip().strip('"\'')
    return fields


def tracked_secret_paths(root: Path) -> list[str]:
    code, output = run_git(root, ["ls-files", "-z"])
    if code != 0:
        return []
    paths = [item for item in output.split("\0") if item]
    return sorted(path for path in paths if is_secret_like_name(Path(path).name))


def project_files(root: Path) -> list[str]:
    names = {path.name for path in iter_files(root)}
    indicators = {
        "node": "package.json" in names,
        "python": "pyproject.toml" in names or "requirements.txt" in names,
        "php": "composer.json" in names,
        "go": "go.mod" in names,
        "rust": "Cargo.toml" in names,
        "docker": "Dockerfile" in names or any(name.startswith("docker-compose") for name in names),
    }
    return sorted(key for key, present in indicators.items() if present)


def command_keys(root: Path) -> list[str]:
    package = root / "package.json"
    if not package.is_file():
        return []
    try:
        data = json.loads(package.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return []
    scripts = data.get("scripts", {})
    return sorted(scripts) if isinstance(scripts, dict) else []


def inventory(root: Path) -> dict[str, object]:
    files = list(iter_files(root))
    branch_code, branch = run_git(root, ["branch", "--show-current"])
    remote_code, remote = run_git(root, ["remote", "get-url", "origin"])
    status_code, status = run_git(root, ["status", "--porcelain=v1", "--branch"])
    return {
        "root": str(root),
        "fileCount": len(files),
        "projectTypes": project_files(root),
        "packageScripts": command_keys(root),
        "git": {
            "available": branch_code == 0 or remote_code == 0 or status_code == 0,
            "branch": branch if branch_code == 0 else None,
            "origin": remote if remote_code == 0 else None,
            "status": status if status_code == 0 else None,
        },
        "trackedSecretLikePaths": tracked_secret_paths(root),
        "hasCi": (root / ".github" / "workflows").is_dir(),
        "hasProfile": (root / "engineering.json").is_file(),
        "hasGitignore": (root / ".gitignore").is_file(),
    }


def verify_skill_manifests(root: Path) -> list[str]:
    findings: list[str] = []
    skills_root = root / "agentic-skills-pack" / "opencode" / "skills"
    if not skills_root.is_dir():
        return ["missing skill directory: agentic-skills-pack/opencode/skills"]
    seen: set[str] = set()
    for skill_file in sorted(skills_root.glob("*/SKILL.md")):
        folder = skill_file.parent.name
        frontmatter = parse_frontmatter(skill_file)
        name = frontmatter.get("name", "")
        description = frontmatter.get("description", "")
        if not SAFE_NAME.fullmatch(folder):
            findings.append(f"invalid skill folder name: {folder}")
        if name != folder:
            findings.append(f"skill name mismatch: {skill_file}")
        if not description or len(description) < 20:
            findings.append(f"missing or short skill description: {skill_file}")
        if name in seen:
            findings.append(f"duplicate skill name: {name}")
        seen.add(name)
    return findings


def verify_skill_routing(root: Path) -> list[str]:
    routing_path = root / "agentic-skills-pack" / "core" / "MANDATORY_SKILL_ROUTING.md"
    skills_root = root / "agentic-skills-pack" / "opencode" / "skills"
    if not routing_path.is_file():
        return ["missing skill routing document: agentic-skills-pack/core/MANDATORY_SKILL_ROUTING.md"]
    if not skills_root.is_dir():
        return ["cannot verify skill routing without the skill directory"]

    known = {path.parent.name for path in skills_root.glob("*/SKILL.md")}
    try:
        lines = routing_path.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeError) as exc:
        return [f"cannot read skill routing document: {exc}"]
    findings: list[str] = []
    routed: list[str] = []
    for line in lines:
        fields = [field.strip() for field in line.split("|")]
        if len(fields) < 4 or not fields[2].startswith("`") or not fields[2].endswith("`"):
            continue
        skill_name = fields[2].strip("`")
        routed.append(skill_name)
        if skill_name not in known:
            findings.append(f"routing references missing skill: {skill_name}")

    duplicates = sorted({name for name in routed if routed.count(name) > 1})
    findings.extend(f"skill has duplicate routing rows: {name}" for name in duplicates)
    missing = sorted(known - set(routed))
    findings.extend(f"skill is missing a routing row: {name}" for name in missing)

    explicit_section = re.search(
        r"### Explicit workflow skills\n(.*?)(?=\n### |\Z)",
        "\n".join(lines),
        flags=re.DOTALL,
    )
    declared_explicit = set(
        re.findall(r"`([a-z0-9](?:[a-z0-9-]{0,62}[a-z0-9])?)`", explicit_section.group(1))
        if explicit_section
        else []
    )
    flagged_explicit = {
        path.parent.name
        for path in skills_root.glob("*/SKILL.md")
        if parse_frontmatter(path).get("disable-model-invocation", "").lower() == "true"
    }
    for name in sorted(flagged_explicit - declared_explicit):
        findings.append(f"skill is flagged explicit but not declared: {name}")
    for name in sorted(declared_explicit - flagged_explicit):
        if name in known:
            findings.append(f"skill is declared explicit but missing disable-model-invocation: {name}")
    return findings


def verify_agent_manifests(root: Path) -> list[str]:
    findings: list[str] = []
    agents_root = root / "agentic-skills-pack" / "agents"
    if not agents_root.is_dir():
        return ["missing agent directory: agentic-skills-pack/agents"]
    seen: set[str] = set()
    for agent_file in sorted(agents_root.glob("*.md")):
        frontmatter = parse_frontmatter(agent_file)
        name = frontmatter.get("name", "")
        description = frontmatter.get("description", "")
        if not SAFE_NAME.fullmatch(name):
            findings.append(f"invalid agent name: {agent_file}")
        if not description or len(description) < 20:
            findings.append(f"missing or short agent description: {agent_file}")
        if name in seen:
            findings.append(f"duplicate agent name: {name}")
        seen.add(name)
    return findings


def verify_profile(root: Path) -> list[str]:
    profile = root / "engineering.json"
    if not profile.is_file():
        return ["missing engineering.json project profile"]
    try:
        data = json.loads(profile.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"invalid engineering.json: {exc}"]
    required = {"schemaVersion", "project", "commands", "gates"}
    return [f"engineering.json missing key: {key}" for key in sorted(required - set(data))]


def verify_core_contracts(root: Path) -> list[str]:
    core_root = root / "agentic-skills-pack" / "core"
    return [
        f"missing core contract: agentic-skills-pack/core/{name}"
        for name in REQUIRED_CORE_DOCS
        if not (core_root / name).is_file()
    ]


def verify_workflow_overlay(root: Path) -> list[str]:
    overlay = root / "docs" / "agents" / "workflow.json"
    if not overlay.exists():
        return []
    if overlay.is_symlink():
        return ["workflow overlay must not be a symlink"]
    try:
        data = json.loads(overlay.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        return [f"invalid workflow overlay: {exc}"]
    if not isinstance(data, dict):
        return ["invalid workflow overlay: expected an object"]

    findings: list[str] = []
    if data.get("schemaVersion") != 1:
        findings.append("workflow overlay schemaVersion must be 1")
    tracker = data.get("tracker")
    if not isinstance(tracker, dict) or tracker.get("kind") not in {"github", "gitlab", "local", "other"}:
        findings.append("workflow overlay tracker.kind must be github, gitlab, local, or other")
    artifacts = data.get("artifacts")
    if not isinstance(artifacts, dict) or not isinstance(artifacts.get("scratchDir"), str):
        findings.append("workflow overlay artifacts.scratchDir is required")
    triage = data.get("triage")
    if not isinstance(triage, dict):
        findings.append("workflow overlay triage is required")
    else:
        for key in ("categories", "states"):
            if not isinstance(triage.get(key), list) or not all(isinstance(item, str) for item in triage[key]):
                findings.append(f"workflow overlay triage.{key} must be a string list")
            elif not triage[key]:
                findings.append(f"workflow overlay triage.{key} must not be empty")
            elif len(set(triage[key])) != len(triage[key]):
                findings.append(f"workflow overlay triage.{key} must not contain duplicates")
        if not isinstance(triage.get("labels"), dict) or not all(
            isinstance(key, str) and isinstance(value, str)
            for key, value in (triage.get("labels") or {}).items()
        ):
            findings.append("workflow overlay triage.labels must be a string map")
        else:
            labels = triage["labels"]
            categories = triage.get("categories") if isinstance(triage.get("categories"), list) else []
            states = triage.get("states") if isinstance(triage.get("states"), list) else []
            expected_labels = set(categories) | set(states)
            findings.extend(
                f"workflow overlay triage.labels missing key: {name}"
                for name in sorted(expected_labels - set(labels))
            )

    if isinstance(tracker, dict) and tracker.get("kind") in {"github", "gitlab"}:
        if not isinstance(tracker.get("repository"), str) or not tracker["repository"].strip():
            findings.append("workflow overlay tracker.repository is required for hosted trackers")

    if isinstance(artifacts, dict):
        for key, value in artifacts.items():
            if not isinstance(value, str) or not value:
                continue
            path = Path(value)
            if path.is_absolute() or ".." in path.parts:
                findings.append(f"workflow overlay artifacts.{key} must be a safe relative path")
    return findings


def verify_execution_ledger(path: Path) -> list[str]:
    try:
        content = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return [f"missing execution ledger: {path}"]
    except (OSError, UnicodeError) as exc:
        return [f"cannot read execution ledger: {exc}"]

    required = (
        "Task:",
        "Workspace:",
        "## Current frontier",
        "## Slice log",
        "## Decisions and open questions",
        "## Handoff",
    )
    findings = [
        f"execution ledger missing section: {marker}"
        for marker in required
        if marker not in content
    ]
    secret_markers = (
        r"-----BEGIN (?:RSA|OPENSSH|EC|DSA|PGP) PRIVATE KEY-----",
        r"\bAKIA[0-9A-Z]{16}\b",
        r"\b(?:sk|rk)-[A-Za-z0-9_-]{20,}\b",
    )
    if any(re.search(pattern, content) for pattern in secret_markers):
        findings.append("execution ledger contains a secret-like token; redact it")
    return findings


def verify(root: Path) -> list[str]:
    findings: list[str] = []
    findings.extend(verify_core_contracts(root))
    findings.extend(verify_profile(root))
    findings.extend(verify_workflow_overlay(root))
    findings.extend(verify_skill_manifests(root))
    findings.extend(verify_skill_routing(root))
    findings.extend(verify_agent_manifests(root))
    findings.extend(f"tracked secret-like path: {path}" for path in tracked_secret_paths(root))
    return findings


def opencode_profile(root: Path, expected_agents: list[str]) -> tuple[dict[str, str], list[str]]:
    profile_path = root / "adapters" / "permission-profiles.json"
    try:
        profile = json.loads(profile_path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}, [f"missing permission profile: {profile_path}"]
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        return {}, [f"invalid permission profile: {exc}"]

    findings: list[str] = []
    if not isinstance(profile, dict):
        return {}, ["invalid permission profile: expected an object"]
    host_mappings = profile.get("hostMappings")
    if not isinstance(host_mappings, dict):
        return {}, ["permission profile hostMappings must be an object"]
    host = host_mappings.get("opencode")
    if not isinstance(host, dict):
        return {}, ["permission profile is missing hostMappings.opencode"]

    vocabularies = host.get("permissionVocabularies")
    if not isinstance(vocabularies, dict):
        findings.append("permission profile is missing OpenCode permission vocabularies")
    else:
        for version, expected in OPENCODE_ACTIONS.items():
            actual = vocabularies.get(version)
            if actual != expected:
                findings.append(f"permission profile has incorrect {version} action vocabulary")

    policies = host.get("agentShellPolicies")
    if not isinstance(policies, dict):
        return {}, findings + ["permission profile is missing agentShellPolicies"]
    configured: dict[str, str] = {}
    for effect in ("deny", "ask"):
        names = policies.get(effect)
        if not isinstance(names, list) or not all(isinstance(name, str) for name in names):
            findings.append(f"permission profile agentShellPolicies.{effect} must be a string list")
            continue
        for name in names:
            if name in configured:
                findings.append(f"agent appears in multiple shell policy groups: {name}")
            configured[name] = effect

    expected_set = set(expected_agents)
    configured_set = set(configured)
    findings.extend(
        f"permission profile is missing shell policy for agent: {name}"
        for name in sorted(expected_set - configured_set)
    )
    findings.extend(
        f"permission profile has unknown agent shell policy: {name}"
        for name in sorted(configured_set - expected_set)
    )
    return configured, findings


def opencode_rule_map(entry: dict, vocabulary: str) -> tuple[dict[tuple[str, str], str], list[str], bool]:
    """Return the effective rules for one agent entry in the host shape.

    V1 accepts `permission: {tool: effect}` and rejects `permissions` arrays.
    V2 reads `permissions` arrays and silently ignores `permission` maps.
    """
    shape = OPENCODE_CONFIG_SHAPES[vocabulary]
    rules: dict[tuple[str, str], str] = {}
    findings: list[str] = []
    if vocabulary == "opencode-v1" and "permissions" in entry:
        findings.append("OpenCode V1 does not support the permissions array; use the permission map")
        return rules, findings, False
    if vocabulary == "opencode-v2" and "permission" in entry:
        findings.append("OpenCode V2 ignores the per-agent permission map; use the permissions array")
        return rules, findings, False

    raw = entry.get(shape["rules"])
    if shape["rules"] == "permissions":
        if not isinstance(raw, list):
            findings.append("agent is missing permissions")
            return rules, findings, False
        for rule in raw:
            if isinstance(rule, dict):
                rules[(rule.get("action"), rule.get("resource"))] = rule.get("effect")
        return rules, findings, True

    if not isinstance(raw, dict):
        findings.append("agent is missing a permission map")
        return rules, findings, False
    for tool, value in raw.items():
        if isinstance(value, str):
            rules[(tool, "*")] = value
        elif isinstance(value, dict):
            for pattern, effect in value.items():
                if isinstance(effect, str):
                    rules[(tool, pattern)] = effect
    return rules, findings, True


def verify_opencode_config(
    root: Path,
    config_path: Path,
    permission_vocabulary: str = "opencode-v2",
    shell_policy: str = "configured",
) -> list[str]:
    findings: list[str] = []
    if permission_vocabulary not in OPENCODE_ACTIONS:
        return [f"unsupported OpenCode permission vocabulary: {permission_vocabulary}"]
    if shell_policy not in SHELL_POLICIES:
        return [f"unsupported shell policy: {shell_policy}"]
    try:
        config = json.loads(config_path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return [f"missing OpenCode config: {config_path}"]
    except (OSError, json.JSONDecodeError) as exc:
        return [f"invalid OpenCode config: {exc}"]

    shape = OPENCODE_CONFIG_SHAPES[permission_vocabulary]
    other_agents_key = "agents" if shape["agents"] == "agent" else "agent"
    if isinstance(config.get(other_agents_key), dict):
        findings.append(
            f"OpenCode {permission_vocabulary} ignores the {other_agents_key} key; "
            f"use {shape['agents']}"
        )
    agents = config.get(shape["agents"])
    if not isinstance(agents, dict):
        return findings + [f"OpenCode config is missing an {shape['agents']} object"]

    agents_root = root / "agentic-skills-pack" / "agents"
    expected = sorted(
        parse_frontmatter(path).get("name", "")
        for path in agents_root.glob("*.md")
        if parse_frontmatter(path).get("name")
    )
    configured_policy, profile_findings = opencode_profile(root, expected)
    findings.extend(profile_findings)
    if shell_policy == "all-ask":
        configured_policy = {name: "ask" for name in expected}
    elif shell_policy == "all-deny":
        configured_policy = {name: "deny" for name in expected}
    actions = OPENCODE_ACTIONS[permission_vocabulary]
    unsupported_aliases = {
        action
        for version, vocabulary in OPENCODE_ACTIONS.items()
        if version != permission_vocabulary
        for action in vocabulary.values()
    }
    for name in expected:
        entry = agents.get(name)
        if not isinstance(entry, dict):
            findings.append(f"agent is not registered: {name}")
            continue
        if entry.get("mode") != "subagent":
            findings.append(f"agent is not mode=subagent: {name}")
        rules, rule_findings, valid = opencode_rule_map(entry, permission_vocabulary)
        findings.extend(f"{message}: {name}" for message in rule_findings)
        if not valid:
            continue
        if rules.get(("edit", "*")) != "deny":
            findings.append(f"agent edit permission is not denied: {name}")
        shell_effect = rules.get((actions["shell"], "*"))
        if shell_effect not in {"ask", "deny"}:
            findings.append(f"agent {actions['shell']} permission is not bounded: {name}")
        expected_shell_effect = configured_policy.get(name)
        if expected_shell_effect and shell_effect != expected_shell_effect:
            findings.append(
                f"agent {actions['shell']} permission does not match profile: "
                f"{name} (expected {expected_shell_effect}, got {shell_effect or 'missing'})"
            )
        if rules.get((actions["subagent"], "*")) != "deny":
            findings.append(f"agent nested-{actions['subagent']} permission is not denied: {name}")
        for alias in sorted(unsupported_aliases):
            if (alias, "*") in rules:
                findings.append(f"agent uses unsupported {alias} permission alias: {name}")
    return findings


def profile_proposal(
    root: Path,
    maturity: str = "internal",
    security_sensitive: bool = False,
) -> dict[str, object]:
    """Build a conservative profile proposal without writing to the project."""
    scripts = command_keys(root)
    package_manager = "pnpm" if (root / "pnpm-lock.yaml").is_file() else "npm"
    commands: dict[str, str] = {}
    if (root / "package.json").is_file():
        commands["install"] = f"{package_manager} install"
        for key in ("lint", "typecheck", "test", "build"):
            if key in scripts:
                commands[key] = f"{package_manager} run {key}"
    if (root / "pyproject.toml").is_file() or (root / "requirements.txt").is_file():
        commands.setdefault("test", "python3 -m pytest")
        commands.setdefault("lint", "ruff check .")
    required_gates = {
        "learning": ["doctor", "basic-test-or-smoke-check"],
        "internal": ["doctor", "lint", "test", "code-review", "security-review"],
        "production": [
            "doctor", "lint", "typecheck", "build", "test",
            "security-review", "release-review",
        ],
    }[maturity]
    return {
        "schemaVersion": 1,
        "project": {
            "name": root.name.lower().replace(" ", "-"),
            "kind": "application",
            "profile": maturity,
            "maturity": maturity,
        },
        "commands": commands,
        "gates": {
            "required": required_gates,
            "securitySensitive": security_sensitive,
            "allowSilentTestSkips": False,
        },
        "adapters": [],
    }


def init_profile(
    root: Path,
    maturity: str,
    security_sensitive: bool,
    write: bool,
) -> dict[str, object]:
    profile_path = root / "engineering.json"
    proposal = profile_proposal(root, maturity, security_sensitive)
    if not write:
        return {"mode": "proposal", "path": str(profile_path), "profile": proposal}
    if profile_path.exists():
        raise FileExistsError(f"profile already exists: {profile_path}")
    profile_path.write_text(json.dumps(proposal, indent=2) + "\n", encoding="utf-8")
    return {"mode": "written", "path": str(profile_path), "profile": proposal}


def doctor(root: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    result = inventory(root)
    if not result["hasGitignore"]:
        warnings.append("missing .gitignore")
    if not result["hasProfile"]:
        warnings.append("missing engineering.json; project profile is not machine-readable")
    if result["trackedSecretLikePaths"]:
        errors.append("tracked secret-like paths found")
    git_status = result["git"].get("status")
    if git_status and any(line and not line.startswith("##") for line in git_status.splitlines()):
        warnings.append("working tree has uncommitted changes")
    if not result["hasCi"]:
        warnings.append("no .github/workflows directory found")
    if not (root / "README.md").is_file():
        warnings.append("missing README.md")
    return errors, warnings


def print_result(command: str, root: Path, payload: object, as_json: bool) -> int:
    if as_json:
        print(json.dumps(payload, indent=2, sort_keys=True))
        if command in {"verify", "host-verify", "ledger-verify"}:
            return 1 if payload else 0
        return 0
    if command in {"inventory", "profile", "init"}:
        print(json.dumps(payload, indent=2, sort_keys=True))
        return 0
    if command in {"verify", "host-verify", "ledger-verify"}:
        findings = payload
        if findings:
            for finding in findings:
                print(f"FAIL: {finding}")
            return 1
        print(f"PASS: verified {root}")
        return 0
    errors, warnings = payload
    for item in errors:
        print(f"ERROR: {item}")
    for item in warnings:
        print(f"WARN: {item}")
    if errors:
        return 1
    print(f"PASS: doctor completed for {root}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "command",
        choices=["inventory", "doctor", "verify", "host-verify", "ledger-verify", "profile", "init"],
    )
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--json", action="store_true", dest="as_json")
    parser.add_argument("--maturity", choices=["learning", "internal", "production"], default="internal")
    parser.add_argument("--security-sensitive", action="store_true")
    parser.add_argument("--write", action="store_true", help="write an absent engineering.json for init")
    parser.add_argument(
        "--config",
        default="~/.config/opencode/opencode.json",
        help="OpenCode config path for host-verify",
    )
    parser.add_argument(
        "--permission-vocabulary",
        choices=sorted(OPENCODE_ACTIONS),
        default="opencode-v2",
        help="OpenCode permission action vocabulary used by host-verify",
    )
    parser.add_argument(
        "--shell-policy",
        choices=sorted(SHELL_POLICIES),
        default="configured",
        help="shell policy enforced by host-verify; configured reads adapters/permission-profiles.json",
    )
    args = parser.parse_args(argv)
    root = Path(args.root).expanduser().resolve()
    try:
        if args.command == "inventory":
            payload = inventory(root)
        elif args.command == "doctor":
            payload = doctor(root)
        elif args.command == "verify":
            payload = verify(root)
        elif args.command == "host-verify":
            payload = verify_opencode_config(
                root,
                Path(args.config).expanduser(),
                args.permission_vocabulary,
                args.shell_policy,
            )
        elif args.command == "ledger-verify":
            payload = verify_execution_ledger(root)
        elif args.command == "profile":
            payload = profile_proposal(root, args.maturity, args.security_sensitive)
        else:
            payload = init_profile(root, args.maturity, args.security_sensitive, args.write)
        return print_result(args.command, root, payload, args.as_json)
    except (OSError, ValueError, ScanLimitError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
