"""Run the existing test discovery with concise, identifiable skip reporting."""
import sys
import unittest


def run_suite(suite: unittest.TestSuite) -> int:
    result = unittest.TextTestRunner().run(suite)
    for test, _ in result.skipped:
        print(f"Skipped check requires review — {test.id()}", file=sys.stderr)
    if not result.testsRun:
        print("No tests ran. Check test discovery.", file=sys.stderr)
        return 1
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    sys.exit(run_suite(unittest.defaultTestLoader.discover("tests")))
