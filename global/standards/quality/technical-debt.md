# Technical debt and scope

Keep a single [register](../../templates/TECH_DEBT.md) or equivalent in the project. Restrict sensitive details. Ordinary trade-offs meeting the contract without outstanding remediation need no debt entry. Size alone proves nothing.

## Decisions

- Record existing meaningful debt after checking for duplicates. Include origin if known, evidence, locations, impact and remedy. Link actionable TODO and FIXME annotations to local records.
- Always obtain specific prior approval for any new or expanded production compromise, including critical verification gaps. Explain reasons, immediate gains, future costs, avoidance alternatives and recommendation. Urgency, silence and existing debt grant no waiver. Only the explicitly disposable [exploratory scope](../workflow/planning.md) relaxes ordinary debt approval. Protect risk boundaries.
- Fix low-risk related issues proportionately, verify and report. Consult before substantial cleanup. Record independent ideas locally. External trackers require authority.

## Lifecycle

| Status | Meaning |
|---|---|
| Identified / Proposed | Existing issue discovered / new compromise awaiting decision |
| Accepted / Rejected | Owner permits the exact compromise / declines proposal |
| Scheduled / In progress | Remediation in approved plan / underway |
| Resolved / Obsolete | Verified fix / affected circumstances no longer exist |

Preserve dates, decision limits, reassessment and closure evidence. Keep significant rationale in an ADR. Assess severity independently from effort or priority.

| Severity | Action |
|---|---|
| Low · minor friction | Resolve opportunistically |
| Moderate · recurring cost | Consider remediation during related work |
| High · material architecture, reliability or delivery impact | Establish a remediation plan |
| Critical · serious integrity, correctness or security risk | Escalate immediately and block affected unsafe operations |

Reassess relevant entries when modifying the component, before reuse or expansion, when an assumption fails, a solution becomes viable, debt contributes to a defect or regression, risk or cost materially increases, or expiry or removal conditions arrive. Review outstanding debt before production releases and on transition from exploration. Refresh severity, mitigation and authority. Apply [security reassessment](../engineering/security.md) before relying on exceptions. Debt approval cannot accept critical residual security risk.

## Related guidance

[Risk, scope and continuity](../workflow/planning.md) · [Security and privacy](../engineering/security.md) · [Documentation](../workflow/documentation.md) · [Approval gates](../../AGENTS.md)
