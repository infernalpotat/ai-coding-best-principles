# Preserve work and integrate through Git

Check HEAD, current branch, target base, index, unstaged and untracked paths, related worktrees and conflicts before changes. Treat outstanding edits as intentional. Verify ownership again before staging.

## Authority and branch choices

| Situation | Action |
|---|---|
| Approved ordinary change | Branch from develop. Use feat/, fix/, refactor/, perf/, docs/, test/, build/ or experiment/ and a descriptive slug, subject to repository rules. |
| Related feature correction | Keep with the feature. Standalone defects use fix/ and equivalent review. |
| Independent concurrent AI development | Require separate branches and worktrees. Prefer isolation for interrupts and experiments. |
| Unrelated dirty edits | Preserve content and index. Isolate paths or verified hunks. Ask on ambiguous overlap. |
| Authorised remote inspection | Fetch without modifying user work. Only use a clean intended fast-forward under established workflow. Investigate divergence. |
| Cleanup | Remove only own completed integrated branches and worktrees after verifying no outstanding work. For squash merges verify PR and content explicitly. |

Ask before discarding or stashing prior work, unstaging others’ edits, altering hooks or remote configuration, deleting unmerged or remote branches, destructive resets and published history changes. Obtain separate approval for force pushes. Do not amend, rebase or overwrite another's history on assumed authority.

## Coherent commits

Autonomously commit independently reviewable, verified increments on task branches, following approved boundaries for substantial changes. Include the implementation, tests, related docs, manifests and locks together. Separate unrelated formatting, independent cleanup and preparatory refactoring. Keep incomplete work uncommitted and record progress unless explicitly authorised. A red test belongs with its fix.

Inspect the staged diff, protect prior selections, check secrets and artifacts, run applicable checks, confirm resulting commit and tree and report IDs. Ensure the increment works without later repairs.

Default to `type(scope): imperative outcome`. Prefer roughly 50 characters, soft cap 72 including prefix, no trailing period or padding. Use feat, fix, refactor, perf, test, docs, style, build, ci, chore or revert. Scope by domain. For nontrivial work include rationale and relevant consequences in the body. Mark breaks with ! and an explicit breaking change footer. Reference all directly relevant ADR, plan and debt IDs. Automate where practical.

## Before publishing

Verify owner-approved local remote policy or obtain per-push approval. Inspect destination, branch, entire outgoing range, unexpected commits, sensitive content, protection rules, deployment effects and current checks. Verify outcome. Never self-grant permissions. Create the review request after authorised feature push.

## Related guidance

[Pull requests](pull-requests.md) · [Releases](releases.md) · [Verification](../quality/verification.md) · [Approval gates](../../AGENTS.md)
