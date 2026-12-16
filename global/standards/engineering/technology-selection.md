# Choosing a technology stack

Use for new projects or significant technology changes. Start with the intended outcome and constraints. Existing profiles, previous projects and personal familiarity confer no automatic preference.

## Mandatory proposal sequence

For a substantial project use the [assessment template](../../templates/TECHNOLOGY_ASSESSMENT.md). Complete these steps in order before implementation.

1. Capture objectives, workloads, target users and measurable success criteria.
2. Establish hard constraints such as Linux support, distribution, offline operation, costs and licensing.
3. Agree on the evaluation criteria that matter most. Explain trade-offs without inventing precision.
4. Identify all viable alternatives found for languages, frameworks and major libraries. Explain exclusions, including a lack of alternatives when applicable.
5. Justify each candidate with strengths, weaknesses, assumptions and version-matched sources. Credit genuine advantages over the eventual recommendation.
6. Compare using consistent criteria. Separate measured performance from estimates.
7. Only then recommend a stack tied to actual requirements. Explain what would change the decision.
8. Identify residual costs, portability limits and likely migration or maintenance risks.
9. Obtain explicit approval for the substantial stack and each significant dependency, possibly in one clearly scoped decision.
10. Preserve the rationale, alternatives and decision in a local ADR. Link consequential dependency records and implementation plans.

## Comparison dimensions

| Dimension | Evaluate |
|---|---|
| Fit | Domain primitives, safety, architecture and ability to meet actual workloads. |
| Lifetime cost | Simplicity, documentation, hiring or learning burden, sustainability, dependencies and licensing. |
| Delivery | Supported targets, packaging, runtime requirements, reproducible builds, updates and distribution. |
| Evidence | Tests, tooling, diagnostics, profiling, release stability and security support. |

## Exceptions and checks

Choose proportionately for small scripts and utilities. Explain material choices. Preserve existing stacks unless a change is justified and approved. Avoid extra languages without benefit. Linux is the default. Include Windows when warranted by distribution. Do not promise untested platform support.

Verify toolchains, critical package compatibility and platform constraints. If a profile is absent, research authoritative current guidance for the relevant versions and propose a reusable standard. Never write global profiles on project authority.

## Related guidance

[Dependency lifecycle](dependencies.md) · [Platform](../platforms/linux.md) · [Risk, scope and continuity](../workflow/planning.md) · [Approval gates](../../AGENTS.md)
