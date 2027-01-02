"""Exercise actual quick checks and inspect isolated child-process contracts."""
import io
import json
import runpy
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from checks import check_sources
import verify


class VerificationTests(unittest.TestCase):
    def test_quick_entry_point(self):
        script = str(ROOT / "scripts/verify.py")
        output = io.StringIO()
        with patch.object(sys, "argv", [script, "--quick"]), redirect_stdout(output):
            with self.assertRaises(SystemExit) as result:
                runpy.run_path(script, run_name="__main__")
        self.assertEqual(result.exception.code, 0)
        self.assertIn("requirements", output.getvalue())
        self.assertIn("Tests excluded", output.getvalue())

    def test_summary_names_skipped_checks_even_when_the_suite_succeeds(self):
        from tests.__main__ import run_suite

        class Fixture(unittest.TestCase):
            def test_success(self):
                pass

            @unittest.skip("synthetic exclusion")
            def test_pending(self):
                self.fail("skipped")

        suite = unittest.defaultTestLoader.loadTestsFromTestCase(Fixture)
        with redirect_stderr(io.StringIO()) as error:
            self.assertEqual(run_suite(suite), 0)
        self.assertIn("test_pending", error.getvalue())
        self.assertIn("review", error.getvalue().lower())

    def test_empty_suite_cannot_pass(self):
        from tests.__main__ import run_suite
        with redirect_stderr(io.StringIO()):
            self.assertNotEqual(run_suite(unittest.TestSuite()), 0)

    def test_missing_critical_modules_fail_full_verification(self):
        def produce_empty_report(cmd, **kwargs):
            if "json" in cmd:
                Path(cmd[-1]).write_text(json.dumps({"files": {}}))

        with patch.object(sys, "argv", ["verify", "--full"]), redirect_stderr(io.StringIO()):
            with patch.object(subprocess, "run", side_effect=produce_empty_report):
                with redirect_stdout(io.StringIO()):
                    self.assertEqual(verify.main(), 1)

    def test_standard_mode_propagates_failed_test_status(self):
        with patch.object(sys, "argv", ["verify"]), redirect_stderr(io.StringIO()):
            with patch.object(subprocess, "run", side_effect=subprocess.CalledProcessError(1, "tests")):
                with redirect_stdout(io.StringIO()):
                    self.assertEqual(verify.main(), 1)

    def test_repository_link_is_not_followed(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "VERSION").touch()
            (root / "bundle.json").touch()
            (root / "unsafe.md").symlink_to("elsewhere")
            with self.assertRaises(ValueError):
                check_sources(root)
