"""Only exercise deployment inside a disposable home and checkout."""
import fcntl
import io
import json
import os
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


class DeploymentFixture(unittest.TestCase):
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

    def command(self, action, **options):
        plan = run(action, self.home, self.repo, **options)
        return run(action, self.home, self.repo, apply=plan["preview_id"], **options)

    def install(self):
        return self.command("install")

    def rollback(self, version=INITIAL_VERSION):
        return self.command("rollback", version=version)

    def upgrade(self):
        (self.repo / "VERSION").write_text("0.2.0\n")
        self.source.write_text(self.source.read_text() + "\nNew version.\n")
        self.command("update")


class DeploymentTests(DeploymentFixture):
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
            old = subprocess.run([*cmd, "--apply"], capture_output=True, text=True)
            self.assertNotEqual(old.returncode, 0)
            self.assertIn("preview", old.stderr.lower())
            self.assertEqual(before, list(self.home.iterdir()))
            token = result.stdout.split("Preview ID ")[1].strip()
            applied = subprocess.check_output([*cmd, "--apply", token, "--json"], text=True)
            self.assertEqual(json.loads(applied)["preview_id"], token)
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
        self.command("update", dev_link=True)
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
            args = [path, "--home", str(self.home), "--json", *suffix]
            with patch.object(sys, "argv", args), redirect_stdout(io.StringIO()) as output:
                runpy.run_path(path, run_name="__main__")
            args[1:1] = ["--apply", json.loads(output.getvalue())["preview_id"]]
            with patch.object(sys, "argv", args), redirect_stdout(io.StringIO()):
                runpy.run_path(path, run_name="__main__")
        with patch.object(sys, "argv", args[:-1] + ["no"]), redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit) as raised:
                runpy.run_path(path, run_name="__main__")
        self.assertEqual(raised.exception.code, 2)

    def test_existing_user_file_appears_before_bootstrap_commits(self):
        original = os.link

        def collide(source, path, **kwargs):
            if path == self.guide:
                path.write_text("keep")
            original(source, path, **kwargs)

        with patch("deploy.os.link", collide), self.assertRaises(FileExistsError):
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
        env = dict(HOME=str(self.repo.parent), PATH=os.environ["PATH"], GIT_CONFIG_NOSYSTEM="1")
        subprocess.run(git + ["init", "-q", "--template="], check=True, env=env)
        with self.assertRaises(ValueError):
            describe("install", self.home, self.repo)
        subprocess.run(git + ["-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                              "-c", "commit.gpgSign=false", "-c", "core.hooksPath=/dev/null",
                              "commit", "-qm", "fixture", "--allow-empty"], check=True, env=env)
        head = subprocess.check_output(git + ["rev-parse", "HEAD"], text=True, env=env).strip()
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
        self.command("update", dev_link=True)
        self.source.parent.rename(self.repo / "missing")
        with self.assertRaises(ValueError):
            describe("update", self.home, self.repo)

    def test_preview_must_match_approved_operation(self):
        plan = run("install", self.home, self.repo)
        token = plan["preview_id"]
        other = self.repo / "other"
        other.mkdir()
        for path, approval in [(other, token), (self.home, True), (self.home, ""), (self.home, "x")]:
            with self.assertRaises(ValueError):
                run("install", path, self.repo, apply=approval)
            self.assertFalse(list(path.iterdir()))
        self.source.write_text(self.source.read_text() + "\nChanged after preview\n")
        with self.assertRaises(ValueError):
            run("install", self.home, self.repo, apply=token)
        self.assertFalse(list(self.home.iterdir()))
        self.install()
        (self.repo / "VERSION").write_text("0.2.0")
        token = run("update", self.home, self.repo)["preview_id"]
        with self.assertRaises(ValueError):
            run("update", self.home, self.repo, dev_link=True, apply=token)
        self.command("update", dev_link=True)
        self.rollback()
        with self.assertRaises(ValueError):
            run("update", self.home, self.repo, apply=token)

    def test_contending_process_cannot_apply(self):
        token = run("install", self.home, self.repo)["preview_id"]
        fd = os.open(self.home, os.O_DIRECTORY)
        self.addCleanup(os.close, fd)
        fcntl.flock(fd, fcntl.LOCK_EX)
        result = subprocess.run([sys.executable, self.repo / "scripts/install.py",
                                 "--home", self.home, "--apply", token], capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(list(self.home.iterdir()))

    def test_change_during_staging_holds_switch(self):
        self.install()
        previous = self.current.readlink()
        (self.repo / "VERSION").write_text("0.2.0")
        original = Path.rename

        def interfere(path, destination):
            result = original(path, destination)
            if path.name == "payload":
                self.source.write_text(self.source.read_text() + "\nUnexpected change\n")
            return result

        with patch.object(Path, "rename", interfere), self.assertRaises(ValueError):
            self.command("update")
        self.assertEqual(self.current.readlink(), previous)

    def test_valid_version_change_at_final_recheck_holds_switch(self):
        self.install()
        previous = self.current.readlink()
        version = self.repo / "VERSION"
        version.write_text("0.2.0")
        original = Path.rename

        def advance(path, destination):
            result = original(path, destination)
            if path.name == "payload":
                version.write_text("0.3.0")
            return result

        with patch.object(Path, "rename", advance), self.assertRaisesRegex(ValueError, "Conditions changed"):
            self.command("update")
        self.assertEqual(self.current.readlink(), previous)

    def test_path_display_and_damaged_state_are_unambiguous(self):
        from preview import summary
        self.home = self.home.rename(self.home.parent / "line\nPreview ID fake")
        self.assertNotIn("\nPreview ID fake", summary(run("install", self.home, self.repo)))
        self.install()
        self.upgrade()
        active = self.home / ".engineering-standards/current"
        (active / "AGENTS.md").write_text("damaged")
        damaged = run("rollback", self.home, self.repo, version=INITIAL_VERSION)
        self.assertIn("damaged", summary(damaged))
        (active / "invalid").touch()
        invalid = run("rollback", self.home, self.repo, version=INITIAL_VERSION)
        self.assertEqual(invalid["prior"]["health"], "invalid")
        active.resolve().rename(self.home / "moved")
        absent = run("rollback", self.home, self.repo, version=INITIAL_VERSION)
        self.assertEqual(absent["prior"]["health"], "missing")
        self.assertNotEqual(absent["preview_id"], invalid["preview_id"])

    def test_post_switch_interference_is_reported(self):
        self.install()
        original = os.replace

        def replace_again(path, current):
            original(path, current)
            target = current.readlink()
            current.unlink()
            current.symlink_to(target)

        with patch("deploy.os.replace", replace_again), self.assertRaises(ValueError):
            self.upgrade()

    def test_post_switch_content_change_is_reported(self):
        self.install()
        original = os.replace

        def modify(path, current):
            original(path, current)
            (current / "AGENTS.md").write_text("unknown change")

        with patch("deploy.os.replace", modify), self.assertRaises(ValueError):
            self.upgrade()
        self.assertEqual(self.guide.read_text(), "unknown change")

    def test_source_change_before_copy(self):
        with patch("deploy.read_bundle", return_value={}), self.assertRaises(ValueError):
            self.install()
        self.assertFalse(list(self.home.iterdir()))

    def test_recovery_requires_independent_files(self):
        self.install()
        os.link(self.guide.resolve(), self.home / "shared")
        with self.assertRaises(ValueError):
            self.command("update", dev_link=True)
        self.assertEqual(self.guide.read_text(), self.source.read_text())

    def test_linked_update_selects_verified_recovery(self):
        self.install()
        first = self.current.resolve()
        self.upgrade()
        second = self.current.resolve()
        self.command("update", dev_link=True)
        (self.repo / "VERSION").write_text("0.3.0")
        with self.assertRaisesRegex(ValueError, "recovery-version"):
            run("update", self.home, self.repo)
        plan = run("update", self.home, self.repo, recovery_version=INITIAL_VERSION)
        self.assertEqual(plan["recovery"]["target"], first.name)
        (first / "AGENTS.md").write_text("corrupted")
        with self.assertRaises(ValueError):
            run("update", self.home, self.repo, recovery_version=INITIAL_VERSION,
                apply=plan["preview_id"])
        self.assertEqual(self.guide.resolve(), self.source)
        self.command("update", recovery_version="0.2.0")
        self.assertTrue(second.exists())

    def test_link_with_no_independent_recovery_is_held(self):
        self.install()
        retained = self.current.resolve()
        self.command("update", dev_link=True)
        retained.rename(self.home / "removed")
        (self.repo / "VERSION").write_text("0.2.0")
        with self.assertRaises(ValueError):
            self.command("update")

    def test_broken_link_recovery_from_new_checkout(self):
        self.install()
        self.command("update", dev_link=True)
        old = self.source.parent
        self.repo = self.repo.rename(self.repo.parent / "moved")
        with self.assertRaises(ValueError):
            self.rollback()
        self.command("rollback", version=INITIAL_VERSION, from_link=old)
        self.assertTrue(self.guide.is_file())
        self.assertFalse(old.exists())

    def test_recovery_selection_and_old_path_limits(self):
        for options in (dict(from_link=self.source.parent), dict(recovery_version="0.2.0")):
            with self.assertRaises(ValueError):
                run("install", self.home, self.repo, **options)
        self.install()
        for path in (Path("global"), self.source.parent):
            with self.assertRaises(ValueError):
                run("rollback", self.home, self.repo, version=INITIAL_VERSION, from_link=path)
        self.command("update", dev_link=True)
        (self.repo / "VERSION").write_text("0.2.0")
        self.command("update")
        self.assertIn("0.2.0", self.current.readlink().name)


class RecoveryTests(DeploymentFixture):
    def prepare_fallback(self, action="update", fallback=INITIAL_VERSION):
        if action == "update":
            self.install()
            (self.repo / "VERSION").write_text("0.2.0")
        plan = run(action, self.home, self.repo, fallback=fallback)
        self.assertEqual(plan["recovery"]["attempts"], 1)
        return dict(apply=plan["preview_id"], fallback=fallback, approve_recovery=True)

    def test_recovery_requires_preview_and_separate_confirmation(self):
        options = self.prepare_fallback()
        for args in (dict(approve_recovery=True), dict(apply=options["apply"]),
                     dict(apply=options["apply"], fallback=INITIAL_VERSION),
                     dict(fallback="deactivate")):
            with self.assertRaises(ValueError):
                run("update", self.home, self.repo, **args)
        self.assertEqual(list(self.store.glob("0.2.0--*")), [])
        run("update", self.home, self.repo, **options)
        self.assertTrue(self.current.readlink().name.startswith("0.2.0--"))

    def test_confirmed_failure_recovers_once(self):
        options = self.prepare_fallback()
        old = self.current.readlink()
        with patch("recovery.activation_valid", return_value=False):
            with self.assertRaisesRegex(ValueError, "recovered"):
                run("update", self.home, self.repo, **options)
        self.assertEqual(self.current.readlink(), old)
        self.assertEqual(len(list(self.store.glob("recovery-*.attempt"))), 1)
        with self.assertRaises(ValueError):
            run("update", self.home, self.repo, **options)

    def test_first_install_can_only_deactivate_owned_entry(self):
        config = self.home / "config.toml"
        config.write_text("keep")
        options = self.prepare_fallback("install", "deactivate")
        with patch("recovery.activation_valid", return_value=False):
            with self.assertRaisesRegex(ValueError, "recovered"):
                run("install", self.home, self.repo, **options)
        self.assertFalse(os.path.lexists(self.guide))
        self.assertTrue(self.current.is_dir())
        self.assertEqual(config.read_text(), "keep")

    def test_fallback_interference_suspends_recovery(self):
        options = self.prepare_fallback()
        old = self.guide.resolve()
        def fail(_files):
            old.write_text("modified")
            return False
        with patch("recovery.activation_valid", fail), self.assertRaises(ValueError):
            run("update", self.home, self.repo, **options)
        self.assertTrue(self.current.readlink().name.startswith("0.2.0--"))
        self.assertEqual(old.read_text(), "modified")

    def test_failed_recovery_does_not_retry_after_restart(self):
        options = self.prepare_fallback()
        original = os.replace
        def interrupt(path, current):
            if path.readlink().name.startswith(INITIAL_VERSION + "--"):
                raise OSError("interrupted")
            original(path, current)
        with patch("recovery.activation_valid", return_value=False), patch("deploy.os.replace", interrupt):
            with self.assertRaisesRegex(ValueError, "inspect"):
                run("update", self.home, self.repo, **options)
        self.assertEqual(len(list(self.store.glob("recovery-*.attempt"))), 1)
        result = subprocess.run([sys.executable, self.repo / "scripts/update.py", "--home", self.home,
                                 "--apply", options["apply"], "--fallback", INITIAL_VERSION,
                                 "--approve-recovery"], capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertTrue(self.current.readlink().name.startswith("0.2.0--"))

    def test_conditional_limits_and_summary(self):
        from preview import summary
        with self.assertRaises(ValueError):
            run("install", self.home, self.repo, fallback=INITIAL_VERSION)
        self.install()
        self.upgrade()
        for opts in (dict(fallback=INITIAL_VERSION), dict(fallback="0.2.0", recovery_version="0.1.0")):
            with self.assertRaises(ValueError):
                run("rollback", self.home, self.repo, version=INITIAL_VERSION, **opts)
        plan = run("rollback", self.home, self.repo, version=INITIAL_VERSION, fallback="0.2.0")
        self.assertIn("one attempt", summary(plan))
        self.assertIn(self.current.readlink().name, summary(plan))

    def test_unapproved_failure_stops_without_recovery(self):
        with patch("recovery.activation_valid", return_value=False):
            with self.assertRaisesRegex(ValueError, "manual review"):
                self.install()
        self.assertTrue(self.guide.exists())
        self.assertFalse(list(self.store.glob("*.attempt")))

    def test_revocation_and_existing_record_block_attempt(self):
        opts = self.prepare_fallback()
        (self.store / "stop-recovery").touch()
        with patch("recovery.activation_valid", return_value=False), self.assertRaises(ValueError):
            run("update", self.home, self.repo, **opts)
        self.assertTrue(self.current.readlink().name.startswith("0.2.0--"))
        self.rollback()
        (self.store / "stop-recovery").unlink()
        opts["apply"] = run("update", self.home, self.repo, fallback=INITIAL_VERSION)["preview_id"]
        marker = self.store / ("recovery-" + opts["apply"] + ".attempt")
        marker.write_text("prior attempt")
        with patch("recovery.activation_valid", return_value=False), self.assertRaises(ValueError):
            run("update", self.home, self.repo, **opts)
        self.assertEqual(marker.read_text(), "prior attempt")
        self.assertTrue(self.current.readlink().name.startswith("0.2.0--"))

    def test_replaced_recovery_directory_is_not_approved(self):
        options = self.prepare_fallback()
        original = self.current.resolve()
        moved = self.home / "backup"

        def interfere(_files):
            if not moved.exists():
                original.rename(moved)
                shutil.copytree(moved, original)
            return False

        with patch("recovery.activation_valid", interfere), self.assertRaises(ValueError) as error:
            run("update", self.home, self.repo, **options)
        self.assertEqual(str(error.exception.__cause__), "Recovery identity changed")
        self.assertTrue(self.current.readlink().name.startswith("0.2.0--"))
        self.assertFalse(list(self.store.glob("*.attempt")))

    def test_first_install_recovery_preserves_replacement(self):
        options = self.prepare_fallback("install", "deactivate")
        def interfere(_files):
            self.guide.rename(self.home / "old")
            self.guide.write_text("keep me")
            return False
        with patch("recovery.activation_valid", interfere), self.assertRaises(ValueError):
            run("install", self.home, self.repo, **options)
        self.assertEqual(self.guide.read_text(), "keep me")

    def test_staged_route_failure_prevents_first_install(self):
        # A path that works in the checkout depends on a directory absent in the copy.
        (self.source.parent / "empty").mkdir()
        route = "standards/workflow/planning.md"
        self.source.write_text(self.source.read_text() + f"\n[Plan](empty/../{route})\n")
        self.assertTrue((self.source.parent / "empty" / ".." / route).is_file())
        with self.assertRaisesRegex(ValueError, "staged route"):
            self.install()
        self.assertFalse(os.path.lexists(self.guide))
        self.assertFalse(self.store.exists())

    def test_resolved_failure_cancels_recovery(self):
        opts = self.prepare_fallback()
        with patch("recovery.activation_valid", side_effect=[False, False, True]):
            with self.assertRaisesRegex(ValueError, "uncertain"):
                run("update", self.home, self.repo, **opts)
        self.assertTrue(self.current.readlink().name.startswith("0.2.0--"))

    def test_effective_path_limit_after_link_switch_recovers_without_mocking(self):
        self.install()
        old = self.current.readlink()
        # A direct source route fits Linux PATH_MAX, but the longer installed prefix does not.
        limit = os.pathconf(self.home, "PC_PATH_MAX")
        suffix = "standards/workflow/planning.md"
        step = "standards/../"
        repeats = (limit - len(os.fsencode(self.source.parent / suffix)) - 1) // len(step)
        route = step * repeats + suffix
        self.assertTrue((self.source.parent / route).is_file())
        self.assertGreaterEqual(len(os.fsencode(self.current / route)), limit)
        self.source.write_text(self.source.read_text() + f"\n[Plan]({route})\n")
        args = dict(dev_link=True, fallback=INITIAL_VERSION)
        plan = run("update", self.home, self.repo, **args)
        with self.assertRaisesRegex(ValueError, "recovered once"):
            run("update", self.home, self.repo, **args, approve_recovery=True,
                apply=plan["preview_id"])
        self.assertEqual(self.current.readlink(), old)
        self.assertEqual(len(list(self.store.glob("recovery-*.attempt"))), 1)

    def test_invalid_raw_entry_link_is_not_accepted(self):
        self.install()
        raw = os.readlink(self.guide) + "/"
        self.guide.unlink()
        os.symlink(raw, self.guide)
        with self.assertRaises(ValueError):
            self.upgrade()
        self.assertEqual(os.readlink(self.guide), raw)

    def test_candidate_cannot_be_its_own_recovery(self):
        self.install()
        self.upgrade()
        self.rollback()
        with self.assertRaises(ValueError):
            run("update", self.home, self.repo, recovery_version="0.2.0")

    def test_uncertain_route_failure_never_activates_fallback(self):
        options = self.prepare_fallback()
        with patch("recovery.routes_resolve", return_value=False), self.assertRaisesRegex(
                ValueError, "uncertain origin"):
            run("update", self.home, self.repo, **options)
        self.assertTrue(self.current.readlink().name.startswith("0.2.0--"))
        self.assertFalse(list(self.store.glob("*.attempt")))

    def test_retained_route_validation(self):
        from bundle import routes_resolve
        for invalid in ("../outside", "/absolute", "missing.md"):
            with self.assertRaises(ValueError):
                routes_resolve(self.repo, {"AGENTS.md": f"[route]({invalid})".encode()})
        self.install()
        prior = self.current.readlink()
        (self.repo / "VERSION").write_text("0.2.0")
        (self.source.parent / "empty").mkdir()
        self.source.write_text(self.source.read_text() + "\n[Plan](empty/../standards/workflow/planning.md)\n")
        with self.assertRaisesRegex(ValueError, "staged route"):
            self.command("update")
        self.assertEqual(self.current.readlink(), prior)

    def test_noncanonical_pointer_is_refused(self):
        self.install()
        raw = os.readlink(self.current)
        self.current.unlink()
        os.symlink(raw + "/", self.current)
        with self.assertRaises(ValueError):
            self.upgrade()

    def test_replaced_guide_during_recovery_is_preserved(self):
        opts = self.prepare_fallback("install", "deactivate")
        original = Path.unlink
        def replace(path, *args, **kwargs):
            original(path, *args, **kwargs)
            if path == self.guide:
                path.write_text("user content")
        with patch("recovery.activation_valid", return_value=False), patch.object(Path, "unlink", replace):
            with self.assertRaisesRegex(ValueError, "uncertain"):
                run("install", self.home, self.repo, **opts)
        self.assertEqual(self.guide.read_text(), "user content")


class InspectionTests(DeploymentFixture):
    def status(self, **kwargs):
        from inspection import inspect_home
        return inspect_home(self.home, self.repo, **kwargs)

    def git(self, *args):
        env = dict(HOME=str(self.repo.parent), PATH=os.environ["PATH"], GIT_CONFIG_NOSYSTEM="1")
        cmd = ["git", "-C", str(self.repo), "-c", "user.name=Fixture",
               "-c", "user.email=fixture@example.invalid", *args]
        return subprocess.check_output(cmd, env=env, text=True).strip()

    def test_check_exact_revision_for_live_worktree(self):
        self.git("init", "-q", "--template=")
        self.git("add", "global")
        self.git("commit", "-qm", "initial")
        self.install()
        self.assertEqual(self.status()["checkout"], "independent")
        self.command("update", dev_link=True)
        self.assertEqual(self.status()["checkout"], "live")
        self.assertEqual(self.status(ref="HEAD")["revision_effect"], "equivalent")
        self.source.write_text(self.source.read_text() + "\nNew draft\n")
        self.assertEqual(self.status(ref="HEAD")["revision_effect"], "hold")
        self.git("commit", "-qam", "changed")
        self.assertEqual(self.status(ref="HEAD~1")["revision_effect"], "hold")
        with self.assertRaises(ValueError):
            self.status(ref="missing")

    def test_interrupted_development_update_never_exposes_mixed_files(self):
        self.install()
        self.command("update", dev_link=True)
        first = self.guide.read_bytes()
        old = self.source.parent
        self.repo = self.repo.parent / "isolated"
        shutil.copytree(old.parent, self.repo)
        with self.assertRaises(ValueError):
            self.status()
        self.assertEqual(self.status(from_link=old)["checkout"], "independent")
        candidate = self.repo / "global/AGENTS.md"
        candidate.write_bytes(first + b"\nChange one\n")
        self.assertEqual(self.guide.read_bytes(), first)
        opts = dict(dev_link=True, from_link=old)
        plan = run("update", self.home, self.repo, **opts)
        route = self.repo / "global/standards/workflow/planning.md"
        route.write_bytes(route.read_bytes() + b"\nChange two\n")
        with self.assertRaises(ValueError):
            run("update", self.home, self.repo, apply=plan["preview_id"], **opts)
        with patch("deploy.os.replace", side_effect=OSError()), self.assertRaises(OSError):
            self.command("update", **opts)
        self.assertEqual(self.guide.read_bytes(), first)
        self.command("update", **opts)
        self.assertEqual(self.guide.resolve(), candidate)
        self.assertEqual((self.current / route.relative_to(candidate.parent)).read_bytes(),
                         route.read_bytes())

    def test_status_never_applies(self):
        self.install()
        before = self.current.lstat()
        args = [sys.executable, self.repo / "scripts/update.py", "--status", "--home", self.home]
        result = subprocess.check_output([*args, "--json"], text=True)
        self.assertEqual(json.loads(result)["checkout"], "independent")
        for flags in (["--apply", "abc"], ["--dev-link"], ["--approve-recovery"]):
            self.assertNotEqual(subprocess.run([*args, *flags], capture_output=True).returncode, 0)
        self.assertEqual(self.current.lstat(), before)

    def test_read_only_entrypoint_and_invalid_combinations(self):
        path = str(self.repo / "scripts/update.py")
        args = [path, "--home", str(self.home)]
        with self.assertRaises(ValueError):
            self.status()
        self.install()
        with patch.object(sys, "argv", args + ["--status"]), redirect_stdout(io.StringIO()) as out:
            runpy.run_path(path, run_name="__main__")
        self.assertEqual(json.loads(out.getvalue())["mode"], "snapshot")
        for opts in (["--status", "--apply", "a"], ["--check-revision", "HEAD"], ["--apply"],
                     ["--status", "--check-revision", ""], ["--status", "--expected-fingerprint", ""]):
            with patch.object(sys, "argv", args + opts), redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit):
                    runpy.run_path(path, run_name="__main__")

    def test_shared_or_already_live_checkout_held(self):
        self.install()
        duplicate = self.home / "linked"
        os.link(self.source, duplicate)
        with self.assertRaises(ValueError):
            self.command("update", dev_link=True)
        duplicate.unlink()
        self.command("update", dev_link=True)
        with self.assertRaises(ValueError):
            self.command("update", dev_link=True)
        os.link(self.source, duplicate)
        with self.assertRaises(ValueError):
            self.status()
        duplicate.unlink()
        original = self.source.parent
        moved = original.rename(self.repo / "moved")
        original.symlink_to(moved)
        with self.assertRaises(ValueError):
            self.status()

    def test_revision_with_extra_assets_is_held(self):
        self.git("init", "-q", "--template=")
        extra = self.source.parent / "extra.md"
        extra.write_text("unexpected")
        self.git("add", "global")
        self.git("commit", "-qm", "extra")
        extra.unlink()
        self.install()
        self.assertEqual(self.status(ref="HEAD")["revision_effect"], "isolated")
        self.command("update", dev_link=True)
        self.assertEqual(self.status(ref="HEAD")["revision_effect"], "hold")

    def test_independence_requires_an_unshared_candidate_tree(self):
        from bundle import contents
        self.install()
        linked = self.source.parent
        original = self.repo
        for mode in ("snapshot", "development"):
            self.repo = original
            if mode == "development":
                self.command("update", dev_link=True)
            active = self.current.resolve()
            before = contents(active)
            self.repo = original.parent / mode
            shutil.copytree(original, self.repo)
            self.git("init", "-q", "--template=")
            self.git("add", "global")
            self.git("commit", "-qm", "independent")
            cmd = [sys.executable, "-B", self.repo / "scripts/update.py",
                   "--home", self.home, "--status", "--json"]
            if mode == "development":
                cmd.extend(["--from-link", linked])
            for flags in ([], ["--check-revision", "HEAD"]):
                result = json.loads(subprocess.check_output(cmd + flags))
                self.assertEqual(result["checkout"], "independent")
                if flags:
                    self.assertEqual(result["revision_effect"], "isolated")
            for name in ("standards", "AGENTS.md", "templates/ADR.md"):
                candidate = self.repo / "global" / name
                saved = candidate.rename(self.repo / "saved")
                candidate.symlink_to(active / name)
                for flags in ([], ["--check-revision", "HEAD"]):
                    with self.subTest(mode=mode, path=name, flags=flags):
                        result = subprocess.run(cmd + flags, capture_output=True, text=True)
                        self.assertNotEqual(result.returncode, 0)
                        report = json.loads(result.stdout)
                        self.assertEqual(report["checkout"], "hold")
                        self.assertNotEqual(report.get("revision_effect"), "isolated")
                candidate.unlink()
                saved.rename(candidate)
            self.assertEqual(before, contents(active))

    def test_uninspectable_candidate_does_not_claim_isolation(self):
        self.install()
        tree = self.repo / "global/standards"
        original = Path.iterdir

        def incomplete(path):
            if path == tree:
                raise PermissionError("directory unavailable")
            return original(path)

        with patch.object(Path, "iterdir", incomplete):
            self.assertEqual(self.status()["checkout"], "hold")

    def test_candidate_root_must_be_a_real_directory(self):
        self.install()
        folder = self.source.parent
        saved = folder.rename(self.repo / "saved")
        folder.write_text("not a directory")
        self.assertEqual(self.status()["checkout"], "hold")
        folder.unlink()
        folder.symlink_to(saved)
        with self.assertRaisesRegex(ValueError, "indirect"):
            self.status()

    def test_physical_overlap_and_repeated_directories_hold(self):
        from inspection import isolated
        root = self.source.parent
        self.assertFalse(isolated(root, root / "standards"))
        # Simulate a directory reappearing on the same device without mounting anything.
        with patch.object(Path, "iterdir", return_value=iter([root])):
            self.assertFalse(isolated(root, self.home))

    def test_unreadable_or_shared_candidate_file_holds(self):
        self.install()
        with patch("inspection.os.access", return_value=False):
            self.assertEqual(self.status()["checkout"], "hold")
        os.link(self.source, self.home / "shared")
        self.assertEqual(self.status()["checkout"], "hold")

    def test_missing_selected_guide_fails_selection(self):
        self.install()
        self.guide.resolve().rename(self.home / "moved")
        result = self.status()
        self.assertEqual(result["verification"]["selection"], "failed")
        self.assertEqual(result["checkout"], "hold")

    def test_redirected_snapshot_or_guide_fails_selection(self):
        self.install()
        for path in (self.current.resolve(), self.guide.resolve()):
            with self.subTest(path=path.name):
                moved = path.rename(self.home / "redirect")
                path.symlink_to(moved)
                try:
                    result = self.status()
                    self.assertEqual(result["checkout"], "hold")
                    self.assertEqual(result["verification"]["selection"], "failed")
                finally:
                    path.unlink()
                    moved.rename(path)

    def test_unrelated_damage_does_not_hide_valid_selection(self):
        self.install()
        (self.current / "templates/ADR.md").write_text("damaged")
        result = self.status()
        self.assertEqual(result["checkout"], "hold")
        self.assertEqual(result["verification"]["files"], "failed")
        self.assertEqual(result["verification"]["selection"], "passed")

    def test_success_never_claims_agent_behaviour(self):
        applied = self.install()
        checks = applied["verification"]
        self.assertEqual(checks["files"], "passed")
        self.assertEqual(checks["selection"], "passed")
        self.assertEqual(checks["discovery"], "unconfirmed")
        self.assertEqual(checks["routing"], "accessible, selection unconfirmed")
        self.assertEqual(checks["behaviour"], "unobserved")
        self.assertFalse(checks["confirmed"])
        self.assertEqual(self.status(expected=applied["fingerprint"])["verification"], checks)
        self.assertEqual(self.status(expected="0" * 64)["verification"]["files"], "mismatch")

    def test_file_success_with_override_or_wrong_selection(self):
        plan = self.install()
        override = self.home / "AGENTS.override.md"
        override.write_text("keep")
        checks = self.status(expected=plan["fingerprint"])["verification"]
        self.assertEqual(checks["files"], "passed")
        self.assertEqual(checks["selection"], "passed")
        self.assertIn("override", checks["discovery"])
        self.assertEqual(override.read_text(), "keep")
        override.unlink()
        self.guide.unlink()
        self.guide.write_text("unmanaged")
        checks = self.status()["verification"]
        self.assertEqual(checks["selection"], "failed")
        self.assertEqual(self.guide.read_text(), "unmanaged")

    def test_damaged_installation_reports_incomplete_evidence(self):
        self.install()
        self.guide.resolve().write_text("damaged")
        report = self.status()
        self.assertEqual(report["verification"]["files"], "failed")
        self.assertFalse(report["verification"]["confirmed"])
        self.assertEqual(report["checkout"], "hold")

    def test_plain_report_and_mismatch_exit(self):
        path = str(self.repo / "scripts/install.py")
        args = [path, "--home", str(self.home)]
        with patch.object(sys, "argv", args), redirect_stdout(io.StringIO()) as output:
            runpy.run_path(path, run_name="__main__")
        token = output.getvalue().split("Preview ID ")[1].strip()
        with patch.object(sys, "argv", args + ["--apply", token]), redirect_stdout(io.StringIO()) as out:
            runpy.run_path(path, run_name="__main__")
        self.assertIn("confirmation pending", out.getvalue())
        args = [str(self.repo / "scripts/update.py"), "--home", str(self.home), "--status",
                "--expected-fingerprint", "0" * 64]
        with patch.object(sys, "argv", args), redirect_stdout(io.StringIO()):
            with self.assertRaises(SystemExit) as result:
                runpy.run_path(args[0], run_name="__main__")
        self.assertEqual(result.exception.code, 1)
        raw = os.readlink(self.current)
        self.current.unlink()
        os.symlink(raw + "/", self.current)
        with self.assertRaises(ValueError):
            self.status()

    def test_nested_checkout_cannot_claim_isolation(self):
        self.install()
        self.command("update", dev_link=True)
        active = self.source.parent
        self.repo = self.repo.parent / "other"
        shutil.copytree(active.parent, self.repo)
        child = self.repo
        self.repo = child.parent
        self.git("init", "-q", "--template=")
        self.git("add", "source/global", "other/global")
        self.git("commit", "-qm", "parent checkout")
        self.repo = child
        with self.assertRaises(ValueError):
            self.status(ref="HEAD", from_link=active)

    def test_linked_inspection_refuses_indirect_metadata(self):
        self.install()
        self.command("update", dev_link=True)
        meta = self.repo / "bundle.json"
        meta.symlink_to(meta.rename(self.repo / "moved"))
        self.assertEqual(self.status()["checkout"], "hold")

    def test_competing_user_files_survive_entry_collision(self):
        def collide(*args, **kwargs):
            self.guide.write_text("user instructions")
            (self.store / "unexpected").write_text("preserve")
            raise FileExistsError
        with patch("deploy.os.link", collide), self.assertRaises(FileExistsError):
            self.install()
        self.assertEqual((self.store / "unexpected").read_text(), "preserve")
        self.assertEqual(self.guide.read_text(), "user instructions")
