# Choosing a technology stack

Start with outcomes. Preserve established stacks. Familiarity, existing profiles and novelty confer no preference. Default to Linux. Plan Windows support when distribution warrants it. Never promise untested support.

## Decision matrix

Assess the decision in scope at the highest applicable level. Increase depth for material uncertainty or consequences. Operational risk and approval gates apply independently.

| Level | Trigger | Response |
|---|---|---|
| 0 · Reuse | Suitable established stack or compatible maintenance | Reuse verified decisions. Run applicable dependency checks. |
| 1 · Lightweight | Small utility, supporting script, conventional domain language such as SQL or designated experiment | Briefly justify fit, constraints and meaningful alternatives where useful. Choose within authority. Reassess before production. |
| 2 · Comparative | Standard standalone application, extra application language, meaningful new ongoing support obligation or materially different viable trade-offs | Compare credible options against priorities. Explain cumulative costs. Obtain approval for standalone choices and extra languages and apply all other gates. |
| 3 · Formal | Any substantial production stack selection, language, framework or runtime replacement, major migration, high replacement or migration cost, significant coupling or other consequential architectural technology choice | Complete the [assessment](../../templates/TECHNOLOGY_ASSESSMENT.md), obtain approval and record an ADR. Migrations require an approved plan covering interoperability, compatibility, recovery and long-term benefit. |

Assess new runtime and deployment effects. Resolve licensing uncertainty before adoption. Obtain representative measurements for decisive performance claims where practical. Investigate or consult on material unknowns before commitment.

At every level, including experiments, verify unfamiliar, changing, uncertain or consequential claims. Where guidance is missing use authoritative version-matched sources and apply verified conventions. Propose referenced profiles for substantial or recurring needs when benefits justify upkeep. Obtain approval before authoring.

Reuse applicable evidence across sessions. Recheck affected criteria when requirements, support, versions, costs, risks or evidence change. Record level and rationale locally when approval, verification or maintenance is affected.

## Assessment sequence

Use all steps for formal selection. Condense for comparative decisions. For consequential choices always present credible alternatives and reasoning before recommending, even if only one survives mandatory constraints.

1. Define users, workloads, lifetime, outcomes and measurable success.
2. Establish mandatory constraints first, including targets, distribution, offline operation, licensing and cost.
3. Agree criteria before evaluating candidates. Rank Mandatory (disqualifying), Important (decision drivers), Desirable (tie-breakers). Prefer qualitative ratings. Use numerical weights only for meaningful measurements or explicit priorities.
4. Identify all realistic combinations of languages, runtimes, frameworks, key libraries, build, test and distribution tools. Explain exclusions and absent alternatives. No quotas.
5. Assess strengths, costs and limitations consistently. Check domain fit, safety, maturity, support, diagnostics, security, documentation, learning, performance, packaging, portability, reproducibility and maintenance. Prefer fewer languages and runtimes. Avoid adding one for isolated convenience.
6. Distinguish measured, documented, estimated and unknown claims. Verify versions, platforms, toolchains and critical package compatibility against authoritative sources. Recommend a benchmark or prototype for consequential uncertainty and validate before relying on the claim.
7. Only then recommend. Explain ties to criteria, competing advantages and what could change the decision.
8. Disclose residual costs, migration risks and trade-offs.
9. Secure required stack and significant dependency approvals, optionally bundled by name.
10. Preserve substantial rationale and significant dependency decisions in linked local ADRs and plans.

## Related guidance

[Dependency lifecycle](dependencies.md) · [Platform](../platforms/linux.md) · [Risk, scope and continuity](../workflow/planning.md) · [Approval gates](../../AGENTS.md)
