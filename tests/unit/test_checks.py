"""Check failure reporting and critical thresholds independently of the CLI."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

from checks import check_coverage, check_secrets


class CheckTests(unittest.TestCase):
    def test_detects_test_marker_without_reproducing_match(self):
        fake = "-----BEGIN " + "PRIVATE KEY-----"
        with self.assertRaises(ValueError) as raised:
            check_secrets("example", fake)
        self.assertNotIn(fake, str(raised.exception))
        self.assertIn("example", str(raised.exception))

    def test_no_warning_on_placeholder(self):
        check_secrets("example", 'API_KEY=""')

    def test_rejects_unexpected_empty_or_inconsistent_critical_counts(self):
        valid = {"num_statements": 10, "covered_lines": 10,
                 "num_branches": 2, "covered_branches": 2}
        entries = {f"scripts/{name}.py": {"summary": valid}
                   for name in ("bundle", "preview", "inspection", "recovery", "deploy", "install", "update", "rollback")}
        for counts in ({"num_branches": 0, "covered_branches": 0},
                       {"num_statements": 0, "covered_lines": 0},
                       {"covered_lines": 11}, {"covered_branches": 3},
                       {"num_branches": None}, {"covered_lines": 9.9}):
            with self.subTest(counts=counts):
                entries["scripts/deploy.py"] = {"summary": {**valid, **counts}}
                with self.assertRaisesRegex(ValueError, "deploy.py"):
                    check_coverage(entries)

    def test_disallow_missing_coverage_or_individual_shortfall(self):
        with self.assertRaises(ValueError):
            check_coverage({})
        summary = {"num_statements": 100, "covered_lines": 95,
                   "num_branches": 10, "covered_branches": 9}
        entries = {f"scripts/{name}.py": {"summary": summary}
                   for name in ("bundle", "preview", "inspection", "recovery", "deploy", "install", "update", "rollback")}
        check_coverage(entries)
        for metric in ("covered_lines", "covered_branches"):
            entries["scripts/deploy.py"] = {"summary": {**summary, metric: summary[metric] - 1}}
            with self.assertRaises(ValueError):
                check_coverage(entries)
