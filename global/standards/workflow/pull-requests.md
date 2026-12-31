# Pull request workflow

After an authorised task-branch push, open or update one PR against the verified integration branch within external permissions. Follow [Git](git.md) for push authority and integration. Use [release rules](releases.md) for release PRs into the approved production target, including their merge strategy.

Keep one coherent objective and retain incremental commits through review. Recommend splitting independent changes when risk or review effort warrants it. Avoid arbitrary size limits.

## Lifecycle

| Situation | Action |
|---|---|
| Substantial or unfinished work | Open a draft for verified increments after applicable [checkpoint and commit checks](../quality/verification.md). State what remains. |
| Small, complete change meeting every readiness criterion | May go directly to review. |
| Host without draft support | Mark pending work clearly in the description and withhold the approval request until ready. |
| Further authorised pushes | Refresh the same PR, preserve human-authored content and update evidence, risks and review order. |
| Missing requirements, pending or failed mandatory checks, blocking findings | Keep in draft or return to draft. Resolve blockers and update the gaps. |
| Ready | Within external permissions, mark ready autonomously and present the candidate for human review. Readiness grants no integration authority. |
| Material change during review | Return to draft and reassess readiness. All changes to the source commit invalidate approval. |
| Obsolete or superseded | Explain why and consult before closing. |

## Readiness

Compare the whole branch with its intended base. Confirm agreed acceptance criteria, applicable engineering standards, documentation and plan status. Verify required approvals for dependencies, deviations and debt. Require Full or equivalent verified CI for this candidate and any additional mandatory checks. Distinguish local, reused, remote and missing evidence.

Apply [independent review and severity rules](../quality/code-review.md) where supported and authorised. Report limits, resolve blocking findings and verify corrections. Link existing evidence instead of repeating the review.

Use the [PR template](../../templates/PULL_REQUEST.md) proportionately. Lead with user impact. For substantial changes give a risk-ordered reading path through specific files and explain what to check. Confirm the description, exact revisions and proposed integration message are current. Include the squash subject and body for tasks. Omit irrelevant sections and protect private information.

## Feedback and integration

| Event | Response |
|---|---|
| Question | Explain the choice without inferring a change request. |
| Finding or suggestion | Verify independently. Explain rejected feedback with evidence. Never dismiss human reviews or bypass protections. |
| Scoped correction | Make a verified increment, respect push permissions, update evidence and seek fresh approval. |
| Significant change, conflict, expansion or new debt | Consult with alternatives before proceeding. |
| Review alone | Never infer authority to merge, queue or enable automatic integration. |
| Source change | Renew review and explicit integration approval for every source revision, even a documentation commit or amended message. Immaterial PR description edits and unchanged successful reruns can retain valid approval. |
| Base advances | Verify the combined outcome and scope. Renew for a material change, changed method or destination branch. Resolve uncertainty first. |

Never approve your own PR. Apply [Git safeguards](git.md) for conditional source matching, destination protection, equivalent local integration, early deletion and recovery. Check publication and deployment triggers. Withhold on failed mandatory checks.

Require explicit deferred authority for automatic or queued merges. Ensure candidate, checks, expiry and withdrawal remain enforceable through execution. Verify intervening changes. Monitor and report pending until confirmed. If approval lapses, prevent execution within authority, verify state and immediately report unresolved exposure.

After a timeout inspect actual history before retrying. On an unexpected result stop downstream actions and retain recovery evidence. Verify before cleanup or reporting success.

## Related guidance

[Git](git.md) · [Verification](../quality/verification.md) · [Releases](releases.md) · [Approval gates](../../AGENTS.md)
