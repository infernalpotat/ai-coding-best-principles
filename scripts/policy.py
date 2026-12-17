"""Trace authored decisions to their source guidance and review cases."""
import json
import re
from collections import defaultdict
from pathlib import Path

from bundle import parse_version, read_bundle, references, validate_markdown


def check_links(root: Path, doc: Path) -> str:
    text = doc.read_text(encoding="utf-8")
    validate_markdown(str(doc), text)
    for link in references(text):
        if link.startswith("https://"):
            continue
        path = (doc.parent / link).resolve()
        if not path.is_relative_to(root) or not path.is_file():
            raise ValueError(f"Bad local reference in {doc} to {link}")
    return text


def trace(root: Path, text: str) -> dict[str, Path]:
    """Resolve stable IDs to the detailed authority for each indexed section."""
    owners = {}
    counts = defaultdict(int)
    owner = None
    for line in text.splitlines():
        if line.startswith("## "):
            links = references(line)
            if len(links) != 1:
                raise ValueError("Expected a single rule owner in each heading")
            owner = (root / "docs" / links[0]).resolve()
        elif line.startswith("| ") and not line.startswith("| ID "):
            match = re.fullmatch(r"\| (([A-Z]+)-(\d{3})) \| .+ \|", line)
            if not match or not owner:
                raise ValueError("Missing owner or malformed requirement")
            key, section, number = match.groups()
            counts[section] += 1
            if key in owners or int(number) != counts[section]:
                raise ValueError(f"Duplicate or out-of-sequence ID {key}")
            owners[key] = owner
    if len(owners) < 103:
        raise ValueError("Incomplete requirements register")
    return owners


def audit(root: Path) -> tuple[int, int]:
    """Return register and scenario counts after structural checks."""
    parse_version((root / "VERSION").read_text().strip())
    read_bundle(root)
    for doc in [*root.glob("*.md"), *(root / "docs").rglob("*.md"),
                root / "LICENSE", *(root / "LICENSES").glob("*.md")]:
        check_links(root, doc)
    owners = trace(root, (root / "docs/REQUIREMENTS.md").read_text(encoding="utf-8"))
    for path in (root / "global/standards").rglob("*.md"):
        if path not in owners.values():
            raise ValueError(f"Unindexed guidance at {path}")
    guide = (root / "global/AGENTS.md").read_text(encoding="utf-8")
    cases = json.loads((root / "tests/scenarios/decisions.json").read_text())
    if not cases:
        raise ValueError("Expected behavioural scenarios")
    for case in cases:
        key = case["id"]
        if key not in owners or not case["situation"] or not case["expected"]:
            raise ValueError(f"Missing requirement or incomplete scenario {key}")
        guidance = guide + "\n" + owners[key].read_text(encoding="utf-8")
        if not case["evidence"] or case["evidence"].casefold() not in guidance.casefold():
            raise ValueError(f"Recheck policy evidence for {key}")
    return len(owners), len(cases)
