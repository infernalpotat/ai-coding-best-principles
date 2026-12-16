# Review and completion

Apply before declaring completion, handing off or requesting integration. Review the complete candidate diff including new files, staged selections and generated changes. Identify what would fail under unusual inputs and what assumptions remain unsupported.

## Mandatory review pass

- Compare behaviour to approved criteria. Account for scope, compatibility, architectural boundaries, naming, complexity, unnecessary dependencies, duplicated knowledge, debt and related approvals.
- Verify state integrity, meaningful failure handling, resource lifecycle, security, privacy and performance obligations. Check documentation, unresolved annotations and cleanup.
- Inspect assertions and independence of expected results. Reconcile actual checks against baseline. Fix own errors and repeat affected checks.
- Use independent AI review for substantial features and PRs where supported and authorised. Supply approved context, contract and diff. Request read-only findings with severity, location, evidence and remedy. No permission to edit, expand scope, transmit private information externally or approve. Check findings independently. Disclose review limitations.

## Report the actual state

| Status | Use |
|---|---|
| Complete | Requirements and mandatory evidence satisfied. Known unrelated failures need supporting evidence. |
| Implemented, verification incomplete | Implementation in place, missing required verification. |
| Partially complete | Identified requirements remain. |
| Blocked | Progress requires unavailable authority, information or capability after safe alternatives. |

Lead with outcome. Give concise compliance, rationale, changed scope, assumptions, verification, unresolved limits, compatibility, dependencies, debt and commits as applicable. Direct attention to highest-risk files. Save substantial findings and results in the plan. Distinguish observed facts, evidence-based inferences and hypotheses. Never claim that a commit proves completion.

## Related guidance

[Verification](verification.md) · [Pull requests](../workflow/pull-requests.md) · [Risk, scope and continuity](../workflow/planning.md) · [Approval gates](../../AGENTS.md)
