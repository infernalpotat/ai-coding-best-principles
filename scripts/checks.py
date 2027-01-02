"""Local repository checks and optional coverage gates."""
import re
from pathlib import Path

CRITICAL = ("bundle", "preview", "inspection", "recovery", "deploy", "install", "update", "rollback")
SENSITIVE = re.compile(
    r"-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY-----"
    r"|(?:gh[pousr]_|github_pat_)[A-Za-z0-9_]{30,}"
    r"|(?:AKIA|ASIA)[A-Z0-9]{16}"
    r"""|(?i:\b(?:password|secret|api_key|access_token)\s*[:=]\s*['"][^'"\n]{16,}['"])"""
)


def check_secrets(name: str, content: str) -> None:
    """Stop on common credential markers without echoing any matched content."""
    if SENSITIVE.search(content):
        raise ValueError(f"Possible credential in {name}. Review privately before publishing")


def check_sources(root: Path) -> None:
    """Check owned source and documentation paths, excluding unrelated home data."""
    paths = [*root.glob("*.md"), root / "bundle.json", root / "VERSION", root / "LICENSE"]
    for folder in ("scripts", "global", "docs", "tests", "LICENSES"):
        paths.extend((root / folder).rglob("*"))
    for path in paths:
        if path.is_symlink():
            raise ValueError(f"Unexpected repository link {path}")
        if path.is_file() and path.suffix in {".md", ".json", ".py", ".txt", ""}:
            data = path.read_text(encoding="utf-8")
            check_secrets(str(path.relative_to(root)), data)
            if path.suffix == ".py":
                compile(data, str(path), "exec")


def check_coverage(entries: dict) -> None:
    """Validate each critical module independently, without rounding up."""
    for module in CRITICAL:
        name = f"scripts/{module}.py"
        if name not in entries:
            raise ValueError(f"Missing coverage for {name}")
        summary = entries[name]["summary"]
        # Each current critical module has executable statements and branches.
        for metric, denominator, minimum in (("lines", "num_statements", 95),
                                             ("branches", "num_branches", 90)):
            total = summary.get(denominator)
            covered = summary.get(f"covered_{metric}")
            if (type(total) is not int or type(covered) is not int
                    or total <= 0 or not 0 <= covered <= total):
                raise ValueError(f"Invalid or empty coverage for {name} ({metric})")
            if 100 * covered < minimum * total:
                raise ValueError(f"Critical coverage below {minimum}% in {name} ({metric})")
