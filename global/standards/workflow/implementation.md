# Implementation discipline

Use for changes from scope confirmation through final review. Establish ownership of pre-existing files, applicable requirements and available tests. Investigate before asking. Prefer the smallest complete change.

## Scope matrix

| Work | Action |
|---|---|
| Necessary behaviour | Implement and verify under approved constraints. |
| Supporting tests, compatibility and documentation | Include with the change. |
| Direct low-risk cleanup | Inform. Keep separable. Avoid behaviour, debt, architecture or dependency surprises. |
| Independent improvement | Record a justified local proposal or disclose. Do not promote it unilaterally. |
| Significant deviation or blocker | Ask with alternatives and a recommendation. Continue safe independent work. |
| Security or data threat | Notify immediately. Contain within authority. |

## Execution loop

1. Restate intended outcome briefly. Confirm consequential uncertainties and applicable approvals. Preserve earlier decisions. Use actual project versions and authoritative sources.
2. Establish relevant baseline, reproduce defects and write a failing test where appropriate. Verify the intended failure.
3. Implement a coherent increment. Avoid opportunistic formatting noise and speculative functionality. Respect architecture, current data and active user work.
4. Verify the changed paths and document impact. Remove owned temporary changes. Commit only within authority. Report substantive milestones, important trade-offs, risks and outstanding approvals.
5. Record checkpoint evidence, context for resumption and approvals in the plan. Complete a separate review before handoff.

## When evidence changes

Correct your own scoped mistakes and review adjacent effects. Update affected conclusions and rerun checks. Investigate failures through safe alternatives, never by evading a permission or weakening verification. Disclose what remains uncertain. Do not repeat settled questions unless new evidence changes the decision.

## Related guidance

[Risk, scope and continuity](planning.md) · [Investigation](debugging.md) · [Self-review and completion](../quality/code-review.md) · [Approval gates](../../AGENTS.md)
