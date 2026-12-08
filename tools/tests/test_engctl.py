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
            self.assertEqual(findings, ["routing references missing skill: missing-skill"])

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

    def test_opencode_host_verification_checks_registration_and_permissions(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            agent = root / "agentic-skills-pack" / "agents"
            agent.mkdir(parents=True)
            (agent / "reviewer.md").write_text(
                "---\nname: reviewer\ndescription: A sufficiently useful reviewer description.\n---\n",
                encoding="utf-8",
            )
            config = root / "opencode.json"
            config.write_text(json.dumps({
                "agents": {
                    "reviewer": {
                        "mode": "subagent",
                        "permissions": [
                            {"action": "edit", "resource": "*", "effect": "deny"},
                            {"action": "bash", "resource": "*", "effect": "ask"},
                            {"action": "task", "resource": "*", "effect": "deny"},
                        ],
                    }
                }
            }), encoding="utf-8")
            self.assertEqual(engctl.verify_opencode_config(root, config), [])

            config.write_text(json.dumps({
                "agents": {
                    "reviewer": {
                        "mode": "subagent",
                        "permissions": [
                            {"action": "edit", "resource": "*", "effect": "deny"},
                            {"action": "shell", "resource": "*", "effect": "ask"},
                            {"action": "subagent", "resource": "*", "effect": "deny"},
                        ],
                    }
                }
            }), encoding="utf-8")
            findings = engctl.verify_opencode_config(root, config)
            self.assertIn("agent bash permission is not bounded: reviewer", findings)
            self.assertIn("agent nested-task permission is not denied: reviewer", findings)
            self.assertIn("agent uses unsupported shell permission alias: reviewer", findings)
            self.assertIn("agent uses unsupported subagent permission alias: reviewer", findings)


if __name__ == "__main__":
    unittest.main()
