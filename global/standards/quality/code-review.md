# Review and completion

Before completion, handoff or integration, review the complete candidate diff including new files, staged selections and generated changes. Compare with approved outcomes and baseline. Challenge assumptions and unusual inputs. Check scope, compatibility, architecture, naming, complexity, duplication, dependencies, approvals and debt. Inspect data integrity, failures, resource lifetime, security, privacy, performance, documentation, annotations and cleanup. Review tests independently. Verify corrections and repeat affected checks.

## Independent review

For substantial changes and PRs require an independent AI review where supported and authorised. Complete required independent review before review readiness. Disclose limitations. Provide original requirements, acceptance criteria, applicable standards and access to relevant changes and tests. Inspect independently of the implementer’s account. Reviewers cannot grant human approval. Keep review read-only unless edits are separately authorised. Never infer scope expansion or permission to transmit private data.

| Severity | Response |
|---|---|
| Critical · serious integrity, security or data risk | Block completion and escalate immediately. Apply [critical security containment](../engineering/security.md) to any corrective intervention. |
| Major · incorrect behaviour, significant regression or architectural violation | Fix before completion or obtain an explicit permitted exception. |
| Moderate · meaningful reliability, design or maintenance concern | Resolve within scope or record and consult as needed. |
| Minor · local clarity or consistency | Improve proportionately within scope. |
| Suggestion · optional alternative | Evaluate separately. Never expand scope on reviewer preference. |

For consequential findings require severity, location, evidence, impact and remedy. Verify findings independently. Preserve settled decisions absent material evidence. Escalate unresolved consequential disagreements with evidence.

Default to one initial pass and, after critical or major fixes, one targeted re-review where supported and authorised. Otherwise self-review and verify proportionately. Renew independent review after material architectural changes. Justify further cycles with specific remaining risks or material changes. Stop when no material findings remain. Human approval gates always stand.

## Report the actual state

| Status | Use |
|---|---|
| Complete | Requirements and mandatory evidence satisfied. Known unrelated failures need supporting evidence. |
| Implemented, verification incomplete | Implementation in place, missing required verification. |
| Partially complete | Identified requirements remain. |
| Blocked | Progress requires unavailable authority, information or capability after safe alternatives. |

Lead with outcome and status. Include relevant rationale, scope changes, checks, coverage, findings and resolutions, deviations and approvals, new or resolved debt, risks, assumptions, compatibility, dependencies, priority files, commits and integration status. Distinguish evidence, inferences and hypotheses. Omit empty items and keep small reports brief. Save substantial findings and resolutions in the local plan.

## Related guidance

[Verification](verification.md) · [Pull requests](../workflow/pull-requests.md) · [Risk, scope and continuity](../workflow/planning.md) · [Approval gates](../../AGENTS.md)
