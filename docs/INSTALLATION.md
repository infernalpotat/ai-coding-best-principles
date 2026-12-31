# Installation and recovery on Linux

**No live install is implied by authoring, verification, a merge or release.** Confirm the owner approved the specific destination, mode, version and effects before applying any live operation. Preview commands never install. Use a clean trusted checkout with Python 3.11 or later and a user-owned, trusted local filesystem supporting symbolic links, advisory locking and atomic rename.

## Check the source

1. Inspect VERSION, pending changes and bundle.json. Use `python3 -B scripts/verify.py`. Confirm the review, required checks and source identity. Checksums detect changes, they do not authenticate the checkout.
2. Identify the intended Codex home. The default is `~/.codex` unless CODEX_HOME is configured. Supply an existing absolute directory without symlink components. Never point tests at that directory.
3. Look for existing instructions. This tool refuses to replace unrelated AGENTS.md, AGENTS.override.md or an existing store on first install. Preserve existing guidance. Resolve conflicts with the owner under a separate migration plan. No file is automatically merged or displaced.

## Rehearse safely

These commands only use a new empty disposable directory. Run from the source root.

```bash
demo_home="$(mktemp -d)" || exit 1
python3 -B scripts/install.py --home "$demo_home"
read -r -p "Enter the reviewed preview ID for this rehearsal: " preview_id
python3 -B scripts/install.py --home "$demo_home" --apply "$preview_id"
readlink -f "$demo_home/AGENTS.md"
cmp global/AGENTS.md "$demo_home/AGENTS.md"
```

The entry is a relative link to `.engineering-standards/current/AGENTS.md`. The current pointer selects a directory named from VERSION and a SHA-256 content fingerprint. That directory contains the complete deployable tree. No local logs, settings or plans are copied. Keep it private and avoid editing snapshots. Only the entry participates in startup discovery. The instructions tell the agent to open applicable modules itself.

## Preview a change

Set `target` to the explicitly chosen directory. Existing installations need no conversion. Replace bare `--apply` in older scripts with two steps. First run the command without it. Review the destination, source revision, contents, active and proposed selection, effects and recovery. After explicit approval repeat the same command with `--apply PREVIEW_ID`, substituting the full ID from that preview. Use `--json` for machine-readable output and the `preview_id` field. The ID identifies a proposal and grants no permission. Never automatically approve a new ID. On a mismatch stop, compare fresh output and seek renewed approval. Run one operation at a time. Check destination and source again immediately before applying.

| Purpose | Command |
|---|---|
| First installation | `python3 -B scripts/install.py --home "$target"` |
| Install newer numeric release from this checkout | `python3 -B scripts/update.py --home "$target"` |
| Restore a retained version, here 0.1.0 | `python3 -B scripts/rollback.py --home "$target" --version 0.1.0` |
| Opt into immediate changes from this checkout | `python3 -B scripts/update.py --home "$target" --dev-link` |

Use numeric major.minor.patch for these tools. Create an initial snapshot before linking. Development mode points at the absolute source global directory. Every edit there becomes live, including uncommitted changes. Obtain both authoring and deployment permission for such edits. Switch back to a retained snapshot **before moving or removing the checkout**. If already moved or missing, use a trusted checkout and confirm the exact former absolute global directory with `--from-link` on a rollback preview. Preserve the broken checkout for investigation.

## Check live links before writes

Run `python3 -B scripts/update.py --home "$target" --status` from the checkout under consideration. Use `--check-revision REF` with status for a proposed Git switch. Confirm the exact commit, live bytes, index, pending changes and operation effects. An equivalent tree alone cannot rule out hooks, filters or intermediate writes. Stop on unknown paths or mixed results. A status check cannot intercept external Git or editor operations.

Keep the active source fixed. Prefer a snapshot or a separate, independent worktree. Prepare and verify the complete replacement there. To select a different development checkout from there, preview with `--dev-link --from-link /absolute/old/global` and specify `--recovery-version X.Y.Z` if needed. Obtain both approvals and switch once. Do not move or remove an active checkout. Recheck after interruptions, path changes and on resume. When authority ends, stop writes, report the still-active selection and propose restoring a snapshot. Never switch automatically.

## Verification and interruption

Check the resolved entry, inspect the active version and compare the guide and routed files with the approved source. Start a fresh session and verify the applicable instructions and a representative route against the [official discovery guide](https://developers.openai.com/codex/guides/agents-md/). A local project override or host limit can affect the result. Never infer global activation from a source checkout alone.

A switch replaces one current link. On failure inspect the pointer before retrying. A prepared target may remain and can be reused only with identical contents. Rollback verifies the selected snapshot independently, including when the active snapshot was damaged. A failed bootstrap before link creation can leave a private store if the process is killed. Preserve it and inspect ownership and integrity before any authorised cleanup. No automatic pruning or destructive repair. Power-loss durability and adversarial concurrent writers are outside this guarantee.
