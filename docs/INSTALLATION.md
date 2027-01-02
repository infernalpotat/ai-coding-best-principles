# Installation and recovery on Linux

**No live install is implied by authoring, verification, a merge or release.** Confirm the owner approved the specific destination, mode, version and effects before applying any live operation. Preview commands never install. Use a clean trusted checkout with Python 3.11 or later and a user-owned, trusted local filesystem supporting symbolic links, hard links to symlinks, advisory locking and atomic rename. Install from a checkout with Git available or from a verified source archive. Keep previews and records private because they include local paths.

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

## Recovery decisions before approval

Manual recovery is the default. Inspect the exact snapshot selected for recovery. When leaving a development link with multiple candidates, specify the retained version with `--recovery-version X.Y.Z` on update. Resolve missing, damaged or ambiguous copies separately. Never use a live link or the new update itself as its own backup. No automatic pruning, download or repair.

For optional automatic recovery include `--fallback X.Y.Z` in the original update or rollback preview. The version must already be retained, independently verified and distinct from the proposed selection. For install the only choice is `--fallback deactivate`. Review the failed selection, fingerprint, permitted failure, single attempt and exact recovery effect separately. If recovery is declined, preview again without the option. If both decisions are approved, repeat the original options plus `--apply PREVIEW_ID --approve-recovery`. Neither flag proves human consent. Recheck both permissions immediately before acting.

The installer holds the home lock through selection and verification. Only a confirmed, reproducible guide or route integrity defect in the unchanged deployment can qualify. A changed file, unreliable check, competing entry, uncertain cause or unexpected session behaviour does not qualify. To suspend automatic recovery the owner can place a `stop-recovery` entry in the managed store. The installer checks for it before attempting recovery and again before changing the selection. Never remove a hold without permission.

Before attempting recovery the tool exclusively creates `recovery-PREVIEW_ID.attempt` in the private store. Preserve the record. It shows the attempt was reserved and cannot establish success. Inspect the actual selection after any interruption. A successful fallback still reports deployment failure. Failed or uncertain recovery requires consultation. Never replay an interrupted attempt. First-install recovery removes only the entry created by that operation and leaves the store for inspection. A subsequent install will refuse to replace it. Seek a separate cleanup or migration decision.

## Check live links before writes

First identify each applicable home within authorised scope. Before first installation, check the directory without following links. For example, use `ls -la -- "$target"` locally and check the exact names `AGENTS.md`, `AGENTS.override.md` and `.engineering-standards`, including dangling links. If all three are absent and no other configured home references this checkout, it is unlinked. Status requires a managed store. Hold on unmanaged entries, partial stores, unresolved paths or uncertain exposure. Preserve them and consult before migration.

For a managed home run `python3 -B scripts/update.py --home "$target" --status` from the checkout under consideration. When inspecting a different checkout, include `--from-link /absolute/old/global` for the known active development tree. Use `--check-revision REF` with status for a proposed Git switch. Confirm the exact commit, live bytes, index, pending changes and operation effects. An equivalent tree alone cannot rule out hooks, filters or intermediate writes. Stop on unknown paths or mixed results. A status check cannot intercept external Git or editor operations.

A live result means edits can affect every consumer. An independent result requires two inspectable, physically separate payload trees. A linked file or directory anywhere inside the proposed `global/` tree, a shared file or an incomplete scan prevents an isolation claim. Recheck immediately before writing. A readable entry alone cannot prove selection. A redirected snapshot or guide fails selection, while damage to another file can fail integrity with the correct guide still selected. Hold on errors, a nonzero exit or an unexpected value. Pin a resolved directory and fingerprint while reading several files. Recheck both and repeat the read if either changed.

Keep the active source fixed. Prefer a snapshot or a separate, independent worktree. Prepare and verify the complete replacement there. To select a different development checkout from there, preview with `--dev-link --from-link /absolute/old/global` and specify `--recovery-version X.Y.Z` if needed. Obtain both approvals and switch once. Do not move or remove an active checkout. Recheck after interruptions, path changes and on resume. Reassess unexpectedly prolonged links with the owner. When the task finishes, propose restoring a verified snapshot. On expiry or revocation stop live writes immediately and report the still-active selection. Never switch automatically.

## Verification and interruption

Use `python3 -B scripts/update.py --status --home "$target" --expected-fingerprint "$approved_sha256" --json` with the **content fingerprint** from the reviewed preview. The preview ID covers the operation and will not work as a content comparison. Without the original fingerprint this comparison stays pending. Record all five outcomes and the recovery state locally.

| Check | Required evidence |
|---|---|
| Files | Compare all deployed paths and bytes to the reviewed fingerprint. |
| Active selection | Verify the intended home, mode, exact links, resolved destination and effective entry. |
| Discovery | Confirm in a fresh authorised session that the intended host actually received the guide. Check overrides and host limits against the [discovery guide](https://developers.openai.com/codex/guides/agents-md/). |
| Specialist routing | Confirm an applicable module was selected and read. Accessible files alone cannot show this. |
| Behaviour | In a fresh authorised synthetic task observe a representative decision, especially after substantial, permission, routing or major changes and suspected failures. Otherwise record it as unobserved. |

Require all applicable first four checks for full confirmation. Local status alone always leaves confirmation pending. If discovery fails, report any verified installation separately and investigate host precedence. Never infer general agent compliance from one session.

A switch replaces one current link. On failure inspect the pointer before retrying. A prepared target may remain and can be reused only with identical contents. Rollback verifies the selected snapshot independently, including when the active snapshot was damaged. A failed bootstrap before link creation can leave a private store if the process is killed. Preserve it and inspect ownership and integrity before any authorised cleanup. No automatic pruning or destructive repair. Power-loss durability and adversarial concurrent writers are outside this guarantee.
