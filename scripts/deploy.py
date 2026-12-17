"""Atomic pointer changes in a caller-owned Linux Codex home."""
import argparse
import fcntl
import os
import re
from contextlib import contextmanager
from pathlib import Path
from tempfile import TemporaryDirectory

from bundle import VERSION_PATTERN, contents, digest, parse_version, read_bundle

STORE = ".engineering-standards"
ENTRY = Path(STORE) / "current/AGENTS.md"
SNAPSHOT = re.compile(f"({VERSION_PATTERN})--([0-9a-f]{{64}})")


@contextmanager
def locked_home(home: Path, source: Path):
    """Reject indirect targets and exclude concurrent changes by our own tools."""
    if not home.is_absolute() or home.resolve() != home or not home.is_dir():
        raise ValueError("Specify an existing absolute home without symlink components")
    if home.is_relative_to(source) or home.stat().st_uid != os.geteuid():
        raise ValueError("Use an owned home outside the source bundle")
    fd = os.open(home, os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield
    finally:
        os.close(fd)


def validate_entry(home: Path, source: Path, action: str) -> str | None:
    """Check ownership markers and return the current snapshot version, if any."""
    guide, store = home / "AGENTS.md", home / STORE
    if os.path.lexists(home / "AGENTS.override.md"):
        raise ValueError("An override could shadow the managed guide")
    if action == "install":
        if any(os.path.lexists(path) for path in (guide, store)):
            raise ValueError("Existing entry or store, refusing to replace it")
        return None
    if not guide.is_symlink() or guide.readlink() != ENTRY:
        raise ValueError("Missing or unmanaged AGENTS.md")
    if store.is_symlink() or not store.is_dir() or store.stat().st_uid != os.geteuid():
        raise ValueError("Unexpected deployment store")
    current = store / "current"
    if not current.is_symlink():
        raise ValueError("No managed active pointer")
    target = current.readlink()
    if target == source:
        return None  # Explicit development link, possibly no longer available.
    match = SNAPSHOT.fullmatch(str(target))
    if not match:
        raise ValueError("Unexpected current target")
    # A verified rollback must remain possible when an active snapshot is damaged.
    if action == "update" and retained(store, match[1]) != target:
        raise ValueError("Active snapshot pointer does not match its contents")
    return match[1]


def retained(store: Path, version: str) -> Path:
    """Resolve a unique previously stored snapshot without trusting path input."""
    parse_version(version)
    candidates = list(store.glob(version + "--*"))
    if len(candidates) != 1:
        raise ValueError("Expected exactly one retained copy of that version")
    path = candidates[0]
    match = SNAPSHOT.fullmatch(path.name)
    if not match or digest(contents(path)) != match[2]:
        raise ValueError("Retained snapshot failed integrity check")
    return Path(path.name)


def stage(store: Path, version: str, files: dict[str, bytes], apply: bool) -> Path:
    """Never replace an existing version with a different payload."""
    target = Path(f"{version}--{digest(files)}")
    if list(store.glob(version + "--*")):
        if retained(store, version) != target:
            raise ValueError("Version already used for different content")
    elif apply:
        with TemporaryDirectory(dir=store) as tmp:
            folder = Path(tmp) / "payload"
            for name, data in files.items():
                path = folder / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
            if contents(folder) != files:
                raise ValueError("Incomplete staged copy")
            folder.rename(store / target)
    return target


def activate(store: Path, target: Path) -> None:
    """Switch one symlink after validation, keeping the old version available."""
    with TemporaryDirectory(dir=store) as tmp:
        pointer = Path(tmp) / "next"
        pointer.symlink_to(target)
        os.replace(pointer, store / "current")


def bootstrap(home: Path, version: str, files: dict[str, bytes]) -> None:
    """Prepare a complete private store before creating the non-overwriting entry."""
    with TemporaryDirectory(dir=home) as tmp:
        staged = Path(tmp) / STORE
        staged.mkdir(mode=0o700)
        activate(staged, stage(staged, version, files, True))
        dest = home / STORE
        staged.rename(dest)
        try:
            (home / "AGENTS.md").symlink_to(ENTRY)
        except OSError:
            dest.rename(staged)
            raise


def run(action: str, home: Path, root: Path, *, apply: bool = False,
        version: str = "", dev_link: bool = False) -> str:
    """Preview by default. Only a requested, valid operation can change the home."""
    if action not in {"install", "update", "rollback"} or (dev_link and action != "update"):
        raise ValueError("Invalid deployment mode")
    source = root.resolve() / "global"
    store = home / STORE
    with locked_home(home, source):
        current = validate_entry(home, source, action)
        if action == "rollback":
            target = retained(store, version)
        else:
            version = (root / "VERSION").read_text().strip()
            parsed = parse_version(version)
            files = read_bundle(root)
            if action == "install":
                if apply:
                    bootstrap(home, version, files)
                return f"install {version} in {home}"
            if dev_link:
                target = source
            else:
                if current and parsed <= parse_version(current):
                    raise ValueError("Update requires a newer version. Use rollback for retained copies")
                target = stage(store, version, files, apply)
        if apply:
            activate(store, target)
        return f"{action} {home} -> {target}"


def main(action: str) -> None:
    """Parse an explicit destination. Do not infer live deployment permission."""
    parser = argparse.ArgumentParser(
        description=f"{action.capitalize()} the standards bundle", allow_abbrev=False
    )
    parser.add_argument("--home", type=Path, required=True, help="Absolute existing Codex home")
    parser.add_argument("--apply", action="store_true", help="Write after separate authorisation")
    if action == "rollback":
        parser.add_argument("--version", required=True, help="Retained major.minor.patch")
    if action == "update":
        parser.add_argument("--dev-link", action="store_true", help="Expose all live source edits")
    args = vars(parser.parse_args())
    try:
        message = run(action, root=Path(__file__).resolve().parents[1], **args)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print("Applied" if args["apply"] else "Preview", message)
