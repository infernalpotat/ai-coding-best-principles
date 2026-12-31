"""Atomic pointer changes in a caller-owned Linux Codex home."""
import argparse
import fcntl
import json
import os
import re
from contextlib import contextmanager
from pathlib import Path
from tempfile import TemporaryDirectory

from bundle import contents, digest, read_bundle, routes_resolve
from preview import ENTRY, STORE, describe, identity, summary
from recovery import finish
from inspection import evidence, inspect_home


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
        if not routes_resolve(folder, files):
            raise ValueError("Invalid staged route. Inspect source paths")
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


def bootstrap(home: Path, plan: dict, files: dict, check) -> tuple[list[int], dict]:
    with TemporaryDirectory(dir=home) as tmp:
        staged = Path(tmp) / STORE
        staged.mkdir(mode=0o700)
        target = stage(staged, plan, files)
        owned = activate(staged, target, check)
        dest = home / STORE
        entry = Path(tmp) / "entry"
        entry.symlink_to(ENTRY)
        created = dict(entry=identity(entry), store=identity(staged))
        check()
        staged.rename(dest)
        try:
            os.link(entry, home / "AGENTS.md", follow_symlinks=False)
        except OSError:
            # Reclaim only an unchanged private tree. Preserve any newly introduced files.
            payload = dest / target
            paths = {payload / name for name in files}
            expected_paths = paths | {parent for path in paths for parent in path.parents}
            if (identity(dest) == created["store"] and identity(dest / "current") == owned
                    and set(dest.iterdir()) == {dest / "current", payload}
                    and contents(payload) == files and set(payload.rglob("*")) <= expected_paths):
                dest.rename(staged)
            raise
        return owned, created


def run(action: str, home: Path, root: Path, *, apply: str | None = None,
        version: str = "", dev_link: bool = False, recovery_version: str = "",
        from_link: Path | None = None, fallback: str = "",
        approve_recovery: bool = False) -> dict:
    """Recompute the entire preview while locked, including just before switching."""
    root = root.resolve()
    store = home / STORE

    def preview():
        return describe(action, home, root, version=version, dev_link=dev_link,
                        recovery_version=recovery_version, from_link=from_link, fallback=fallback)

    with locked_home(home, root / "global"):
        plan = preview()
        if approve_recovery != bool(fallback and apply):
            raise ValueError("Use --approve-recovery only with a separately approved fallback on apply")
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
            owned, expected = bootstrap(home, plan, read_bundle(root), recheck)
        else:
            expected = plan["prior"]
            target = Path(plan["proposed"]["target"])
            if copying:
                stage(store, plan, read_bundle(root))
            owned = activate(store, target, recheck)
        finish(home, plan, expected, owned, activate, approve_recovery)
        return dict(plan, verification=evidence())


def main(action: str) -> None:
    """Parse an explicit destination. Do not infer live deployment permission."""
    parser = argparse.ArgumentParser(
        description=f"{action.capitalize()} the standards bundle", allow_abbrev=False
    )
    parser.add_argument("--home", type=Path, required=True, help="Absolute existing Codex home")
    parser.add_argument("--apply", metavar="PREVIEW_ID", nargs="?", const="",
                        help="Pass the separately approved preview ID")
    parser.add_argument("--json", action="store_true", help="Print the complete operation as JSON")
    parser.add_argument("--fallback", default="", help="Preview one recovery version or deactivate")
    parser.add_argument("--approve-recovery", action="store_true", help="Confirm separate approval")
    if action != "install":
        parser.add_argument("--from-link", type=Path, help="Confirm an existing absolute global path")
    if action == "rollback":
        parser.add_argument("--version", required=True, help="Retained major.minor.patch")
    if action == "update":
        parser.add_argument("--status", action="store_true", help="Read installation and checkout state")
        parser.add_argument("--expected-fingerprint", help="Check against a reviewed content SHA-256")
        parser.add_argument("--check-revision", help="Compare a Git revision during status inspection")
        parser.add_argument("--recovery-version", help="Select independent retained recovery")
        parser.add_argument("--dev-link", action="store_true", help="Expose all live source edits")
    args = vars(parser.parse_args())
    if args["apply"] == "":
        parser.error("Run without --apply first. Review the preview, then pass --apply PREVIEW_ID")
    structured = args.pop("json")
    try:
        root = Path(__file__).resolve().parents[1]
        status, ref = args.pop("status", False), args.pop("check_revision", None)
        expected = args.pop("expected_fingerprint", None)
        if ref is not None and not ref.strip():
            parser.error("Specify a nonempty revision")
        if expected is not None and not re.fullmatch("[0-9a-f]{64}", expected):
            parser.error("Specify the full reviewed SHA-256 fingerprint")
        if status:
            old = args.pop("from_link")
            home = args.pop("home")
            if any(args.values()):
                parser.error("Status is read-only. Remove deployment options")
            with locked_home(home, root / "global"):
                report = inspect_home(home, root, ref, expected, old)
            print(json.dumps(report, indent=None if structured else 2))
            if report["checkout"] == "hold" or report.get("revision_effect") == "hold":
                raise SystemExit(1)
            return
        if ref or expected:
            parser.error("Inspection options require --status")
        message = run(action, root=root, **args)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    outcome = "Applied" if args["apply"] else "Preview"
    if structured:
        print(json.dumps(dict(message, outcome=outcome)))
    else:
        print(outcome, summary(message), sep="\n")
        if "verification" in message:
            print("Files and selection passed. Discovery and routing need a fresh session.")
            print("Behaviour unobserved. Full confirmation pending.")
