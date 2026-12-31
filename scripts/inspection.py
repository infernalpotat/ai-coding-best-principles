"""Read-only installation and checkout evidence. Call under the home lock."""
import os
import subprocess
from pathlib import Path

from bundle import contents, digest, read_bundle
from preview import SNAPSHOT, STORE, retained, validate_entry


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


def inspect_home(home: Path, root: Path, ref: str = "") -> dict:
    root = root.resolve()
    source = root / "global"
    store = home / STORE
    if store.is_symlink() or not store.is_dir() or store.stat().st_uid != os.geteuid():
        raise ValueError("Cannot establish managed store")
    current = store / "current"
    target = current.readlink()
    validate_entry(home, target if target.is_absolute() else source, "rollback")
    active = store / target
    if target.is_absolute():
        if active.resolve() != active:
            raise ValueError("Indirect development link. Hold checkout changes")
        files = read_bundle(active.parent)
        mode = "development"
    else:
        match = SNAPSHOT.fullmatch(target.name)
        if retained(store, match[1]) != target:
            raise ValueError("Unexpected snapshot")
        files = contents(active)
        mode = "snapshot"
    live = active == source
    if not live and (source.resolve() != source or active.is_relative_to(root)
                     or root.is_relative_to(active)):
        raise ValueError("Overlapping or indirect paths. Hold checkout changes")
    if any((active / name).stat().st_nlink != 1 for name in files):
        raise ValueError("Shared files. Hold checkout changes")
    result = dict(mode=mode, target=str(target), fingerprint=digest(files),
                  checkout="live" if live else "independent")
    if ref:
        commit = git(root, "rev-parse", "--verify", "--end-of-options", ref + "^{commit}").decode().strip()
        result["revision"] = commit
        result["revision_effect"] = ("isolated" if not live else
                                     "equivalent" if equivalent(root, files, commit) else "hold")
    return result
