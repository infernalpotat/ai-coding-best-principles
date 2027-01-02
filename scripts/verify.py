"""Run this repository's local checks without deploying to an active home."""
import argparse
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from checks import check_coverage, check_sources
from policy import audit

ROOT = Path(__file__).resolve().parents[1]


def check_documents() -> None:
    """Validate the local requirements and deployment inventory."""
    check_sources(ROOT)
    print("Source checks passed", flush=True)
    requirements, scenarios = audit(ROOT)
    core_bytes = (ROOT / "global/AGENTS.md").stat().st_size
    print(f"Bundle and policy checks passed for {requirements} requirements, {scenarios} scenario anchors "
          f"and {core_bytes} entry bytes", flush=True)


def run_tests(measure: bool) -> None:
    """Optionally measure the test process using separately installed coverage.py."""
    python = [sys.executable, "-B", "-W", "error", "-m"]
    print("Running unit and integration tests", flush=True)
    tests = ["tests"]
    if not measure:
        subprocess.run(python + tests, cwd=ROOT, check=True)
        return
    with tempfile.TemporaryDirectory() as temp:
        report = Path(temp) / "report.json"
        env = {**os.environ, "COVERAGE_FILE": str(Path(temp) / ".coverage")}
        for args in (["run", "--branch", "--source=scripts", "-m", *tests],
                     ["report", "-m"], ["json", "-o", str(report)]):
            subprocess.run([*python, "coverage", *args], cwd=ROOT, env=env, check=True)
        check_coverage(json.loads(report.read_text())["files"])
        print("Critical modules meet 95% line and 90% branch coverage")


def main() -> int:
    """Exit nonzero on incomplete or failing checks."""
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--quick", action="store_true", help="Structural and source checks only")
    mode.add_argument("--full", action="store_true", help="Measure with coverage.py as well")
    args = parser.parse_args()
    try:
        check_documents()
        if args.quick:
            print("Tests excluded from --quick. For executable changes add fast tests or run Standard.")
        else:
            run_tests(args.full)
    except (ValueError, KeyError, OSError, SyntaxError, subprocess.CalledProcessError) as exc:
        print(f"Verification failed — {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
