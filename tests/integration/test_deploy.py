"""Only exercise deployment inside a disposable home and checkout."""
import io
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
INITIAL_VERSION = "0.1.0"
sys.path.insert(0, str(ROOT / "scripts"))

from deploy import run


class DeploymentTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        base = Path(temp.name)
        self.home = base / "empty home"
        self.home.mkdir()
        self.repo = base / "source"
        self.repo.mkdir()
        for folder in ("global", "scripts", "docs", "tests/scenarios"):
            shutil.copytree(ROOT / folder, self.repo / folder)
        for name in ("bundle.json", "README.md", "ROADMAP.md", "AGENTS.md"):
            shutil.copy(ROOT / name, self.repo)
        # Exercise a fixed upgrade history independently of the release being built.
        (self.repo / "VERSION").write_text(INITIAL_VERSION + "\n")
        self.guide = self.home / "AGENTS.md"
        self.source = self.repo / "global/AGENTS.md"
        self.store = self.home / ".engineering-standards"
        self.current = self.store / "current"

    def command(self, action):
        return run(action, self.home, self.repo, apply=True)

    def install(self):
        return self.command("install")

    def rollback(self, version=INITIAL_VERSION):
        return run("rollback", self.home, self.repo, apply=True, version=version)

    def upgrade(self):
        (self.repo / "VERSION").write_text("0.2.0\n")
        self.source.write_text(self.source.read_text() + "\nNew version.\n")
        self.command("update")

    def test_install_update_rollback_preserve_config(self):
        config = self.home / "config.toml"
        config.write_text("keep me")
        self.install()
        first = self.guide.read_text()
        self.assertEqual(first, self.source.read_text())
        self.assertTrue((self.current / "templates/ADR.md").is_file())
        self.assertTrue((self.current / "templates/RELEASE_NOTES.md").is_file())
        record = "templates/RELEASE_VERIFICATION.md"
        self.assertEqual((self.current / record).read_bytes(),
                         (self.repo / "global" / record).read_bytes())
        self.upgrade()
        self.assertNotEqual(first, self.guide.read_text())
        self.rollback()
        self.assertEqual(first, self.guide.read_text())
        self.assertEqual(config.read_text(), "keep me")
        self.rollback("0.2.0")
        self.assertIn("New version.", self.guide.read_text())

    def test_previews_and_commands(self):
        for action, args in (("install", []), ("update", ["--dev-link"]),
                             ("rollback", ["--version", INITIAL_VERSION])):
            cmd = [sys.executable, self.repo / "scripts" / f"{action}.py",
                   "--home", self.home, *args]
            before = list(self.home.iterdir())
            result = subprocess.run(cmd, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Preview", result.stdout)
            self.assertEqual(before, list(self.home.iterdir()))
            subprocess.run([*cmd, "--apply"], check=True, capture_output=True)
            self.assertEqual(self.guide.read_text(), self.source.read_text())
        bad = subprocess.run(cmd[:-1] + ["../"], capture_output=True)
        self.assertNotEqual(bad.returncode, 0)

    def test_no_overwrites_or_shadowed_configuration(self):
        for path in (self.guide, self.home / "AGENTS.override.md", self.store):
            with self.subTest(path=path):
                path.write_text("user")
                with self.assertRaises(ValueError):
                    self.install()
                self.assertEqual(path.read_text(), "user")
                path.unlink()
        self.guide.symlink_to("dangling")
        with self.assertRaises(ValueError):
            self.install()
        self.assertEqual(self.guide.readlink(), Path("dangling"))

    def test_unmanaged_or_missing_home(self):
        alias = self.repo / "alias"
        alias.symlink_to(self.home)
        for path in (alias, self.home / "missing", Path("."), self.repo / "global"):
            with self.assertRaises(ValueError):
                run("install", path, self.repo, apply=True)
        with self.assertRaises(ValueError):
            self.command("update")

    def test_bad_versions_or_missing_snapshots(self):
        self.install()
        for ver in ("../../outside", "0.2", "01.2.3", "0.2.0", "0.0.1", ""):
            with self.subTest(version=ver), self.assertRaises(ValueError):
                self.rollback(ver)
        for ver in (INITIAL_VERSION, "0.0.1", "not-semver"):
            (self.repo / "VERSION").write_text(ver)
            with self.assertRaises(ValueError):
                self.command("update")

    def test_invalid_candidate_does_not_switch(self):
        self.install()
        previous = self.current.readlink()
        (self.repo / "VERSION").write_text("0.2.0")
        self.source.unlink()
        with self.assertRaises(ValueError):
            self.command("update")
        self.assertEqual(previous, self.current.readlink())

    def test_tampered_retained_version_rejected(self):
        self.install()
        old = self.guide.resolve()
        self.upgrade()
        old.write_text("untrusted")
        with self.assertRaises(ValueError):
            self.rollback()
        self.assertIn("New version.", self.guide.read_text())

    def test_development_mode_requires_explicit_action(self):
        self.install()
        first = self.guide.read_text()
        self.source.write_text(first + "\nNew draft.\n")
        self.assertEqual(self.guide.read_text(), first)
        run("update", self.home, self.repo, apply=True, dev_link=True)
        self.assertEqual(self.guide.resolve(), self.source)
        self.rollback()
        self.assertEqual(self.guide.read_text(), first)

    def test_interrupted_switch_keeps_existing_guide(self):
        self.install()
        previous = self.guide.read_text()
        with patch("deploy.os.replace", side_effect=OSError("interrupted")):
            with self.assertRaises(OSError):
                self.upgrade()
        self.assertEqual(previous, self.guide.read_text())
        self.command("update")
        self.assertIn("New version.", self.guide.read_text())

    def test_external_pointer_or_unmanaged_guide(self):
        self.install()
        self.current.unlink()
        self.current.symlink_to("../unmanaged")
        with self.assertRaises(ValueError):
            self.rollback()
        self.guide.unlink()
        self.guide.write_text("replacement")
        with self.assertRaises(ValueError):
            self.rollback()
        self.assertEqual(self.guide.read_text(), "replacement")

    def test_preview_cli_rejects_abbreviated_apply(self):
        cmd = [sys.executable, ROOT / "scripts/install.py", "--home", self.home, "--app"]
        result = subprocess.run(cmd, capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(list(self.home.iterdir()), [])

    def test_documented_entrypoints(self):
        release_version = (ROOT / "VERSION").read_text().strip()
        for action, suffix in (("install", []), ("update", ["--dev-link"]),
                               ("rollback", ["--version", release_version])):
            path = str(ROOT / "scripts" / f"{action}.py")
            # Importing an entry point must never trigger the operation.
            before = list(self.home.iterdir())
            runpy.run_path(path, run_name=f"test_import_{action}")
            self.assertEqual(before, list(self.home.iterdir()))
            args = [path, "--home", str(self.home), "--apply", *suffix]
            with patch.object(sys, "argv", args), redirect_stdout(io.StringIO()):
                runpy.run_path(path, run_name="__main__")
        with patch.object(sys, "argv", args[:-1] + ["no"]), redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit) as raised:
                runpy.run_path(path, run_name="__main__")
        self.assertEqual(raised.exception.code, 2)

    def test_existing_user_file_appears_before_bootstrap_commits(self):
        original = Path.symlink_to

        def collide(path, target):
            if path == self.guide:
                path.write_text("keep")
            original(path, target)

        with patch.object(Path, "symlink_to", collide), self.assertRaises(FileExistsError):
            self.install()
        self.assertEqual(self.guide.read_text(), "keep")
        self.assertFalse(self.store.exists())

    def test_reject_partial_copy(self):
        with patch("deploy.contents", return_value={}), self.assertRaises(ValueError):
            self.install()
        self.assertEqual(list(self.home.iterdir()), [])

    def test_version_reuse_and_previews(self):
        run("install", self.home, self.repo)
        self.assertFalse(self.guide.exists())
        self.install()
        self.upgrade()
        self.rollback()
        run("rollback", self.home, self.repo, version="0.2.0")
        (self.repo / "VERSION").write_text("0.3.0")
        run("update", self.home, self.repo)
        self.assertFalse(list(self.store.glob("0.3.0--*")))
        (self.repo / "VERSION").write_text("0.2.0")
        self.source.write_text(self.source.read_text() + "changed again")
        with self.assertRaises(ValueError):
            self.command("update")

    def test_bad_mode_and_store(self):
        with self.assertRaises(ValueError):
            run("install", self.home, self.repo, dev_link=True)
        self.install()
        self.current.unlink()
        with self.assertRaises(ValueError):
            self.rollback()
        other = self.store.rename(self.home / "elsewhere")
        self.store.symlink_to(other)
        with self.assertRaises(ValueError):
            self.rollback()

    def test_update_checks_active_snapshot(self):
        self.install()
        existing = self.current.readlink()
        self.guide.resolve().write_text("local changes")
        with self.assertRaises(ValueError):
            self.upgrade()
        self.assertEqual(self.current.readlink(), existing)
        self.current.unlink()
        self.current.symlink_to(self.home / "other/global")
        with self.assertRaises(ValueError):
            self.command("update")

    def test_tampered_pointer_digest(self):
        self.install()
        original = self.current.readlink()
        self.current.unlink()
        self.current.symlink_to(INITIAL_VERSION + "--" + "0" * 64)
        with self.assertRaises(ValueError):
            self.upgrade()
        self.rollback()
        self.assertEqual(self.current.readlink(), original)

    def test_preview_binds_operation_and_source(self):
        from preview import describe, summary
        def plan():
            return describe("install", self.home, self.repo)
        initial = plan()
        self.assertEqual(plan(), initial)
        self.assertEqual(initial["prior"]["mode"], "absent")
        self.assertEqual(initial["proposed"]["mode"], "snapshot")
        self.assertEqual(initial["version"], INITIAL_VERSION)
        self.assertEqual(initial["destination"], str(self.home))
        self.assertIn(initial["preview_id"], summary(initial))
        self.assertIsNone(initial["revision"])
        self.source.write_text(self.source.read_text() + "\nEdited\n")
        self.assertNotEqual(initial["preview_id"], plan()["preview_id"])
        self.assertEqual(list(self.home.iterdir()), [])

    def test_preview_records_checkout_revision(self):
        from preview import describe
        git = ["git", "-C", str(self.repo)]
        subprocess.run(git + ["init", "-q"], check=True)
        with self.assertRaises(ValueError):
            describe("install", self.home, self.repo)
        subprocess.run(git + ["-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                              "-c", "commit.gpgSign=false", "-c", "core.hooksPath=/dev/null",
                              "commit", "-qm", "fixture", "--allow-empty"], check=True)
        head = subprocess.check_output(git + ["rev-parse", "HEAD"], text=True).strip()
        self.assertEqual(describe("install", self.home, self.repo)["revision"], head)

    def test_preview_modes_and_recovery_source(self):
        from preview import describe
        self.install()
        previous = self.current.resolve()
        link = describe("update", self.home, self.repo, dev_link=True)
        self.assertEqual(link["prior"]["mode"], "snapshot")
        self.assertEqual(link["proposed"]["mode"], "development")
        self.upgrade()
        rollback = describe("rollback", self.home, self.repo, version=INITIAL_VERSION)
        self.assertEqual(rollback["source"], str(previous))
        self.assertEqual(rollback["effect"], "select retained snapshot")

    def test_preview_validates_transition_and_reuse(self):
        from preview import describe
        def update():
            return describe("update", self.home, self.repo)
        with self.assertRaises(ValueError):
            describe("install", self.home, self.repo, dev_link=True)
        self.install()
        with self.assertRaises(ValueError):
            update()
        (self.repo / "VERSION").write_text("0.2.0")
        self.assertIn("copy", update()["effect"])
        self.command("update")
        self.rollback()
        self.assertEqual(update()["effect"], "select retained snapshot")
        self.source.write_text(self.source.read_text() + "\nChanged\n")
        with self.assertRaises(ValueError):
            update()
        (self.repo / "VERSION").unlink()
        with self.assertRaises(ValueError):
            update()

    def test_damaged_active_directory_in_rollback_preview(self):
        from preview import describe
        self.install()
        self.upgrade()
        self.current.resolve().rename(self.home / "moved")
        plan = describe("rollback", self.home, self.repo, version=INITIAL_VERSION)
        self.assertIsNone(plan["prior"]["fingerprint"])
        self.rollback()
        run("update", self.home, self.repo, dev_link=True, apply=True)
        self.source.parent.rename(self.repo / "missing")
        with self.assertRaises(ValueError):
            describe("update", self.home, self.repo)
