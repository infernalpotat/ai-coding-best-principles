"""Reject incomplete, inconsistent and unsafe source bundles."""
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from bundle import read_bundle
from policy import audit


class PolicyTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for folder in ("global", "docs", "scripts", "tests/scenarios", "LICENSES"):
            shutil.copytree(ROOT / folder, self.root / folder)
        for name in ("bundle.json", "VERSION", "README.md", "ROADMAP.md", "AGENTS.md", "LICENSE"):
            shutil.copy(ROOT / name, self.root)
        self.guide = self.root / "global/AGENTS.md"

    def test_plan_states_and_active_routes(self):
        plans = self.root / "docs/plans"
        for path in plans.glob("PLAN-*.md"):
            with self.subTest(plan=path.name):
                text = path.read_text()
                self.assertTrue(text.startswith(f"# {path.stem} · "))
                state = text.splitlines()[2]
                self.assertRegex(state, r"^\*\*State — (Proposed|Approved|Active|Blocked|"
                                        r"Completed|Superseded|Cancelled)\.\*\*")
                if state.startswith("**State — Active."):
                    for name in ("AGENTS.md", "README.md"):
                        self.assertIn(f"](docs/plans/{path.name})", (self.root / name).read_text())
                if state.startswith("**State — Completed."):
                    self.assertNotIn("Resume at section", text)
                    self.assertNotIn("## Current checkpoint", text)

    def test_approved_inventory(self):
        files = read_bundle(self.root)
        self.assertEqual(len(files), 50)
        self.assertEqual(sum(name.startswith("templates/") for name in files), 24)
        self.assertIn("templates/ADR.md", files)
        self.assertNotIn("docs/REQUIREMENTS.md", files)
        self.assertEqual(audit(self.root)[0], 106)

    def test_technology_route_covers_components_and_support_in_existing_stacks(self):
        link = "[Technology selection](standards/engineering/technology-selection.md)"
        route, = [line for line in self.guide.read_text().splitlines()
                  if line.startswith("| ") and link in line]
        for trigger in ("stack", "consequential component", "support obligation"):
            self.assertIn(trigger, route)

    def test_communication_route_and_decisions(self):
        topic = "standards/workflow/communication.md"
        self.assertIn(f"]({topic})", self.guide.read_text())
        path = self.root / "global" / topic
        lines = path.read_text().splitlines(keepends=True)
        path.write_text("".join(line for line in lines if not line.startswith("| Approval request |")))
        with self.assertRaisesRegex(ValueError, "COM-002"):
            audit(self.root)

    def test_reject_broken_permission_links(self):
        grant = self.root / "LICENSES/ADDITIONAL-PERMISSIONS.md"
        grant.write_text(grant.read_text() + "\n[Missing](lost.txt)\n")
        with self.assertRaisesRegex(ValueError, "lost.txt"):
            audit(self.root)

    def test_review_and_release_templates_are_reachable_and_distinct(self):
        files = read_bundle(self.root)
        for topic, template, heading in (
            ("pull-requests", "PULL_REQUEST", "## Suggested review order"),
            ("releases", "RELEASE_NOTES", "## Migration"),
            ("releases", "RELEASE_VERIFICATION", "## Source and build history"),
        ):
            with self.subTest(topic=topic):
                path = f"templates/{template}.md"
                guide = files[f"standards/workflow/{topic}.md"].decode()
                self.assertIn(f"](../../{path})", guide)
                self.assertIn(heading, files[path].decode())
        proposal = files["templates/PULL_REQUEST.md"].decode()
        self.assertIn("## Proposed integration", proposal)
        self.assertIn("squash subject and body", proposal)
        self.assertIn("ancestry-preserving", proposal)
        self.assertNotIn("templates/CHANGELOG.md", files)

    def test_release_evidence_is_separate_from_public_notes(self):
        files = read_bundle(self.root)
        guide = files["standards/workflow/releases.md"].decode()
        self.assertIn("[release notes](../../templates/RELEASE_NOTES.md)", guide)
        self.assertIn("[release verification](../../templates/RELEASE_VERIFICATION.md)", guide)
        notes = files["templates/RELEASE_NOTES.md"].decode()
        evidence = files["templates/RELEASE_VERIFICATION.md"].decode()
        for heading in ("## Decisions and permissions", "## Artifact inventory",
                        "## Recovery", "## Publication and reconciliation"):
            self.assertIn(heading, evidence)
            self.assertNotIn(heading, notes)

    def test_template_routes_match_their_purposes(self):
        files = read_bundle(self.root)
        for topic, label, template in (
            ("workflow/debugging", "investigation", "INVESTIGATION"),
            ("quality/verification", "verification strategy", "TESTING"),
            ("workflow/documentation", "ADRs", "ADR"),
        ):
            with self.subTest(topic=topic):
                guide = files[f"standards/{topic}.md"].decode()
                self.assertIn(f"[{label}](../../templates/{template}.md)", guide)
        documentation = files["standards/workflow/documentation.md"].decode()
        self.assertNotIn("[templates](../../templates/README.md)", documentation)

    def test_missing_and_unapproved_payload(self):
        extra = self.guide.with_name("secrets.env")
        extra.write_text("local")
        with self.assertRaises(ValueError):
            read_bundle(self.root)
        extra.unlink()
        self.guide.unlink()
        with self.assertRaises(ValueError):
            read_bundle(self.root)

    def test_link_instead_of_template(self):
        path = self.root / "global/templates"
        path.rename(self.root / "elsewhere")
        path.symlink_to(self.root / "elsewhere")
        with self.assertRaises(ValueError):
            read_bundle(self.root)

    def test_bad_document(self):
        for text in ("[broken](missing.md)", "[outside](../VERSION)", "```", "x "):
            with self.subTest(text=text):
                original = self.guide.read_text()
                self.guide.write_text(original + "\n" + text + "\n")
                with self.assertRaises(ValueError):
                    audit(self.root)
                self.guide.write_text(original)

    def test_missing_gate_or_context_overflow(self):
        content = self.guide.read_text()
        for bad in (content.replace("Separate decisions", "Later"), content + "a" * 32769):
            self.guide.write_text(bad)
            with self.assertRaises(ValueError):
                audit(self.root)

    def test_duplicate_requirement(self):
        index = self.root / "docs/REQUIREMENTS.md"
        index.write_text(index.read_text().replace("GOV-002", "GOV-001"))
        with self.assertRaises(ValueError):
            audit(self.root)

    def test_classification_table_and_gates_cannot_silently_drift(self):
        text = self.guide.read_text()
        for original, replacement in (
            ("**Default**", "**Optional**"),
            ("| Governance | Creation", "| Other | Creation"),
            ("| **Recommended** |", "| **Default** |"),
            ("| **Default** |", "| **Default** | extra |"),
        ):
            with self.subTest(change=replacement), self.assertRaises(ValueError):
                self.guide.write_text(text.replace(original, replacement))
                audit(self.root)

    def test_rejects_incomplete_standard(self):
        path = self.root / "global/standards/workflow/git.md"
        text = path.read_text()
        for missing in ("## Related guidance", "../../AGENTS.md"):
            with self.subTest(missing=missing), self.assertRaises(ValueError):
                path.write_text(text.replace(missing, ""))
                read_bundle(self.root)

    def test_scenario_must_refer_to_live_guidance(self):
        cases = self.root / "tests/scenarios/decisions.json"
        cases.write_text(cases.read_text().replace("invalidate approval", "invent approval"))
        with self.assertRaises(ValueError):
            audit(self.root)

    def test_missing_route_table_and_symlink_root(self):
        content = self.guide.read_text()
        for bad in (content.replace("[Testing]", "missing").replace(
                "(standards/quality/testing.md)", ""), content + "\n| open table\n"):
            self.guide.write_text(bad)
            with self.assertRaises(ValueError):
                read_bundle(self.root)
        folder = self.guide.parent
        destination = folder.rename(self.root / "outside")
        folder.symlink_to(destination)
        with self.assertRaises(ValueError):
            read_bundle(self.root)

    def test_malformed_register(self):
        index = self.root / "docs/REQUIREMENTS.md"
        content = index.read_text()
        for bad in (content.replace("GOV-001", "unknown"),
                    content.replace("GOV-011", "GOV-012"),
                    content.split("| LIB-003")[0], "# Title\n\n## No owner\n",
                    content.replace("engineering/naming-conventions.md",
                                    "engineering/architecture.md")):
            index.write_text(bad)
            with self.assertRaises(ValueError):
                audit(self.root)

    def test_external_and_invalid_project_link(self):
        readme = self.root / "README.md"
        readme.write_text("# [Web](https://example.org)\n")
        audit(self.root)
        readme.write_text("# [Missing](lost.md)\n")
        with self.assertRaises(ValueError):
            audit(self.root)

    def test_incomplete_scenario(self):
        cases = self.root / "tests/scenarios/decisions.json"
        for text in ('[]', '[{"id": "UNKNOWN"}]'):
            cases.write_text(text)
            with self.assertRaises(ValueError):
                audit(self.root)
