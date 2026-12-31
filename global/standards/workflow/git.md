# Preserve work and integrate through Git

Check HEAD, current branch, target base, index, unstaged and untracked paths, related worktrees and conflicts before changes. Treat outstanding edits as intentional. Verify ownership again before staging.

## Protect existing work

For read-only inspection avoid extra file access. Before switching, merging, rebasing, restoring, resetting or cleaning, compare affected paths with staged selections, unstaged work, untracked and ignored paths. A clean status can hide conflicts. Use names and metadata first. Read contents only when necessary and authorised. Check file/directory replacements in both directions, links, case collisions and actual filesystem behaviour.

Verify worktree destinations before creation. Before removal account for the whole affected tree, including ignored descendants, nested repositories, submodules and other sessions. Treat unknown or inaccessible contents as unresolved. Prefer targeted cleanup of verified disposable task outputs. Normal authorised replacement of clean tracked files needs no extra consent.

- Preserve originals and isolate conflicts. Seek explicit approval for discards, destructive resets, forced checkout or broad cleanup. Never bypass Git protections automatically. Backups require approval or an existing authorised policy covering privacy, consistency and recovery.
- Recheck immediately before acting. Where writes could race, coordinate, isolate or reliably prevent unexpected replacement or deletion throughout. Otherwise withhold the operation and continue safe work.
- Verify preservation afterwards. Investigate discrepancies immediately. On suspected loss or corruption stop affected work, notify the owner promptly and preserve recovery evidence.

## Repository hygiene

When initialising a repository or changing tooling, inspect actual outputs, existing exclusions and tracking decisions. Create or update shared `.gitignore` rules where needed. Prefer the repository root for project-wide rules and nested files for subtree-specific conventions.

| Situation | Action |
|---|---|
| Reproducible build or release output, caches, local environments or test reports | Ignore only the paths the project generates. For root-only output use a pattern like `/dist/` in the root file. Avoid broad extension rules that hide fixtures. |
| Source, manifests, required lockfiles, examples or deliberately versioned outputs | Keep them visible. Preserve exceptions and verify a clean checkout can reproduce the project. |
| Personal editor or machine files | Recommend personal exclusions such as `.git/info/exclude`. Respect permission boundaries before changing personal or global settings. |
| An output is already tracked | Ignore rules do not change the index. Check intent and consult before removing tracked content. Preserve existing files and staged work. |

Test representative ignored and visible paths with `git check-ignore -v --no-index -- <paths>`. Inspect the matching rule, including negations. Confirm actual tracking with `git ls-files` and review status and the staged diff before committing. Never clean files merely because they are ignored.

Exclude local secrets and retain sanitised examples. Ignore rules cannot remove secrets from history. On suspected exposure stop affected work and follow [security guidance](../engineering/security.md).

## Branch roles and bootstrap

Default to `main` for production and `develop` for integration. Verify local and remote history, policies, protections, automation, actual roles and exact base. Branch names alone prove no role. Past practice grants no authority. Preserve upstream conventions and history. Investigate ambiguity and consult if unresolved. Never silently substitute. Defer decisions needing unavailable remote confirmation.

- For a verified remote-only branch, establish local tracking within authority. Obtain approval for new persistent branches, renames, deletion, migrations or alternative mappings. Default-branch changes, protections and remote publication need separate authority.
- Record approved mappings locally. They grant no permissions. Reuse while valid and reassess when roles, workflows or protections change. Apply mapped roles throughout these standards.
- With one branch, compare establishing development from a verified base with an approved single integration branch. Retain task branches and squash review. Define how to verify, approve and tag the exact integrated release revision, preserve history and guard publication and deployment triggers.
- For bootstrap exclude existing history first. Unknown history blocks initialisation. Agree scope, branches and minimal contents. Obtain approval for initialisation and the first commit. Protect existing work, prepare hygiene and scaffolding, verify scope and secrets, commit on main and confirm the result before creating develop from it.

## Authority and branch choices

