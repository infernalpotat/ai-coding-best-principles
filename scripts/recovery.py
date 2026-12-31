"""Check the actual switch. Only deterministic defects in the approved bytes qualify."""
import os
from pathlib import Path

from bundle import activation_valid, contents, digest, routes_resolve
from preview import STORE, identity, retained, validate_entry


def selected(home: Path, plan: dict, owned: list[int]) -> dict[str, bytes]:
    store = home / STORE
    current = store / "current"
    target = Path(plan["proposed"]["target"])
    validate_entry(home, target if target.is_absolute() else Path("."), "rollback")
    if identity(current) != owned or current.readlink() != target:
        raise ValueError("Selection changed unexpectedly. Inspect installation")
    files = contents(store / target)
    if digest(files) != plan["fingerprint"]:
        raise ValueError("Active content changed. Inspect installation")
    if (home / "AGENTS.md").read_bytes() != files["AGENTS.md"]:
        raise ValueError("Active guide mismatch")
    return files


def check_backup(store: Path, recovery: dict) -> Path:
    target = Path(recovery["target"])
    version = target.name.split("--")[0]
    if retained(store, version) != target or identity(store / target) != recovery["identity"]:
        raise ValueError("Recovery identity changed")
    return target


def reserve(marker: Path, token: str) -> None:
    """Exclusive creation before any recovery write. Never resume from a record."""
    with marker.open("x", encoding="ascii") as record:
        record.write(token + "\n")
        record.flush()
        os.fsync(record.fileno())


def finish(home: Path, plan: dict, expected: dict, owned: list[int], activate, approved: bool) -> None:
    store, entry = home / STORE, home / "AGENTS.md"
    recovery = plan["recovery"]
    expected_entry = expected["entry"]
    expected_store = expected["store"]
    marker = store / f'recovery-{plan["preview_id"]}.attempt'

    def stable():
        if (identity(home) != plan["home"] or identity(store) != expected_store
                or identity(entry) != expected_entry):
            raise ValueError("Deployment ownership changed")
        return selected(home, plan, owned)

    def defect():
        files = stable()
        if not activation_valid(files):
            return "guide"
        if routes_resolve(store / "current", files):
            return None
        # Only a reproducible path-specific defect qualifies. Both the source
        # and the selected directory must still resolve without the active link.
        source = Path(plan["source"])
        direct = store / plan["proposed"]["target"]
        if (contents(source) != files or not routes_resolve(source, files)
                or not routes_resolve(direct, files)):
            raise ValueError("Route failure of uncertain origin. Inspect installation")
        return "installed route"

    failure = defect()
    if not failure:
        return

    def recheck():
        if defect() != failure:
            raise ValueError("Failure condition changed")
        if os.path.lexists(store / "stop-recovery"):
            raise ValueError("Recovery suspended")
        if recovery["target"]:
            check_backup(store, recovery)

    if not approved or recovery["mode"] != "conditional":
        raise ValueError("Activation integrity failed. Stop for manual review")
    try:
        recheck()
        reserve(marker, plan["preview_id"])
        if plan["action"] == "install":
            recheck()
            entry.unlink()
            if os.path.lexists(entry):
                raise ValueError("Entry still present")
        else:
            target = Path(recovery["target"])
            restored = activate(store, target, recheck)
            check_backup(store, recovery)
            current = store / "current"
            validate_entry(home, Path("."), "rollback")
            if (current.readlink() != target or identity(current) != restored
                    or entry.read_bytes() != (store / target / "AGENTS.md").read_bytes()):
                raise ValueError("Recovery could not be verified")
    except (OSError, ValueError) as error:
        raise ValueError("Recovery uncertain. Stop and inspect before further action") from error
    raise ValueError("Activation failed and recovered once. Inspect before further action")
