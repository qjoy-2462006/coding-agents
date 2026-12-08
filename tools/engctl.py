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
    for line in lines:
        fields = [field.strip() for field in line.split("|")]
        if len(fields) < 4 or not fields[2].startswith("`") or not fields[2].endswith("`"):
            continue
        skill_name = fields[2].strip("`")
        if skill_name not in known:
            findings.append(f"routing references missing skill: {skill_name}")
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


def verify_workflow_overlay(root: Path) -> list[str]:
    overlay = root / "docs" / "agents" / "workflow.json"
    if not overlay.exists():
        return []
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
        if not isinstance(triage.get("labels"), dict) or not all(
            isinstance(key, str) and isinstance(value, str)
            for key, value in (triage.get("labels") or {}).items()
        ):
            findings.append("workflow overlay triage.labels must be a string map")
    return findings


def verify(root: Path) -> list[str]:
    findings: list[str] = []
    findings.extend(verify_profile(root))
    findings.extend(verify_workflow_overlay(root))
    findings.extend(verify_skill_manifests(root))
    findings.extend(verify_skill_routing(root))
    findings.extend(verify_agent_manifests(root))
    findings.extend(f"tracked secret-like path: {path}" for path in tracked_secret_paths(root))
    return findings


def verify_opencode_config(root: Path, config_path: Path) -> list[str]:
    findings: list[str] = []
    try:
        config = json.loads(config_path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return [f"missing OpenCode config: {config_path}"]
    except (OSError, json.JSONDecodeError) as exc:
        return [f"invalid OpenCode config: {exc}"]

    agents = config.get("agents")
    if not isinstance(agents, dict):
        return ["OpenCode config is missing an agents object"]

    agents_root = root / "agentic-skills-pack" / "agents"
    expected = sorted(
        parse_frontmatter(path).get("name", "")
        for path in agents_root.glob("*.md")
        if parse_frontmatter(path).get("name")
    )
    for name in expected:
        entry = agents.get(name)
        if not isinstance(entry, dict):
            findings.append(f"agent is not registered: {name}")
            continue
        if entry.get("mode") != "subagent":
            findings.append(f"agent is not mode=subagent: {name}")
        permissions = entry.get("permissions")
        if not isinstance(permissions, list):
            findings.append(f"agent is missing permissions: {name}")
            continue
        rules = {
            (rule.get("action"), rule.get("resource")): rule.get("effect")
            for rule in permissions
            if isinstance(rule, dict)
        }
        if rules.get(("edit", "*")) != "deny":
            findings.append(f"agent edit permission is not denied: {name}")
        if rules.get(("bash", "*")) not in {"ask", "deny"}:
            findings.append(f"agent bash permission is not bounded: {name}")
        if rules.get(("task", "*")) != "deny":
            findings.append(f"agent nested-task permission is not denied: {name}")
        if ("shell", "*") in rules:
            findings.append(f"agent uses unsupported shell permission alias: {name}")
        if ("subagent", "*") in rules:
            findings.append(f"agent uses unsupported subagent permission alias: {name}")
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
        if command in {"verify", "host-verify"}:
            return 1 if payload else 0
        return 0
    if command in {"inventory", "profile", "init"}:
        print(json.dumps(payload, indent=2, sort_keys=True))
        return 0
    if command in {"verify", "host-verify"}:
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
        choices=["inventory", "doctor", "verify", "host-verify", "profile", "init"],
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
            payload = verify_opencode_config(root, Path(args.config).expanduser())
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
