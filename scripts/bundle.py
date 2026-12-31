"""Bundled paths and content validation for installation and verification."""
import errno
import hashlib
import json
import os
import re
from pathlib import Path

CORE_LIMIT = 32 * 1024
VERSION_PATTERN = r"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)"
GATES = ("Decision and approval boundaries", "Separate decisions", "Definition of Done",
         "Always ask before knowingly introducing or expanding technical debt",
         "| Planning and scope |", "| Design |", "| Structure |", "| Compatibility |",
         "| Dependencies and systems |", "| Quality |", "| Git |",
         "| Privacy and security |", "| Governance |",
         "explicit per-push approval", "Never grant or expand your own permissions",
         "Publication needs separate approval", "separate authority for destructive operations")


def parse_version(value: str) -> tuple[int, ...]:
    """Accept plain major.minor.patch versions for the Linux snapshot store."""
    if not re.fullmatch(VERSION_PATTERN, value):
        raise ValueError("Expected a numeric major.minor.patch version")
    return tuple(map(int, value.split(".")))


def contents(folder: Path) -> dict[str, bytes]:
    """Read a Markdown-only directory without following unapproved links."""
    if folder.is_symlink() or not folder.is_dir():
        raise ValueError(f"Expected a real bundle directory at {folder}")
    files = {}
    for path in sorted(folder.rglob("*")):
        if path.is_symlink():
            raise ValueError(f"Unexpected link in payload at {path}")
        if path.is_dir():
            continue
        name = path.relative_to(folder).as_posix()
        if not path.is_file() or not re.fullmatch(r"[\w/-]+\.md", name):
            raise ValueError(f"Unexpected asset {name}")
        files[name] = path.read_bytes()
    return files


def digest(files: dict[str, bytes]) -> str:
    """Fingerprint paths and bytes, including the guide, in a fixed order."""
    result = hashlib.sha256()
    for name, data in sorted(files.items()):
        result.update(name.encode() + b"\0" + hashlib.sha256(data).digest())
    return result.hexdigest()


def validate_markdown(name: str, text: str) -> None:
    """Check basic Markdown invariants without interpreting external content."""
    if not text.startswith("# ") or text.count("```") % 2:
        raise ValueError(f"Missing title or unclosed fence in {name}")
    if any(line != line.rstrip() for line in text.splitlines()):
        raise ValueError(f"Trailing whitespace in {name}")
    width = None
    for line in text.splitlines():
        if not line.startswith("|"):
            width = None
            continue
        if not line.endswith("|") or (width is not None and line.count("|") != width):
            raise ValueError(f"Incomplete table row in {name}")
        width = line.count("|")
    if name.startswith("standards/") and (
        "## Related guidance" not in text or "../../AGENTS.md" not in references(text)
    ):
        raise ValueError(f"Missing related guidance or approval link in {name}")


def references(text: str) -> list[str]:
    """Extract the inline, whole-file link syntax used by this repository."""
    return re.findall(r"\]\(([^)]+)\)", text)


def activation_valid(files: dict[str, bytes]) -> bool:
    """Independent minimum guide and routing contract, without any external probes."""
    guide = files.get("AGENTS.md", b"")
    route = "standards/workflow/planning.md"
    return (guide.startswith(b"# ") and len(guide) <= CORE_LIMIT and bool(files.get(route))
            and route in references(guide.decode()))


def routes_resolve(folder: Path, files: dict[str, bytes]) -> bool:
    """Open local guide links literally. Normalising away missing directories can hide defects."""
    for route in set(references(files["AGENTS.md"].decode())):
        if route.startswith("https://"):
            continue
        path = folder
        for part in Path(route).parts:
            if (part == ".." and path == folder) or Path(part).is_absolute():
                raise ValueError("Guide route leaves the bundle")
            path = path.parent if part == ".." else path / part
        expected = files.get(path.relative_to(folder).as_posix())
        if expected is None:
            raise ValueError("Guide references an unknown file")
        try:
            if (folder / route).read_bytes() != expected:
                raise ValueError("Route changed during verification")
        except OSError as error:
            if error.errno == errno.ENAMETOOLONG:
                limit = os.pathconf(folder, "PC_PATH_MAX")
                if limit > 0 and len(os.fsencode(folder / route)) >= limit:
                    return False
                raise
            if error.errno != errno.ENOENT:
                raise
            return False
    return True


def metadata(root: Path) -> None:
    for path in (root / "VERSION", root / "bundle.json"):
        if path.is_symlink() or not path.is_file():
            raise ValueError("Expected regular source metadata")


def read_bundle(root: Path) -> dict[str, bytes]:
    """Check source inventory, routing, links and consent gates before copying."""
    folder = root / "global"
    files = contents(folder)
    expected = json.loads((root / "bundle.json").read_text(encoding="utf-8"))
    if sorted(files) != expected or "AGENTS.md" not in files:
        raise ValueError("Missing or unexpected payload paths. Check bundle.json")
    if len(files["AGENTS.md"]) > CORE_LIMIT:
        raise ValueError("Entry guide exceeds default instruction budget")
    if not activation_valid(files):
        raise ValueError("Missing required planning route")
    guide = files["AGENTS.md"].decode()
    classes = re.findall(r"^\| \*\*([A-Za-z]+)\*\* \|", guide, flags=re.MULTILINE)
    if classes != ["Mandatory", "Default", "Recommended"]:
        raise ValueError("Check the rule classifications in AGENTS.md")
    for gate in GATES:
        if gate.casefold() not in guide.casefold():
            raise ValueError(f"Missing central gate {gate}")
    routes = set(references(guide))
    for name, data in files.items():
        text = data.decode()
        validate_markdown(name, text)
        if name.startswith("standards/") and name not in routes:
            raise ValueError(f"Missing task route to {name}")
        for target in references(text):
            if target.startswith("https://"):
                continue
            dest = (folder / name).parent / target
            key = dest.resolve().relative_to(folder.resolve()).as_posix()
            if key not in files:
                raise ValueError(f"Missing {target} referenced by {name}")
    return files
