# Library governance

Maintain this library under its own applicable engineering rules. The owner authorised initial authoring under [PLAN-0001](plans/PLAN-0001.md). This checkout is the source of truth. Only the approved global subtree ships, as defined by [ADR-0001](adr/0001-bundle.md).

## Local records

Use the [index](REQUIREMENTS.md) to find rules, ADRs for durable decisions, the [roadmap](../ROADMAP.md) for approved outstanding direction and the relevant active plan for execution and evidence. Distinguish conditional ideas from commitments. Read historical sections only for a specific question. Link decisions instead of duplicating them.

Keep plan IDs and paths stable. Mark plans Proposed, Approved, Active, Blocked, Completed, Superseded or Cancelled. Route active work from the local instructions and README. On resume verify actual state, authority and outstanding obligations independently. Old approvals and handoffs cannot authorise another operation.

At milestones and before release reconcile links, statuses, acceptance, checks and roadmap against Git and dated evidence. Unresolved mandatory work prevents completion. Link legitimate follow-ups to their owner. Archive in place, replace stale directions with outcomes and remove completed roadmap items.

## Boundaries and improvement decisions

| Evidence or need | Response |
|---|---|
| Universal principle, gate or reusable decision | Keep core authority in [the guide](../global/AGENTS.md) and detail in one routed standard. |
| Missing technology guidance | Research authoritative version-matched sources. Propose a language, framework, library, platform or specialist profile only when needed. |
| Document needed in a project | Instantiate the reusable template within project scope. Maintain that copy locally. |
| Local architecture, ADR, terminology, workaround, debt, exception, plan, approval, permissions, command, investigation or checkpoint | Keep it in the originating project. Never include private records, secrets, personal identifiers or real incident data in the payload. |
| Wrong decision, recurring cross-project problem, obsolete advice, contradiction or disproportionate cost | Propose a targeted correction, consolidation or removal. Resolve conflicts before affected work. |
| Isolated problem, stylistic preference or settled proposal | Address local issues locally. Reopen settled decisions only on material evidence, conflict or owner direction. |

Propose improvements proactively when justified. Before asking to promote a practice, explain the reusable problem with sanitised evidence, cross-project applicability, alternatives, interactions, risks, permission effects, upkeep and reading cost. Reuse synthetic examples. Never promote automatically.

## Change control

Obtain explicit approval before creating, editing, moving, renaming or retiring any global rule, profile or template, including editorial changes. A proposed rule, project task or accepted idea cannot authorise implementation. Bundle related named changes transparently. Identify every authority change separately. Never weaken safeguards for convenience. Record authority, scope and significant rationale locally.

| Kind | Evidence required |
|---|---|
| Editorial | Confirm meaning is unchanged. |
| Clarification or correction | Compare intended decisions before and after. |
| Compatible addition | Check applicability, interactions, discoverability and overhead. |
| Behavioural | Evaluate affected workflows, defaults, thresholds, compatibility and exceptions. |
| Breaking | Explain impact, migration, verification and rollback. |
| Authority | Identify affected permissions, consequences and retained protections explicitly. |
| Retirement | Identify consumers, replacements and affected links, routes and checks. |

Change the authoritative rule, [index](REQUIREMENTS.md), routes, inventory, templates, affected scenarios and validation together. Check specialist triggers against entry routes in both directions. Exercise representative cases and measure reading cost. Preserve stable IDs. Keep Mandatory, Default and Recommended distinct. Review the exact candidate under the [Git policy](../global/standards/workflow/git.md). Obtain independent review where supported and authorised. Seek separate owner acceptance and integration approval.

## Reading cost

Keep only core duties, gates and routing always applicable. Read workflow guidance by stage, engineering guidance by affected responsibility, specialist profiles by technology and templates when creating or substantially revising corresponding records. Reuse unchanged context. Recheck scope after changes, checkpoints or context loss. Leave historical discussions outside routine instructions.

For substantial revisions measure before and after sizes of the entry and affected common reading paths. Identify affected tasks, opportunities to consolidate or move detail, and the benefit of added text. Respect host limits. Avoid arbitrary per-document quotas. Report measurements separately from estimates of actual session cost.

## Bounded verification

Use the [verification strategy](TESTING.md). Structural checks cover inventory, links, syntax and IDs. Semantic review checks meaning, conflicts, approvals and compatibility. Scenario review derives decisions from guidance before comparing expectations. Runtime evaluation observes actual agents with synthetic projects, isolated environments and separately authorised resources. Anchor matches cannot establish compliance.

| Change | Minimum assessment |
|---|---|
| Editorial | Structure and meaning preservation |
| Clarification, engineering rule or template | Structure, semantics and affected scenarios including failures |
| Technology profile | Above plus authoritative technical validation |
| Approval boundary | Comprehensive affected cases and prioritised runtime evaluation where available |
| Installation tooling | Relevant reviews plus disposable integration, interruption and recovery tests |
| Major release | Full applicable verification and representative runtime evaluation where available |

Add regression scenarios for demonstrated reusable failures. Target reviews to real triggers, including material platform changes, new technologies and reading cost growth. Bound comprehensive reviews to approved cycles or major releases. Stop when approved requirements are accounted for, contradictions resolved, mandatory checks passed or gaps explicitly addressed under applicable gates, consequential findings resolved or escalated, records current and no material issue compromises the outcome. Report unresolved blockers honestly. Optional refinements do not restart the cycle.

## Version and deployment

Use [SemVer and release controls](../global/standards/workflow/releases.md) with VERSION. Editorial changes, clarifications and corrections restoring intent are patch candidates. Compatible additions, templates and profiles are minor. Incompatible workflows, permissions, discovery, deployment or removal of supported guidance require a major increment after stability. Apply development conventions before stability. Preserve history in Git. Obtain preparation approval before a bump. Snapshot tooling accepts numeric versions only.

Follow [installation and recovery](INSTALLATION.md). Default to versioned snapshots. Rehearse in disposable homes. Explicitly approve each live installation, update, rollback or development link for its source, target, mode, version and effects. Live link edits require both authoring and deployment approval. Never auto-update from a remote. Recommend relevant updates during maintenance. Require explicit approval for snapshot removal.

Preview, inspect for drift and preserve unrelated configuration. Retain a recoverable version when switching. Verify active contents and discovery after authorised deployment. Passing checks grants no integration, release or installation authority.
