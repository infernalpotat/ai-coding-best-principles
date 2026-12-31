# Project documentation

Assess impact on every implementation. Update affected records with the code before completion. Keep one authority per fact and history in Git without a separate changelog.

Follow established project conventions and reuse suitable local documents. For missing documentation, prefer a direct link from the relevant specialist standard. Otherwise, select by purpose from `templates/` beside the resolved global `AGENTS.md`. Adapt a suitable template locally. If none fits, write the needed documentation using project conventions. Omit irrelevant sections and avoid empty boilerplate.

Read only relevant templates. Their presence creates no documentation duty. When changing templates or links, verify each destination is the intended template. Report mismatches and obtain approval before editing global originals.

## Progressive disclosure

| Context | Read |
|---|---|
| Essential | Applicable instructions, overview, constraints and verification commands when establishing context. |
| Active | Relevant plans, pending decisions, applicable ADRs and open debt before related work. |
| Specialist | Architecture, subsystem, diagnostic, performance and technology details as needed. |
| Historical context | Only specific completed plans, closed debt, resolved investigations or superseded decisions needed to explain history or recover rationale. |

Keep local AGENTS concise. Split growing material into cohesive topics. Link short summaries to authoritative sources. Avoid bulk archive reads. Neither a separate index nor a numerical word limit is required.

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

Preserve stable IDs, links, decision rationale and resolution evidence. Archive logically by status or maintain references when moving files. Never delete decision records just to reduce context. Keep private project data local.

| Record | Lifecycle |
|---|---|
| Plans and investigations | Keep progress, hypotheses and evidence current. Archive after verified completion with outcome and resolution. |
| [ADRs](../../templates/ADR.md) | Preserve dates, alternatives, consequences and reconsideration. Propose, accept, reject, deprecate or supersede. Cross-link replacements and prior decisions. |
| Architecture and glossary | Reflect implementation and authoritative terminology. Retire obsolete terms where compatibility permits. |
| Debt | Maintain open issues and preserve closure evidence locally. |
| Roadmap and backlog | Keep only approved direction on the roadmap. Remove completed items once recorded. Use authorised trackers or a local backlog for proposals. Promotion needs approval. |
| Optional status | Link current work and decisions. Replace obsolete status and operational instructions. Preserve history in Git. |

## Code and interfaces

- Explain non-obvious rationale, invariants, unsafe assumptions, optimisation evidence, compatibility and tracked compromises in code. Link every actionable TODO or FIXME to a local issue, plan or debt entry. No stale commented-out code, conversational notes or redundant narration.
- Document all public and shared internal interfaces with idiomatic tools. Be concise for obvious cases. Cover applicable units, preconditions, results, errors, side effects, costs, safety, lifecycle, deprecation and examples. Generate references from source where supported.

## Verify

Check links, commands, examples, markup, diagrams, interface coverage and references where possible. Investigate conflicts before rewriting documentation. Confirm authority before changing intended contracts. Audit at significant milestones, before release, after major architecture changes and on material discrepancies. Use Git for freshness, meaningful event dates for decisions.

## Related guidance

[Risk, scope and continuity](planning.md) · [Technical debt](../quality/technical-debt.md) · [Self-review and completion](../quality/code-review.md) · [Approval gates](../../AGENTS.md)
