# Preserve work and integrate through Git

Check HEAD, current branch, target base, index, unstaged and untracked paths, related worktrees and conflicts before changes. Treat outstanding edits as intentional. Verify ownership again before staging.

## Protect existing work

Avoid extra reads during inspection. Before switches, merges, rebases, restores, resets or cleanup check affected staged, unstaged, untracked and ignored paths even on clean status. Start with metadata. Read contents only when necessary and authorised. Check file/directory replacements both ways, links and case collisions on the actual filesystem.

Check worktree destinations before creation and all contents before removal, including ignored descendants, nested repositories, submodules and other sessions. Protect unknown or inaccessible contents. Target only verified disposable outputs for cleanup. Authorised updates to clean tracked files need no extra consent.

- Preserve originals and isolate conflicts. Ask before forced checkout or broad cleanup. Respect Git protections. Backups require approval or an existing authorised policy covering privacy, consistency and recovery.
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

- For a verified remote-only branch, establish local tracking within authority. Obtain approval to create, rename or delete persistent branches, change branching strategy or adopt alternative mappings. Default-branch changes, protections and remote publication need separate authority.
- Record approved mappings locally and reuse across these rules while valid. They grant no permissions. Reassess when roles, workflows or protections change.
- With one branch, compare establishing development from a verified base with an approved single integration branch. Keep separate task branches, review and squash integration. Define how to verify, approve and tag the exact integrated release revision, preserve history and guard publication and deployment triggers.
- Before bootstrap verify that no prior history exists. Unknown history blocks initialisation and the first commit. Agree scope, branches and minimal contents. Obtain approval for initialisation and the first commit. Protect existing work. Prepare minimal scaffolding and ignore rules. Check the initial snapshot for unintended files and secrets. Verify the first commit on main before creating develop from it.

## Authority and branch choices

| Situation | Action |
|---|---|
| Approved ordinary change | Branch from the verified integration revision. Follow [release routes](releases.md) for maintenance, stabilisation and hotfixes. Use feat/, fix/, refactor/, perf/, docs/, test/, build/ or experiment/ and a descriptive slug, subject to repository rules. |
| Related feature correction | Keep with the feature. Standalone defects use fix/ and equivalent review. |
| Independent concurrent AI development | Require separate branches and worktrees. Prefer isolation for interrupts and experiments. |
| Unrelated dirty edits | Preserve content and index. Isolate paths or verified hunks. Ask on ambiguous overlap. |
| Authorised remote inspection | Fetch without modifying user work. Only use a clean intended fast-forward under established workflow. Investigate divergence. |
| Cleanup | Remove only own completed integrated branches and worktrees after verifying no outstanding work. For squash merges verify content and any applicable review record. |

Ask before discarding or stashing prior work, unstaging others’ edits, altering hooks or remote configuration, deleting unmerged or remote branches, destructive resets and published history changes. Obtain separate approval for force pushes. Do not amend, rebase or overwrite another's history on assumed authority.

## Coherent commits

Autonomously commit independently reviewable, verified increments on task branches, following approved boundaries for substantial changes. Include the implementation, tests, related docs, manifests and locks together. Separate unrelated formatting, independent cleanup and preparatory refactoring. Keep incomplete work uncommitted and record progress unless explicitly authorised. A red test belongs with its fix.

Require each increment to work under documented prerequisites without later repairs.

1. Identify destination branch, intended parents, complete snapshot and required inputs, including unchanged dependencies and configuration. Inspect staged scope, secrets and artifacts. Preserve partial selections. Never add, stash, move or discard unrelated work to pass checks.
2. Verify the proposed tests and source together under [verification rules](../quality/verification.md). Working-copy results apply only with equivalent inputs. Demonstrably irrelevant differences allow reuse. Otherwise reproduce the candidate in authorised isolation, excluding unstaged fixes, untracked helpers and stale outputs. Check prose and structure proportionately.
3. Reconcile evidence, selection and base immediately before committing. Respect hooks. Where concurrent changes are credible, coordinate or isolate through commit creation to protect both selection and base. Withhold autonomous commitment if verification or protection is uncertain.
4. Confirm actual branch, parents, tree, resulting index and preservation of unrelated selections and unstaged work. Report IDs, evidence and gaps. Investigate drift including hook changes and repeat affected checks. On mismatch suspend downstream use and disclose it. Never automatically reset, unstage or rewrite history to repair it.

Default to `type(scope): imperative outcome`. Prefer roughly 50 characters, soft cap 72 including prefix, no trailing period or padding. Use feat, fix, refactor, perf, test, docs, style, build, ci, chore or revert. Scope by domain. For nontrivial work include rationale and relevant consequences in the body. Mark breaks with ! and an explicit breaking change footer. Reference all directly relevant ADR, plan and debt IDs. Automate where practical.

## Review route

Follow compatible repository requirements and branch protections. Obtain owner approval for remote setup or publication. Never expand your own Git permissions. Local instructions alone cannot grant permissions.

| Infrastructure | Procedure |
|---|---|
| Local only | Present a local review in conversation. No separate PR file required. |
| Remote with PRs | After an authorised task-branch push create or update the [pull request](pull-requests.md) within external permissions. |
| Remote without PR support | Document equivalent review and human approval. |
| Expected remote unavailable | Preserve local commits and defer remote operations. Never bypass required checks or review. |

Before pushing verify the owner-approved standing policy or obtain per-push approval. Inspect destination, branch, entire outgoing range, unexpected commits, sensitive content, protections, deployment effects and checks. Verify the result.

## Integration safeguards

Preserve incremental commits through review. Present repository, PR or local ID, branches and exact revisions, method, trigger effects, affected files, exceptions, open decisions, independent findings, [completion evidence](../quality/code-review.md) and proposed task squash message.

1. Require explicit human integration authority for this candidate, even locally. Review alone grants none. Immediately before execution recheck consent, protections, mandatory checks and both revisions. Renew review and approval on any changed source commit, destination branch, method or material effect. If the destination advanced, reassess scope and compatibility, verify the combined result and rerun affected checks. Consult on uncertainty.
2. Enforce expected source matching wherever supported. Prefer also binding the destination revision. Protect both through execution with effective host controls, guarded queues or equivalent coordination or isolation. Otherwise withhold integration. Never bypass protections, checks or reviews. Secure separate permissions before automatic publication or deployment triggers.
3. Squash only when merging a task into its verified target. Preserve rationale and applicable plan, ADR and debt references. Apply [release rules](releases.md) for release integrations.
4. Confirm actual state before retrying any ambiguous operation. Verify the integrated revision, contents, checks and preserved work. Report outcome, IDs and limitations. On discrepancy suspend downstream actions, preserve recovery evidence and investigate without rewriting history.

Retain task branches through verification. Unavoidable earlier automatic deletion requires explicit approval including applicable remote deletion rights and verified, authorised durable recovery of the original revision and history. A commit ID alone is insufficient. Retain recovery through verification and any repair. Otherwise hold integration. Clean up only after verified success and within authority.

## Related guidance

[Pull requests](pull-requests.md) · [Releases](releases.md) · [Verification](../quality/verification.md) · [Approval gates](../../AGENTS.md)
