# Project documentation

Assess impact on every implementation. Update affected records with the code before completion. Follow an established local system and keep one authority per fact. Use [templates](../../templates/README.md) to fill real gaps. Avoid empty boilerplate. Maintain history in Git, without a separate changelog.

## Proportionate local set

These are production requirements. For [disposable experiments](planning.md), record local scope, safeguards and consequential decisions with minimal supporting documentation.

| Scope | Documents |
|---|---|
| All | README with purpose, usage and proportionate setup. Track meaningful debt, decisions and work as needed. |
| Standard | Prefer local AGENTS, architecture and development and test guidance. Add domain and operational material as warranted. |
| Substantial | Maintain local AGENTS, README, approved roadmap, glossary, architecture overview, diagrams, ADRs, development, testing, diagnostics and substantial plans. Document justified consolidations. |
| Conditional | Performance budgets, migration guides, protected security records, backlog, investigations, specialised diagrams, release or user guidance and navigation for concurrent work. |

Local AGENTS routes to durable conventions, constraints and commands. Architecture describes current responsibilities, permitted dependencies, data and state flow, communication, resources, concurrency, persistence and extensions. Use these views proportionately. Prefer versioned Mermaid in Markdown or suitable local alternatives. Combine clear views, link complex subsystems and distinguish implementation from proposals. Label dependency direction separately from runtime calls and data flow.

| Views | Small | Standard | Substantial |
|---|---|---|---|
| System context, components and dependencies | README summary and boundaries as useful | Recommend overview diagram, responsibilities and boundaries | Require overview, diagram, responsibilities and boundaries |
| Runtime workflows, data flow, state and lifecycle, deployment | Optional | Where warranted | Require diagrams for complex workflows, consequential data flows, complex state machines and complex deployments |

Apply risk and ADR duties at every size. Check architectural drift at milestones, after major changes and before production release.

## Ownership

- Preserve decision rationale, date, alternatives, consequences and reconsideration in [ADRs](../../templates/ADR.md). Propose, accept, reject, deprecate or supersede. Cross-link replacement and prior record. Update the current overview.
- Roadmap means approved direction. Track active execution in local plans and archive completed records. Use the existing tracker only with authority, otherwise a local backlog for worthwhile proposals. Promotion requires approval.
- Keep ongoing issues in a debt register, investigations in local records, and glossary terms in one place. Optional status points to active work and decisions without duplicating history. Keep project data local.
- Explain non-obvious rationale, invariants, unsafe assumptions, optimisation evidence, compatibility and tracked compromises in code. Link every actionable TODO or FIXME to a local issue, plan or debt entry. No stale commented-out code, conversational notes or redundant narration.
- Document all public and shared internal interfaces with idiomatic tools. Be concise for obvious cases. Cover applicable units, preconditions, results, errors, side effects, costs, safety, lifecycle, deprecation and examples. Generate references from source where supported.

## Verify

Check links, commands, examples, markup, diagrams, interface coverage and references where possible. Investigate conflicts before rewriting documentation. Confirm authority before changing intended contracts. Audit at significant milestones, before release, after major architecture changes and on material discrepancies. Use Git for freshness, meaningful event dates for decisions.

## Related guidance

[Risk, scope and continuity](planning.md) · [Technical debt](../quality/technical-debt.md) · [Self-review and completion](../quality/code-review.md) · [Approval gates](../../AGENTS.md)
