# Choosing a technology stack

Start with outcomes. Preserve established stacks. Familiarity, existing profiles and novelty confer no preference. Default to Linux. Plan Windows support when distribution warrants it. Never promise untested support.

## Decision matrix

| Context | Minimum response |
|---|---|
| Small disposable script / reusable utility | Choose autonomously, briefly justify reusable choices. |
| Standard standalone application | Compare viable options concisely and obtain approval. |
| Substantial application | Complete the [assessment](../../templates/TECHNOLOGY_ASSESSMENT.md), obtain approval and record a local ADR. |
| Designated experiment | Choose within approved scope and risk gates. Reassess before production. |
| Additional application language | Explain cumulative complexity and obtain approval. |
| Conventional supporting scripts or natural DSLs such as SQL | Choose autonomously within architecture, runtime, dependency and risk gates. |
| Framework or runtime replacement | Formal assessment and approval. For migration require approved plan and ADR including interoperability, compatibility, rollback and long-term benefit. |

## Assessment sequence

1. Define users, workloads, lifetime, outcomes and measurable success.
2. Establish mandatory constraints first, including targets, distribution, offline operation, licensing and cost.
3. Agree criteria before evaluating candidates. Rank Mandatory (disqualifying), Important (decision drivers), Desirable (tie-breakers). Prefer qualitative ratings. Use numerical weights only for meaningful measurements or explicit priorities.
4. Identify all realistic combinations of languages, runtimes, frameworks, key libraries, build, test and distribution tools. Explain exclusions and absent alternatives. No quotas.
5. Assess strengths, costs and limitations consistently. Check domain fit, safety, maturity, support, diagnostics, security, documentation, learning, performance, packaging, portability, reproducibility and maintenance. Prefer fewer languages and runtimes. Avoid adding one for isolated convenience.
6. Distinguish measured, documented, estimated and unknown claims. Verify versions, platforms, toolchains and critical package compatibility against authoritative sources. Recommend a benchmark or prototype for consequential uncertainty and validate before relying on the claim.
7. Only then recommend. Explain ties to criteria, competing advantages and what could change the decision.
8. Disclose residual costs, migration risks and trade-offs.
9. Secure required stack and significant dependency approvals, optionally bundled by name.
10. Preserve substantial rationale and significant dependency decisions in linked local ADRs and plans. Propose missing researched profiles separately for approval.

## Related guidance

[Dependency lifecycle](dependencies.md) · [Platform](../platforms/linux.md) · [Risk, scope and continuity](../workflow/planning.md) · [Approval gates](../../AGENTS.md)
