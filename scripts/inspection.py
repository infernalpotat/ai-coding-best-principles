"""Read-only installation and checkout evidence. Call under the home lock."""
import os
import stat
import subprocess
from pathlib import Path

from bundle import contents, digest, metadata, read_bundle, routes_resolve
from preview import ENTRY, SNAPSHOT, STORE, retained


def git(root: Path, *args: str) -> bytes:
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_NO_LAZY_FETCH="1", GIT_OPTIONAL_LOCKS="0", GIT_NO_REPLACE_OBJECTS="1")
    command = ["git", "-C", str(root), "--no-replace-objects", *args]
    result = subprocess.run(command, capture_output=True, env=env)
    if result.returncode:
        raise ValueError("Cannot verify revision. Hold checkout changes")
    return result.stdout


def equivalent(root: Path, files: dict, commit: str) -> bool:
    """Compare Git bytes and executable modes without filters or an index refresh."""
    tree = git(root, "ls-tree", "-rz", commit, "--", "global")
    paths = set()
    for entry in tree.split(b"\0")[:-1]:
        header, name = entry.split(b"\t", 1)
        mode, kind, oid = header.decode().split()
        path = name.decode().removeprefix("global/")
        if kind != "blob" or path not in files:
            return False
        executable = (root / "global" / path).stat().st_mode & 0o100
        if mode != ("100755" if executable else "100644") or git(root, "cat-file", "blob", oid) != files[path]:
            return False
        paths.add(path)
    if paths != files.keys():
        return False
    git(root, "diff-index", "--cached", "--quiet", "--no-ext-diff", commit, "--", "global")
    return True


def evidence(files: str = "passed", selected: bool = True, shadowed: bool = False,
             accessible: bool = True) -> dict:
    """Local checks cannot observe the instructions actually used by a session."""
    return dict(files=files, selection="passed" if selected else "failed",
                discovery="override present" if shadowed else "unconfirmed",
                routing="accessible, selection unconfirmed" if accessible else "unconfirmed",
                behaviour="unobserved", confirmed=False)


def payload_locations(folder: Path) -> set[tuple[int, int]]:
    """Inspect metadata without following links or silently skipping unreadable subtrees."""
    if not stat.S_ISDIR(folder.lstat().st_mode):
        raise ValueError("Missing payload directory")
    pending = [folder]
    locations = set()
    while pending:
        path = pending.pop()
        info = path.lstat()
        key = (info.st_dev, info.st_ino)
        if key in locations:
            raise ValueError("Repeated physical path in payload")
        locations.add(key)
        if stat.S_ISDIR(info.st_mode):
            pending.extend(path.iterdir())
        elif not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or not os.access(path, os.R_OK):
            raise ValueError("Indirect or shared payload file")
    return locations


def isolated(source: Path, active: Path) -> bool:
    """Both entire trees must be inspectable and physically disjoint."""
    try:
        return payload_locations(source).isdisjoint(payload_locations(active))
    except (OSError, ValueError):
        return False


def selected_guide(entry: Path, active: Path) -> bool:
    """Verify the actual target separately from the integrity of other files."""
    guide = active / "AGENTS.md"
    try:
        return (entry.is_symlink() and os.readlink(entry) == str(ENTRY)
                and stat.S_ISDIR(active.lstat().st_mode)
                and stat.S_ISREG(guide.lstat().st_mode) and entry.samefile(guide))
    except OSError:
        return False


def inspect_home(home: Path, root: Path, ref: str = "", expected: str = "",
                 from_link: Path | None = None) -> dict:
    root = root.resolve()
    source = root / "global"
    store = home / STORE
    if store.is_symlink() or not store.is_dir() or store.stat().st_uid != os.geteuid():
        raise ValueError("Cannot establish managed store")
    current = store / "current"
    target = current.readlink()
    if os.readlink(current) != str(target):
        raise ValueError("Noncanonical active link")
    active = store / target
    match = SNAPSHOT.fullmatch(str(target))
    if not match and (not target.is_absolute() or target.name != "global"
                      or target != (from_link or source) or active.resolve() != active):
        raise ValueError("Confirm the active checkout with --from-link before inspection")
    mode = "snapshot" if match else "development"
    entry = home / "AGENTS.md"
    selected = selected_guide(entry, active)
    shadowed = os.path.lexists(home / "AGENTS.override.md")
    try:
        if match:
            if retained(store, match[1]) != target:
                raise ValueError("Unexpected snapshot")
            files = contents(active)
        else:
            metadata(active.parent)
            files = read_bundle(active.parent)
        accessible = routes_resolve(current, files)
    except (ValueError, OSError):
        return dict(mode=mode, target=str(target), checkout="hold",
                    verification=evidence("failed", selected, shadowed, False))
    selected = selected and entry.read_bytes() == files["AGENTS.md"]
    actual = digest(files)
    integrity = "passed" if expected == actual else "mismatch" if expected else "approval comparison pending"
    checks = evidence(integrity, selected, shadowed, accessible)
    live = active == source
    if not live and (source.resolve() != source or active.is_relative_to(root)
                     or root.is_relative_to(active)):
        raise ValueError("Overlapping or indirect paths. Hold checkout changes")
    if any((active / name).stat().st_nlink != 1 for name in files):
        raise ValueError("Shared files. Hold checkout changes")
    result = dict(mode=mode, target=str(target), fingerprint=actual, verification=checks,
                  checkout="live" if live else "independent")
    if (not selected or shadowed or not accessible or integrity == "mismatch"
            or (not live and not isolated(source, active))):
        result["checkout"] = "hold"
    elif ref:
        if git(root, "rev-parse", "--show-toplevel") != os.fsencode(root) + b"\n":
            raise ValueError("Nested source. Inspect the actual Git worktree before switching")
        commit = git(root, "rev-parse", "--verify", "--end-of-options", ref + "^{commit}").decode().strip()
        result["revision"] = commit
        result["revision_effect"] = ("isolated" if not live else
                                     "equivalent" if equivalent(root, files, commit) else "hold")
    return result
