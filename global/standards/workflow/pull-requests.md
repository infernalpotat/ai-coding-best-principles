# Pull request workflow

Use when preparing integration. Target develop from task branches. Keep individual increments for review. Authorised push permits creation of its pull request, subject to applicable external permissions.

## Readiness

- Compare the entire branch to the intended destination. Verify scope, mandatory tests, dependencies, compatibility, relevant docs, debt and plan status. Resolve blockers.
- Use the [PR template](../../templates/PULL_REQUEST.md). Lead with outcome and motivation, describe implementation and alternatives, identify sensitive files and consequences and propose a meaningful squash subject and body. Preserve direct ADR, plan and debt references.
- Separate actual local checks from remote CI. Obtain independent AI review of substantial changes and PRs where supported and authorised. Record evidence and outstanding limits. Never substitute that for human approval.

## Feedback and merge

| Event | Response |
|---|---|
| Question | Explain and investigate without assuming a change request. |
| Scoped correction | Fix in another verified increment and recheck coverage. Preserve publication policy. |
| Conflicting feedback, significant change, expanded scope or debt | Consult before proceeding. |
| Implementation changed after approval | Invalidate approval and request fresh review. |
| Current reviewed head, successful mandatory checks and explicit owner approval | Perform authorised squash merge into develop. Confirm result and report. |

Do not approve your own PR. Verify destination and final candidate at integration. Never bypass protections. Keep release ancestry intact for main. Confirm no outstanding work before eligible cleanup.

## Related guidance

[Git](git.md) · [Self-review and completion](../quality/code-review.md) · [Releases](releases.md) · [Approval gates](../../AGENTS.md)