| Situation | Action |
|---|---|
| Approved ordinary change | Branch from the verified integration revision. See [release exceptions](releases.md) for stabilisation and production hotfixes. Use feat/, fix/, refactor/, perf/, docs/, test/, build/ or experiment/ and a descriptive slug, subject to repository rules. |
| Related feature correction | Keep with the feature. Standalone defects use fix/ and equivalent review. |
| Independent concurrent AI development | Require separate branches and worktrees. Prefer isolation for interrupts and experiments. |
| Unrelated dirty edits | Preserve content and index. Isolate paths or verified hunks. Ask on ambiguous overlap. |
| Authorised remote inspection | Fetch without modifying user work. Only use a clean intended fast-forward under established workflow. Investigate divergence. |
| Cleanup | Remove only own completed integrated branches and worktrees after verifying no outstanding work. For squash merges verify content and any applicable review record. |

Ask before discarding or stashing prior work, unstaging others’ edits, altering hooks or remote configuration, deleting unmerged or remote branches, destructive resets and published history changes. Obtain separate approval for force pushes. Do not amend, rebase or overwrite another's history on assumed authority.

## Coherent commits

Autonomously commit independently reviewable, verified increments on task branches, following approved boundaries for substantial changes. Include the implementation, tests, related docs, manifests and locks together. Separate unrelated formatting, independent cleanup and preparatory refactoring. Keep incomplete work uncommitted and record progress unless explicitly authorised. A red test belongs with its fix.

Each increment must work under documented prerequisites without later repairs. A supporting component can qualify independently.

1. Identify destination branch, intended parents, complete snapshot and required inputs, including unchanged dependencies and configuration. Inspect staged scope, secrets and artifacts. Preserve partial selections. Never add, stash, move or discard unrelated work to pass checks.
2. Verify the proposed tests and source together under [verification rules](../quality/verification.md). Working-copy results apply only with equivalent inputs. Demonstrably irrelevant differences allow reuse. Otherwise reproduce the candidate in authorised isolation, excluding unstaged fixes, untracked helpers and stale outputs. Check prose and structure proportionately.
3. Reconcile evidence, selection and base immediately before committing. Respect hooks. Where concurrent changes are credible, coordinate or isolate through commit creation to protect both selection and base. Withhold autonomous commitment if verification or protection is uncertain.
4. Confirm actual branch, parents, tree, resulting index and preservation of unrelated selections and unstaged work. Report IDs, evidence and gaps. Investigate drift including hook changes and repeat affected checks. On mismatch suspend downstream use and disclose it. Never automatically reset, unstage or rewrite history to repair it.

Default to `type(scope): imperative outcome`. Prefer roughly 50 characters, soft cap 72 including prefix, no trailing period or padding. Use feat, fix, refactor, perf, test, docs, style, build, ci, chore or revert. Scope by domain. For nontrivial work include rationale and relevant consequences in the body. Mark breaks with ! and an explicit breaking change footer. Reference all directly relevant ADR, plan and debt IDs. Automate where practical.

## Review route

Follow compatible repository requirements and branch protections. Never create or configure remotes, publish or expand Git permissions without owner authority. Local instructions alone cannot grant permissions.

| Infrastructure | Procedure |
|---|---|
| Local only | Present a local review in conversation. No separate PR file required. |
| Remote with PRs | After an authorised task-branch push create or update the [pull request](pull-requests.md) within external permissions. |
| Remote without PR support | Document equivalent review and human approval. |
| Expected remote unavailable | Preserve local commits and defer remote operations. Never bypass required checks or review. |

Before pushing verify the owner-approved standing policy or obtain per-push approval. Inspect destination, branch, entire outgoing range, unexpected commits, sensitive content, protections, deployment effects and checks. Verify the result.

## Task integration

Preserve incremental commits through review. Present source and destination branches and exact revisions, affected files, outcome, significant decisions, debt, risks, verification gaps and results, independent findings, open decisions and proposed squash message. Use the [completion summary](../quality/code-review.md) proportionately.

1. Require mandatory checks and explicit human approval for integration into the approved integration branch, even locally. Independent review never grants approval.
2. Immediately before integration verify both revisions. If the source changed, stop and review the new candidate. If the destination advanced, reassess compatibility and rerun affected checks. Implementation or material changes invalidate approval. Resolve uncertainty with the owner.
3. Squash only at integration. Preserve rationale and applicable plan, ADR and debt references in the commit.
4. Verify the integrated content and checks before declaring success. Retain the task branch until verified. On failure report the state and preserve recovery options. Apply cleanup rules only after success.

Production releases and release integrations require [separate release authority](releases.md). Publication remains independent.

## Related guidance

[Pull requests](pull-requests.md) · [Releases](releases.md) · [Verification](../quality/verification.md) · [Approval gates](../../AGENTS.md)
