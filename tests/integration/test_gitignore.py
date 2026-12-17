"""Check project exclusions against Git in a disposable repository."""
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GIT = shutil.which("git")


class IgnoreTests(unittest.TestCase):
    @unittest.skipUnless(GIT, "Git required for ignore pattern checks")
    def test_release_outputs_only_under_root_dist(self):
        outputs = ["dist/0.1.0/SHA256SUMS", "dist/release.tar.gz"]
        visible = ["src/dist/module.py", "docs/distribution.md", "fixtures/release.tar.gz",
                   "bundle.json"]
        with tempfile.TemporaryDirectory() as temp:
            env = {"HOME": temp, "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull}
            subprocess.run([GIT, "init", "--quiet", "--template="], cwd=temp, env=env, check=True)
            shutil.copyfile(ROOT / ".gitignore", Path(temp) / ".gitignore")
            result = subprocess.run([GIT, "check-ignore", "--", *outputs, *visible],
                                    cwd=temp, env=env, capture_output=True, text=True)
            self.assertIn(result.returncode, (0, 1), result.stderr)
            self.assertEqual(result.stdout.splitlines(), outputs)
