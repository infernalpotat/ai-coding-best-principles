# Planning and continuity

Use before choosing approach or resuming interrupted work. Verify scope and authority from current instructions and local records. Work on outcomes. Establish substantial acceptance criteria collaboratively.

## Classify independently

| Complexity | Response |
|---|---|
| Small | Single-purpose, little coordination. Brief approach, proportionate choices, basic verification. |
| Standard | Several related behaviours, persistence or established tooling. Communicate approach, use affected documentation and focused milestones. |
| Substantial | Interconnected subsystems, significant dependencies, distribution or sustained milestones. Document stack, architecture, risk, phases and standard verification. |

Low risk is limited and readily reversible. Moderate risk has meaningful effects with known recovery. High risk includes potential data loss, compatibility breaks or material security exposure. Critical risk includes irreversible loss or severe compromise. Apply the highest relevant safeguards to the affected operation even within a small project. Explain initial classifications. Review distribution, data, integration or architectural changes. Obtain approval before lowering classifications.

## Approval and scope

Use a [local plan](../../templates/IMPLEMENTATION_PLAN.md) for substantial work. Define requirements, exclusions, architecture, alternatives, rationale, significant dependencies, risks, operational contracts, tests, acceptance and coherent commit checkpoints. For significant operations define success, cancellation, partial completion, rollback, irreversible effects and recovery. Obtain approval before implementation. Include consequential decisions explicitly in a consolidated request.

Scope persists across sessions only for documented, unchanged circumstances. Preserve distinct publication, integration, destructive and deployment decisions. Record minor adjustments. For material scope, design, performance, dependency, compatibility, behaviour or acceptance changes, stop affected work, explain original and proposed approaches, seek approval and record outcome. Disclose discoveries even when the plan stands.

## Continuity

- Update the local plan at meaningful checkpoints before a possible context reset. Preserve completed work, evidence, discoveries, approval scope, deviations, unknowns and next steps.
- On resume compare authoritative records to actual files, outstanding changes, Git and test evidence. Resolve discrepancies first. Preserve unrelated contributions.
- Review requirements, defects, unresolved decisions and evidence before archiving. Use a short local status document only for multiple streams or handoff complexity. Never persist secrets, transcripts or internal deliberation.

## Related guidance

[Execution](implementation.md) · [Technology selection](../engineering/technology-selection.md) · [Documentation](documentation.md) · [Approval gates](../../AGENTS.md)
