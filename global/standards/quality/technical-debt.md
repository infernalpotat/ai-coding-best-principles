# Technical debt and scope

Use for compromises, shortcomings and review findings. Keep the [register](../../templates/TECH_DEBT.md) or equivalent exclusively within the project.

## Mandatory decision matrix

| Situation | Decision |
|---|---|
| Ordinary trade-off meeting the contract without outstanding remediation | Explain important consequences. Avoid recording stylistic speculation as debt. |
| Existing meaningful defect in maintainability or reliability | Check for duplicates, investigate and record origin if known, location, risk and remedy. |
| Low-risk related correction | Improve within scope, verify and disclose. Isolate in a commit when practical. |
| Substantial refactor needed | Pause affected work and compare alternatives with the owner. |
| Any new or expanded compromise, including minor shortcuts and critical verification gaps | Obtain explicit approval before introduction. Prior acceptance never authorises expansion. |
| Useful independent idea | Record a local backlog proposal. Use external trackers only under owner authority. |

## Approval content

Describe the actual compromise, why it is being considered, immediate benefits, future costs, avoided alternatives and recommendation. Discuss viable ways to prevent debt entirely. Time pressure, silence and a request to deliver grant no waiver. Record decision scope, date, rationale, owner permission, review criteria, priority, stable ID and relevant references. Link actionable TODO and FIXME annotations locally. Avoid indefinite exceptions.

## Verify and maintain

Review relevant records before work. Check that the change does not deepen existing debt. Update changed circumstances, record tests for resolution and close or archive resolved items. Preserve significant rationale in an ADR where appropriate. Security risk records need restricted handling, mitigation and owner-approved reassessment dates. Reapprove expired exceptions explicitly.

## Related guidance

[Risk, scope and continuity](../workflow/planning.md) · [Security and privacy](../engineering/security.md) · [Documentation](../workflow/documentation.md) · [Approval gates](../../AGENTS.md)
