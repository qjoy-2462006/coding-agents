import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import engctl  # noqa: E402


class EngctlTests(unittest.TestCase):
    def test_parse_frontmatter(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "SKILL.md"
            path.write_text("---\nname: example\ndescription: A useful skill description.\n---\n", encoding="utf-8")
            self.assertEqual(engctl.parse_frontmatter(path)["name"], "example")

    def test_iter_files_skips_generated_directories_and_symlinks(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "src").mkdir()
            (root / "node_modules").mkdir()
            (root / "src" / "main.py").write_text("pass", encoding="utf-8")
            (root / "node_modules" / "ignored.js").write_text("ignored", encoding="utf-8")
            paths = {path.relative_to(root).as_posix() for path in engctl.iter_files(root)}
            self.assertEqual(paths, {"src/main.py"})

    def test_profile_verification_requires_contract_keys(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "engineering.json").write_text(json.dumps({"schemaVersion": 1}), encoding="utf-8")
            findings = engctl.verify_profile(root)
            self.assertIn("engineering.json missing key: commands", findings)

    def test_core_contract_verification_requires_completion_evidence(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            core = root / "agentic-skills-pack" / "core"
            core.mkdir(parents=True)
            for name in ("AGENT_CONTRACT.md", "GLOBAL_GUARDRAILS.md", "MANDATORY_SKILL_ROUTING.md"):
                (core / name).write_text("ok", encoding="utf-8")
            self.assertEqual(
                engctl.verify_core_contracts(root),
                ["missing core contract: agentic-skills-pack/core/COMPLETION_EVIDENCE.md"],
            )

    def test_workflow_overlay_verification_rejects_invalid_shape(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            overlay = root / "docs" / "agents"
            overlay.mkdir(parents=True)
            (overlay / "workflow.json").write_text(
                json.dumps({"schemaVersion": 2, "tracker": {"kind": "unknown"}}),
                encoding="utf-8",
            )
            findings = engctl.verify_workflow_overlay(root)
            self.assertIn("workflow overlay schemaVersion must be 1", findings)
            self.assertIn("workflow overlay tracker.kind must be github, gitlab, local, or other", findings)
            self.assertIn("workflow overlay artifacts.scratchDir is required", findings)
            self.assertIn("workflow overlay triage is required", findings)

    def test_workflow_overlay_rejects_duplicates_missing_labels_and_unsafe_paths(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            overlay = root / "docs" / "agents"
            overlay.mkdir(parents=True)
            (overlay / "workflow.json").write_text(json.dumps({
                "schemaVersion": 1,
                "tracker": {"kind": "github"},
                "artifacts": {"scratchDir": "../scratch"},
                "triage": {
                    "categories": ["bug", "bug"],
                    "states": ["ready"],
                    "labels": {"bug": "bug"},
                },
            }), encoding="utf-8")
            findings = engctl.verify_workflow_overlay(root)
            self.assertIn("workflow overlay tracker.repository is required for hosted trackers", findings)
            self.assertIn("workflow overlay artifacts.scratchDir must be a safe relative path", findings)
            self.assertIn("workflow overlay triage.categories must not contain duplicates", findings)
            self.assertIn("workflow overlay triage.labels missing key: ready", findings)

    def test_workflow_overlay_rejects_symlinks(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            overlay_dir = root / "docs" / "agents"
            overlay_dir.mkdir(parents=True)
            target = root / "external-workflow.json"
            target.write_text("{}", encoding="utf-8")
            (overlay_dir / "workflow.json").symlink_to(target)
            self.assertEqual(
                engctl.verify_workflow_overlay(root),
                ["workflow overlay must not be a symlink"],
            )

    def test_execution_ledger_verification_checks_shape_and_secrets(self):
        with tempfile.TemporaryDirectory() as directory:
            ledger = Path(directory) / "ledger.md"
            ledger.write_text(
                "Task: demo\nWorkspace: repo\n## Current frontier\n## Slice log\n"
                "## Decisions and open questions\n## Handoff\n",
                encoding="utf-8",
            )
            self.assertEqual(engctl.verify_execution_ledger(ledger), [])
            ledger.write_text(
                "Task: demo\nWorkspace: repo\n## Current frontier\n"
                "token=sk-abcdefghijklmnopqrstuvwxyz\n",
                encoding="utf-8",
            )
            findings = engctl.verify_execution_ledger(ledger)
            self.assertIn("execution ledger contains a secret-like token; redact it", findings)

    def test_verifiers_report_malformed_nested_objects_without_crashing(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            overlay = root / "docs" / "agents"
            overlay.mkdir(parents=True)
            (overlay / "workflow.json").write_text(json.dumps({
                "schemaVersion": 1,
                "tracker": {"kind": "local"},
                "artifacts": {"scratchDir": ".scratch"},
                "triage": {"categories": "bug", "states": ["ready"], "labels": {}},
            }), encoding="utf-8")
            findings = engctl.verify_workflow_overlay(root)
            self.assertIn("workflow overlay triage.categories must be a string list", findings)
            self.assertIn("workflow overlay triage.labels missing key: ready", findings)

            profile = root / "adapters" / "permission-profiles.json"
            profile.parent.mkdir(parents=True)
            profile.write_text(json.dumps({"hostMappings": []}), encoding="utf-8")
            self.assertEqual(
                engctl.opencode_profile(root, []),
                ({}, ["permission profile hostMappings must be an object"]),
            )

    def test_skill_manifest_verification(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            skill = root / "agentic-skills-pack" / "opencode" / "skills" / "example"
            skill.mkdir(parents=True)
            (skill / "SKILL.md").write_text(
                "---\nname: example\ndescription: A sufficiently useful skill description.\n---\n",
                encoding="utf-8",
            )
            self.assertEqual(engctl.verify_skill_manifests(root), [])

    def test_skill_routing_rejects_missing_skill(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            skill = root / "agentic-skills-pack" / "opencode" / "skills" / "example"
            skill.mkdir(parents=True)
            (skill / "SKILL.md").write_text(
                "---\nname: example\ndescription: A sufficiently useful skill description.\n---\n",
                encoding="utf-8",
            )
            routing = root / "agentic-skills-pack" / "core"
            routing.mkdir(parents=True)
            (routing / "MANDATORY_SKILL_ROUTING.md").write_text(
                "| Situation | Skill ID | Load before |\n"
                "| --- | --- | --- |\n"
                "| Example | `missing-skill` | planning |\n",
                encoding="utf-8",
            )
            findings = engctl.verify_skill_routing(root)
            self.assertEqual(findings, [
                "routing references missing skill: missing-skill",
                "skill is missing a routing row: example",
            ])

    def test_skill_routing_rejects_missing_rows_and_flag_drift(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            skills_root = root / "agentic-skills-pack" / "opencode" / "skills"
            for name, flag in (("automatic", "false"), ("manual", "true")):
                skill = skills_root / name
                skill.mkdir(parents=True)
                (skill / "SKILL.md").write_text(
                    f"---\nname: {name}\ndescription: A sufficiently useful skill description.\n"
                    f"disable-model-invocation: {flag}\n---\n",
                    encoding="utf-8",
                )
            routing = root / "agentic-skills-pack" / "core"
            routing.mkdir(parents=True)
            (routing / "MANDATORY_SKILL_ROUTING.md").write_text(
                "| Situation | Skill ID | Load before |\n"
                "| --- | --- | --- |\n"
                "| Example | `automatic` | planning |\n"
                "\n### Explicit workflow skills\n"
                "The explicit list contains `automatic`.\n",
                encoding="utf-8",
            )
            findings = engctl.verify_skill_routing(root)
            self.assertIn("skill is missing a routing row: manual", findings)
            self.assertIn("skill is flagged explicit but not declared: manual", findings)
            self.assertIn("skill is declared explicit but missing disable-model-invocation: automatic", findings)

    def test_invalid_skill_name_is_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            skill = root / "agentic-skills-pack" / "opencode" / "skills" / "Bad_Name"
            skill.mkdir(parents=True)
            (skill / "SKILL.md").write_text(
                "---\nname: Bad_Name\ndescription: A sufficiently useful skill description.\n---\n",
                encoding="utf-8",
            )
            findings = engctl.verify_skill_manifests(root)
            self.assertTrue(any("invalid skill folder name" in item for item in findings))

    def test_secret_name_matching_avoids_source_code_false_positives(self):
        self.assertFalse(engctl.is_secret_like_name("token.ts"))
        self.assertFalse(engctl.is_secret_like_name("passwords.py"))
        self.assertFalse(engctl.is_secret_like_name(".env.example"))
        self.assertFalse(engctl.is_secret_like_name("secret-hygiene-auditor.md"))
        self.assertTrue(engctl.is_secret_like_name(".env"))
        self.assertTrue(engctl.is_secret_like_name("credentials.json"))
        self.assertTrue(engctl.is_secret_like_name("server.key"))

    def test_profile_proposal_is_conservative_and_does_not_write(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "Demo App"
            root.mkdir()
            (root / "package.json").write_text(
                json.dumps({"scripts": {"test": "vitest", "build": "vite build"}}),
                encoding="utf-8",
            )
            proposal = engctl.profile_proposal(root, "production", True)
            self.assertEqual(proposal["project"]["name"], "demo-app")
            self.assertEqual(proposal["commands"]["test"], "npm run test")
            self.assertIn("release-review", proposal["gates"]["required"])
            self.assertTrue(proposal["gates"]["securitySensitive"])
            self.assertFalse((root / "engineering.json").exists())

    def _write_host_fixture(self, root: Path) -> Path:
        agent = root / "agentic-skills-pack" / "agents"
        agent.mkdir(parents=True)
        (agent / "reviewer.md").write_text(
            "---\nname: reviewer\ndescription: A sufficiently useful reviewer description.\n---\n",
            encoding="utf-8",
        )
        profile = root / "adapters" / "permission-profiles.json"
        profile.parent.mkdir(parents=True)
        profile.write_text(json.dumps({
            "hostMappings": {
                "opencode": {
                    "permissionVocabularies": {
                        "opencode-v1": {"shell": "bash", "subagent": "task"},
                        "opencode-v2": {"shell": "shell", "subagent": "subagent"},
                    },
                    "agentShellPolicies": {"deny": [], "ask": ["reviewer"]},
                }
            }
        }), encoding="utf-8")
        return root / "opencode.json"

    def _v2_config(
        self,
        shell_action: str = "shell",
        subagent_action: str = "subagent",
        shell_effect: str = "ask",
    ) -> dict:
        return {
            "agents": {
                "reviewer": {
                    "mode": "subagent",
                    "permissions": [
                        {"action": "edit", "resource": "*", "effect": "deny"},
                        {"action": shell_action, "resource": "*", "effect": shell_effect},
                        {"action": subagent_action, "resource": "*", "effect": "deny"},
                    ],
                }
            }
        }

    def _v1_config(self) -> dict:
        return {
            "agent": {
                "reviewer": {
                    "mode": "subagent",
                    "permission": {"edit": "deny", "bash": "ask", "task": "deny"},
                }
            }
        }

    def test_opencode_host_verification_checks_registration_and_permissions(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            config = self._write_host_fixture(root)
            config.write_text(json.dumps(self._v2_config()), encoding="utf-8")
            self.assertEqual(engctl.verify_opencode_config(root, config), [])

            config.write_text(
                json.dumps(self._v2_config(shell_action="bash", subagent_action="task")),
                encoding="utf-8",
            )
            findings = engctl.verify_opencode_config(root, config)
            self.assertIn("agent shell permission is not bounded: reviewer", findings)
            self.assertIn("agent nested-subagent permission is not denied: reviewer", findings)
            self.assertIn("agent uses unsupported bash permission alias: reviewer", findings)
            self.assertIn("agent uses unsupported task permission alias: reviewer", findings)

    def test_opencode_host_verification_reads_v1_permission_map(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            config = self._write_host_fixture(root)
            config.write_text(json.dumps(self._v1_config()), encoding="utf-8")
            self.assertEqual(engctl.verify_opencode_config(root, config, "opencode-v1"), [])

            config.write_text(json.dumps({
                "agent": {
                    "reviewer": {
                        "mode": "subagent",
                        "permission": {"edit": "deny", "bash": "deny", "task": "ask"},
                    }
                }
            }), encoding="utf-8")
            findings = engctl.verify_opencode_config(root, config, "opencode-v1")
            self.assertIn("agent bash permission does not match profile: reviewer (expected ask, got deny)", findings)
            self.assertIn("agent nested-task permission is not denied: reviewer", findings)

    def test_opencode_host_verification_shell_policy_override(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            config = self._write_host_fixture(root)
            config.write_text(
                json.dumps(self._v2_config(shell_action="shell", shell_effect="deny")),
                encoding="utf-8",
            )
            # The fixture profile asks for approval; an explicit all-deny
            # check accepts a stricter config than the profile requests.
            self.assertEqual(
                engctl.verify_opencode_config(
                    root, config, shell_policy="all-deny",
                ),
                [],
            )
            config.write_text(
                json.dumps(self._v2_config(shell_action="bash")),
                encoding="utf-8",
            )
            findings = engctl.verify_opencode_config(
                root, config, shell_policy="all-deny",
            )
            self.assertIn("agent shell permission is not bounded: reviewer", findings)

    def test_opencode_host_verification_rejects_wrong_config_shape(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            config = self._write_host_fixture(root)

            config.write_text(json.dumps({
                "agent": {
                    "reviewer": {
                        "mode": "subagent",
                        "permissions": [
                            {"action": "edit", "resource": "*", "effect": "deny"},
                        ],
                    }
                }
            }), encoding="utf-8")
            findings = engctl.verify_opencode_config(root, config, "opencode-v1")
            self.assertIn(
                "OpenCode V1 does not support the permissions array; use the permission map: reviewer",
                findings,
            )

            config.write_text(json.dumps({
                "agents": {
                    "reviewer": {
                        "mode": "subagent",
                        "permission": {"edit": "deny"},
                    }
                }
            }), encoding="utf-8")
            findings = engctl.verify_opencode_config(root, config)
            self.assertIn(
                "OpenCode V2 ignores the per-agent permission map; use the permissions array: reviewer",
                findings,
            )

            config.write_text(json.dumps({
                "agent": {
                    "reviewer": {
                        "mode": "subagent",
                        "permission": {"edit": "deny", "bash": "ask", "task": "deny"},
                    }
                }
            }), encoding="utf-8")
            findings = engctl.verify_opencode_config(root, config)
            self.assertIn("OpenCode opencode-v2 ignores the agent key; use agents", findings)


if __name__ == "__main__":
    unittest.main()
