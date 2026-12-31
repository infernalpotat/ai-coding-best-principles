"""Atomic pointer changes in a caller-owned Linux Codex home."""
import argparse
import fcntl
import json
import os
from contextlib import contextmanager
from pathlib import Path
from tempfile import TemporaryDirectory

from bundle import contents, digest, read_bundle
from preview import ENTRY, STORE, describe, identity, summary, validate_entry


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


def stage(store: Path, plan: dict, files: dict[str, bytes]) -> Path:
    """Write a new snapshot only when the approved bytes and effect match."""
    target = Path(plan["proposed"]["target"])
    if digest(files) != plan["fingerprint"]:
        raise ValueError("Source changed during preparation")
    with TemporaryDirectory(dir=store) as tmp:
        folder = Path(tmp) / "payload"
        for name, data in files.items():
            path = folder / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        if contents(folder) != files or list(store.glob(plan["version"] + "--*")):
            raise ValueError("Incomplete staged copy or conflicting version")
        folder.rename(store / target)
    return target


def activate(store: Path, target: Path, check) -> list[int]:
    """Replace one pointer and retain the identity of the link we created."""
    with TemporaryDirectory(dir=store) as tmp:
        pointer = Path(tmp) / "next"
        pointer.symlink_to(target)
        owned = identity(pointer)
        check()
        os.replace(pointer, store / "current")
        return owned


def bootstrap(home: Path, plan: dict, files: dict, check) -> list[int]:
    with TemporaryDirectory(dir=home) as tmp:
        staged = Path(tmp) / STORE
        staged.mkdir(mode=0o700)
        target = stage(staged, plan, files)
        owned = activate(staged, target, check)
        dest = home / STORE
        check()
        staged.rename(dest)
        try:
            (home / "AGENTS.md").symlink_to(ENTRY)
        except OSError:
            dest.rename(staged)
            raise
        return owned


def verify_switch(home: Path, root: Path, plan: dict, owned: list[int]) -> None:
    validate_entry(home, root / "global", "rollback")
    current = home / STORE / "current"
    target = Path(plan["proposed"]["target"])
    if identity(current) != owned or current.readlink() != target:
        raise ValueError("Selection changed unexpectedly. Inspect installation")
    if digest(contents(current.parent / target)) != plan["fingerprint"]:
        raise ValueError("Active content changed. Inspect installation")


def run(action: str, home: Path, root: Path, *, apply: str | None = None,
        version: str = "", dev_link: bool = False, recovery_version: str = "",
        from_link: Path | None = None) -> dict:
    """Recompute the entire preview while locked, including just before switching."""
    root = root.resolve()
    store = home / STORE

    def preview():
        return describe(action, home, root, version=version, dev_link=dev_link,
                        recovery_version=recovery_version, from_link=from_link)

    with locked_home(home, root / "global"):
        plan = preview()
        if apply is None:
            return plan
        if apply != plan["preview_id"]:
            raise ValueError("Preview mismatch. Preview again and renew approval")
        copying = plan["effect"] == "copy and select snapshot"

        def recheck():
            fresh = preview()
            expected = {**plan}
            if copying:
                expected["effect"] = "select retained snapshot"
            if any(fresh[k] != value for k, value in expected.items() if k != "preview_id"):
                raise ValueError("Conditions changed. Preview again and renew approval")

        if action == "install":
            owned = bootstrap(home, plan, read_bundle(root), recheck)
        else:
            target = Path(plan["proposed"]["target"])
            if copying:
                stage(store, plan, read_bundle(root))
            owned = activate(store, target, recheck)
        verify_switch(home, root, plan, owned)
        return plan


def main(action: str) -> None:
    """Parse an explicit destination. Do not infer live deployment permission."""
    parser = argparse.ArgumentParser(
        description=f"{action.capitalize()} the standards bundle", allow_abbrev=False
    )
    parser.add_argument("--home", type=Path, required=True, help="Absolute existing Codex home")
    parser.add_argument("--apply", metavar="PREVIEW_ID", nargs="?", const="",
                        help="Pass the separately approved preview ID")
    parser.add_argument("--json", action="store_true", help="Print the complete operation as JSON")
    if action != "install":
        parser.add_argument("--from-link", type=Path, help="Confirm an existing absolute global path")
    if action == "rollback":
        parser.add_argument("--version", required=True, help="Retained major.minor.patch")
    if action == "update":
        parser.add_argument("--recovery-version", help="Select independent retained recovery")
        parser.add_argument("--dev-link", action="store_true", help="Expose all live source edits")
    args = vars(parser.parse_args())
    if args["apply"] == "":
        parser.error("Run without --apply first. Review the preview, then pass --apply PREVIEW_ID")
    structured = args.pop("json")
    try:
        message = run(action, root=Path(__file__).resolve().parents[1], **args)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    outcome = "Applied" if args["apply"] else "Preview"
    print(json.dumps(dict(message, outcome=outcome)) if structured else outcome + "\\n" + summary(message))
