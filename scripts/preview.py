"""Describe a deployment without modifying the destination. Call under the home lock."""
import hashlib
import json
import os
import re
import subprocess
from pathlib import Path

from bundle import (VERSION_PATTERN, activation_valid, contents, digest, metadata,
                    parse_version, read_bundle, routes_resolve)

STORE = ".engineering-standards"
ENTRY = Path(STORE) / "current/AGENTS.md"
SNAPSHOT = re.compile(f"({VERSION_PATTERN})--([0-9a-f]{{64}})")


def validate_entry(home: Path, source: Path, action: str) -> str | None:
    """Check ownership markers and return the current snapshot version, if any."""
    guide, store = home / "AGENTS.md", home / STORE
    if os.path.lexists(home / "AGENTS.override.md"):
        raise ValueError("An override could shadow the managed guide")
    if action == "install":
        if any(os.path.lexists(path) for path in (guide, store)):
            raise ValueError("Existing entry or store, refusing to replace it")
        return None
    if not guide.is_symlink() or os.readlink(guide) != str(ENTRY):
        raise ValueError("Missing or unmanaged AGENTS.md")
    if store.is_symlink() or not store.is_dir() or store.stat().st_uid != os.geteuid():
        raise ValueError("Unexpected deployment store")
    current = store / "current"
    if not current.is_symlink():
        raise ValueError("No managed active pointer")
    target = current.readlink()
    if os.readlink(current) != str(target):
        raise ValueError("Noncanonical active link")
    if target == source and target.is_absolute() and target.name == "global":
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
    files = contents(path)
    if (not match or not activation_valid(files) or digest(files) != match[2]
            or any((path / name).stat().st_nlink != 1 for name in files)):
        raise ValueError("Retained snapshot failed integrity check")
    if not routes_resolve(path, files):
        raise ValueError("Retained guide route unavailable")
    return Path(path.name)


def recovery_copy(store: Path, action: str, prior: dict, selected: str, target: Path) -> dict:
    """A link cannot serve as its own recovery copy. Rollback verifies its destination."""
    if action == "install":
        return {"mode": "manual", "target": None}
    if action == "rollback":
        copy = target
    elif prior["version"]:
        copy = retained(store, selected or prior["version"])
    else:
        if not selected:
            candidates = [m[1] for p in store.iterdir() if p.name != str(target)
                          and (m := SNAPSHOT.fullmatch(p.name))]
            if len(candidates) != 1:
                raise ValueError("Inspect retained copies and specify --recovery-version")
            selected = candidates[0]
        copy = retained(store, selected)
    if action == "update" and copy == target:
        raise ValueError("Recovery must be independent of the update")
    return dict(mode="manual", target=copy.name, fingerprint=copy.name.split("--")[1],
                identity=identity(store / copy))


def revision(root: Path) -> str | None:
    """Archives have no checkout identity. Never substitute an enclosing repository."""
    if not os.path.lexists(root / ".git"):
        return None
    result = subprocess.run(["git", "-C", str(root), "rev-parse", "--verify", "HEAD"],
                            env={k: v for k, v in os.environ.items() if not k.startswith("GIT_")},
                            capture_output=True, text=True)
    if result.returncode:
        raise ValueError("Cannot establish source revision")
    return result.stdout.strip()


def identity(path: Path) -> list[int]:
    info = path.lstat()
    return [info.st_dev, info.st_ino, info.st_mode, info.st_uid]


def prior_state(home: Path, action: str, source: Path) -> dict:
    current = validate_entry(home, source, action)
    if action == "install":
        return {"mode": "absent"}
    store = home / STORE
    pointer = store / "current"
    target = pointer.readlink()
    folder = store / target
    health = "readable"
    try:
        fingerprint = digest(contents(folder))
        if current and target.name != f"{current}--{fingerprint}":
            health = "damaged"
    except (OSError, ValueError) as error:
        if action != "rollback":
            raise
        fingerprint = None
        health = ("missing" if not os.path.lexists(folder) else
                  "unreadable" if isinstance(error, OSError) else "invalid")
    payload = identity(folder) + [folder.lstat().st_ctime_ns] if os.path.lexists(folder) else None
    return dict(health=health, payload=payload, mode="snapshot" if current else "development", version=current,
                target=str(target), fingerprint=fingerprint, store=identity(store),
                entry=identity(home / "AGENTS.md"), pointer=identity(pointer),
                switched=pointer.lstat().st_ctime_ns)


def describe(action: str, home: Path, root: Path, *, version: str = "",
             dev_link: bool = False, recovery_version: str = "",
             from_link: Path | None = None, fallback: str = "") -> dict:
    if action not in {"install", "update", "rollback"} or (dev_link and action != "update"):
        raise ValueError("Invalid deployment mode")
    root = root.resolve()
    source, store = root / "global", home / STORE
    if recovery_version and action != "update":
        raise ValueError("Recovery selection requires an update")
    if from_link is not None:
        if action == "install":
            raise ValueError("Specify the exact existing development link")
        if not from_link.is_absolute() or from_link.name != "global" or from_link.resolve() != from_link:
            raise ValueError("Expected a direct absolute development path")
    prior = prior_state(home, action, from_link or source)
    if from_link and prior["mode"] != "development":
        raise ValueError("Expected an active development link")
    if action == "rollback":
        target = retained(store, version)
        source = store / target
        fingerprint = digest(contents(source))
        effect, commit = "select retained snapshot", None
    else:
        metadata(root)
        commit = revision(root)
        version = (root / "VERSION").read_text().strip()
        parsed = parse_version(version)
        files = read_bundle(root)
        if not routes_resolve(source, files):
            raise ValueError("Source guide route unavailable")
        if dev_link and (prior.get("target") == str(source)
                         or any((source / name).stat().st_nlink != 1 for name in files)):
            raise ValueError("Use an isolated development checkout")
        fingerprint = digest(files)
        target = Path(f"{version}--{fingerprint}")
        if dev_link:
            target, effect = source, "expose this checkout and future edits"
        elif action == "install":
            effect = "create private store, snapshot and entry"
        else:
            if prior["version"] and parsed <= parse_version(prior["version"]):
                raise ValueError("Update requires a newer version. Use rollback for retained copies")
            effect = "copy and select snapshot"
            if list(store.glob(version + "--*")):
                if retained(store, version) != target:
                    raise ValueError("Version already used for different content")
                effect = "select retained snapshot"
    if fallback and recovery_version and fallback != recovery_version:
        raise ValueError("Choose one approved recovery version")
    selection = fallback if action == "update" and fallback else recovery_version
    recovery = recovery_copy(store, action, prior, selection, target)
    if fallback:
        if action == "install":
            if fallback != "deactivate":
                raise ValueError("First installation permits only deactivation")
            effect_on_failure = "unlink only the newly created entry"
        else:
            backup = retained(store, fallback)
            if backup == target:
                raise ValueError("Fallback must differ from proposed selection")
            effect_on_failure = "restore " + backup.name
            recovery = dict(target=backup.name, identity=identity(store / backup),
                            fingerprint=backup.name.split("--")[1])
        recovery.update(mode="conditional", attempts=1, effect=effect_on_failure,
                        failed_selection=str(target), expected_fingerprint=fingerprint,
                        condition="Confirmed guide or route defect in unchanged selected bytes",
                        stop="Hold on interference, revocation, interruption or uncertainty",
                        evidence="Retain an exclusive attempt record in the private store")
    proposed = dict(mode="development" if dev_link else "snapshot", target=str(target))
    plan = dict(schema=1, action=action, destination=str(home), home=identity(home),
                source=str(source), version=version, revision=commit, fingerprint=fingerprint,
                prior=prior, proposed=proposed, effect=effect, recovery=recovery,
                preserve="Keep configuration, unrelated files and retained snapshots")
    canonical = json.dumps(plan, sort_keys=True, separators=(",", ":"))
    return {**plan, "preview_id": hashlib.sha256(canonical.encode()).hexdigest()}


def display(value: str) -> str:
    return json.dumps(value)


def recovery_summary(recovery: dict) -> str:
    if recovery["mode"] == "manual":
        return f'Manual recovery {recovery["target"] or "first install"}'
    return "\n".join(["Separate approval required for one attempt to " + recovery["effect"],
                      recovery["condition"], recovery["stop"], recovery["evidence"]])


def summary(plan: dict) -> str:
    old = plan["prior"]
    return "\n".join([
        f'{plan["action"].capitalize()} {plan["version"]} in {display(plan["destination"])}',
        f'From {display(plan["source"])} at {plan["revision"] or "local copy"}',
        f'Content SHA-256 {plan["fingerprint"]}',
        f'Current {old["mode"]} {display(old.get("target", ""))} {old.get("health", "")}'.rstrip(),
        f'Prior content SHA-256 {old.get("fingerprint") or "unavailable"}',
        f'Proposed {plan["proposed"]["mode"]} {display(plan["proposed"]["target"])}',
        plan["effect"], plan["preserve"], recovery_summary(plan["recovery"]),
        f'Preview ID {plan["preview_id"]}',
    ])
