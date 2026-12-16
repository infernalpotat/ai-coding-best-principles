# Requirements index

This register preserves the decisions approved in the design discussion on 2026-12-15. Each heading links to the owner of the detailed rule. Use the ID to trace decisions through implementation, scenarios and review. The summaries are navigation aids. Amend the owner and index together under the global approval policy.

See [PLAN-0001](plans/PLAN-0001.md) for delivery and verification evidence. The [decision scenarios](../tests/scenarios/decisions.json) illustrate 16 cases where an agent must exercise judgment.

## [Governance and consent](../global/AGENTS.md)

| ID | Approved outcome |
|---|---|
| GOV-001 | Keep universal instructions and approval gates central. Classify rules as Mandatory, Default, or Recommended. |
| GOV-002 | Apply scoped exceptions and resolve conflicts by priority. Pause for unresolved conflicts. |
| GOV-003 | Require explicit approval to create, change, rename or remove global standards and templates. Separate deployment approval. |
| GOV-004 | Use documented, scoped approvals across sessions. Bundle only named decisions and renew on material change. |
| GOV-005 | Protect independent permission, publication, data destruction, integration and history boundaries. |
| GOV-006 | Route by trigger and version. Research missing guidance and propose additions without installing them. |
| GOV-007 | Keep project information local. Propose sanitised cross-project improvements only. |
| GOV-008 | Investigate before asking. Distinguish questions, requests, informed decisions and unresolved product choices. |
| GOV-009 | Exercise independent judgment. Challenge decisions consistently and reopen only with material evidence. |
| GOV-010 | Report meaningful milestones, advice, assumptions, limitations and immediate risks. Correct own mistakes. |
| GOV-011 | Review the full changeset against a Definition of Done and report evidence and actual completion status. |

## [Risk, scope and continuity](../global/standards/workflow/planning.md)

| ID | Approved outcome |
|---|---|
| PLAN-001 | Assign Small, Standard or Substantial complexity independently from Low through Critical risk. Consult before lowering either. |
| PLAN-002 | Plan proportionately. Persist and approve substantial plans, criteria, alternatives, risks, phases and commit boundaries. |
| PLAN-003 | Record checkpoints, deviations, review findings and results. Approve significant deviations before proceeding. |
| PLAN-004 | Distinguish required, supporting, opportunistic and unrelated work. Preserve worthwhile proposals without expanding scope. |
| PLAN-005 | Resume from verified state. Reconcile documented progress with actual changes and authority. |
| PLAN-006 | Specify significant operations’ success, failure, cancellation, recovery and partial completion contracts. |

## [Technical debt](../global/standards/quality/technical-debt.md)

| ID | Approved outcome |
|---|---|
| DEBT-001 | Require prior, specific approval to introduce debt, including rationale, consequences and avoidance alternatives. |
| DEBT-002 | Never expand accepted debt without renewed approval. Record discovered or approved debt locally and maintain its lifecycle. |
| DEBT-003 | Limit opportunistic improvements and consult before substantial cleanup. Treat critical verification gaps as debt. |

## [Technology selection](../global/standards/engineering/technology-selection.md)

| ID | Approved outcome |
|---|---|
| TECH-001 | Assess requirements first, compare viable alternatives fairly with justification, recommend last, approve substantial stacks and record an ADR. |
| TECH-002 | Allow proportionate autonomous small-tool choices. Preserve established stacks and consult on migrations. |
| TECH-003 | Default to Linux and plan Windows support when warranted. Avoid technology bias or speculative portability. |

## [Code organisation](../global/standards/engineering/coding-principles.md)

| ID | Approved outcome |
|---|---|
| CODE-001 | Prefer 100 production SLOC, soft limit 150. Review at 151 and 251, justify from 401, consult from 600 for substantial expansion. |
| CODE-002 | Require architectural review and approval for substantial expansion from 1000. Apply gates to new files and threshold crossings. |
| CODE-003 | Use principle-based function, parameter and inheritance evaluation. Review nesting at 4, justify at 5 or more. |
| CODE-004 | Apply strict DRY with semantic exceptions and independent SSOT. Guard against over-fragmentation. |
| CODE-005 | Use KISS, SLAP and YAGNI with approved roadmap context. No speculative infrastructure. |
| CODE-006 | Prefer domain types and clear options over primitive obsession, ambiguous flags and context bags. |
| CODE-007 | Prohibit magic numbers and strings with semantic exceptions. Keep named values with their owner. |
| CODE-008 | Prefer immutable transformations, pure functions and controlled mutation. Guard nested mutable data and copying costs. |
| CODE-009 | Prefer explicit dependencies, significant conversions and idiomatic type visibility. Justify implicit mechanisms. |
| CODE-010 | Apply least astonishment, pragmatic CQS and explicit observable effects. Consult and record an ADR for CQRS. |

## [Architecture](../global/standards/engineering/architecture.md)

| ID | Approved outcome |
|---|---|
| ARCH-001 | Organise by purpose with inward dependencies, explicit ownership and automated boundary enforcement. |
| ARCH-002 | Require cohesive SRP, evidence-driven OCP, mandatory LSP and ISP objectives and DIP at established boundaries. |
| ARCH-003 | Prefer composition, consumer-defined contracts and explicit injection. Consult on injection frameworks and record an ADR. |
| ARCH-004 | Apply least knowledge and Tell, Don’t Ask without forwarding layers. Prefer read-only and narrow visibility. |
| ARCH-005 | Use direct commands and independent notifications. Document architectural communication patterns. |
| ARCH-006 | Preserve external and designated contracts. Require approval for breaking changes affecting existing data and a migration and recovery plan. |
| ARCH-007 | Document substantial architecture with diagrams and local ADRs. Respect accepted decisions. |
| ARCH-008 | Separate pure computation and effects where useful. Review recurring exceptions to substitutability. |

## [Vocabulary](../global/standards/engineering/naming-conventions.md)

| ID | Approved outcome |
|---|---|
| NAME-001 | Prioritise mandatory semantics and idiomatic conventions. Apply PascalCase, camelCase and SCREAMING_SNAKE_CASE fallbacks. |
| NAME-002 | Prefer semantic consistency, units and domain terminology. Maintain local glossary for substantial work. |

## [Failure and recovery](../global/standards/engineering/error-handling.md)

| ID | Approved outcome |
|---|---|
| ERR-001 | Fail fast on invariant failures, recover anticipated errors deliberately, preserve causes and always retain originals during recovery. |
| ERR-002 | Use bounded safe retries, explicit fallbacks, structured errors and actionable reporting. |
| ERR-003 | Prefer atomic operations and valid states by construction. Validate boundaries and contractually define harmless input corrections. |
| ERR-004 | Provide bounded local diagnostics by default for substantial standalone apps. Document and redact. Remove temporary instrumentation. |

## [Configuration](../global/standards/engineering/configuration.md)

| ID | Approved outcome |
|---|---|
| CONF-001 | Coordinate configuration centrally with domain ownership. Separate preferences, state and derived data. Restrict mutable globals. |
| CONF-002 | Approve new user-facing settings. Document precedence and inspect effective values safely. Isolate environments. |
| CONF-003 | Version evolving persistent schemas independently. Incrementally validate lossless migrations, preserve originals and unknown fields, approve retirement. |

## [Dependency lifecycle](../global/standards/engineering/dependencies.md)

| ID | Approved outcome |
|---|---|
| DEP-001 | Evaluate need, provenance, security, licences, maintainability, fit, footprint, coupling and privacy for all dependency types. |
| DEP-002 | Require approval and an ADR for every significant dependency. Disclose additions and record meaningful decisions. |
| DEP-003 | Use ecosystem lock and integrity controls. Isolate maintenance and approve major or consequential upgrades. |
| DEP-004 | Monitor direct and indirect risks. Generate SBOMs for substantial distributed products where supported. |

## [Performance](../global/standards/engineering/performance.md)

| ID | Approved outcome |
|---|---|
| PERF-001 | Consider measured frequency, complexity, locality, appropriate data structures and tuning costs. |
| PERF-002 | Approve budgets and revisions. Establish reproducible before/after benchmarks, investigate regressions and record trade-offs. |
| PERF-003 | Justify caches and test consistency. Require approval and an ADR for consequential caching infrastructure. |

## [Resource lifecycle](../global/standards/engineering/resource-management.md)

| ID | Approved outcome |
|---|---|
| RES-001 | Define ownership, cleanup and bounded growth. Test significant lifecycles, exhaustion and recovery. |
| RES-002 | Protect data, undo retention and output fidelity when degrading. Prefer borrowing and bounded reuse. |

## [Concurrency](../global/standards/engineering/concurrency.md)

| ID | Approved outcome |
|---|---|
| CONC-001 | Justify parallelism, prefer structured task ownership, control shared state and document shutdown. |
| CONC-002 | Test cancellation, races and stale results. Require approval and ADR for new project-wide models. |

## [Security and privacy](../global/standards/engineering/security.md)

| ID | Approved outcome |
|---|---|
| SEC-001 | Assess substantial projects and deepen review for high risk. Default to least privilege and local-first processing. |
| SEC-002 | Approve new privileges, sensitive access and external transmission. Require opt-in for optional analytics, telemetry and crash reports. |
| SEC-003 | Protect secrets, scan Git where supported, report suspected exposure immediately and suspend affected operations. |
| SEC-004 | Protect filesystem boundaries, preserve user work and limit deletion and installation authority. |
| SEC-005 | Enforce applicable automated checks and severity gates. Require approval for suppressions, weakening and time-bound risk exceptions. |

## [Accessibility and localisation](../global/standards/engineering/user-interfaces.md)

| ID | Approved outcome |
|---|---|
| UX-001 | Require accessible fundamentals, target WCAG 2.2 AA on web, follow platform guidance and disclose gaps. |
| UX-002 | Use Unicode and stable representations. Prefer localisation-ready design, native resources where suitable and approved language support. |

## [Testing](../global/standards/quality/testing.md)

| ID | Approved outcome |
|---|---|
| TEST-001 | Use TDD by default, independent behavioural oracles, appropriate test types and property-based tests where suitable. |
| TEST-002 | Prefer real components, use justified boundary doubles and share consequential contract tests. |
| TEST-003 | Use hybrid organisation, readable DAMP tests, deterministic isolation and meaningful names. |
| TEST-004 | Measure test SLOC separately. Double production thresholds, including consultation at 1200 and review at 2000. |
| TEST-005 | Protect regressions, characterise refactors, require approval to remove critical coverage. |

## [Verification](../global/standards/quality/verification.md)

| ID | Approved outcome |
|---|---|
| VER-001 | Require critical 95% line and 90% branch coverage where applicable, plus all critical behaviours or explicit exception. |
| VER-002 | Recommend 90% line and 85% branch on changes. Monitor overall and component targets and ratchet legacy baselines. |
| VER-003 | Automate applicable checks behind a standard command. Zero warnings on new projects and no new warnings on existing work. |
| VER-004 | Investigate baselines and prohibit gaming. Preserve tests, disclose unavailable verification and justify alternatives. |

## [Self-review and completion](../global/standards/quality/code-review.md)

| ID | Approved outcome |
|---|---|
| REV-001 | Review actual changes independently of implementation reasoning. Report concise compliance evidence and unresolved risks. |
| REV-002 | Use independent AI review for substantial work and PRs where supported and authorised. Preserve human approval. |
| REV-003 | Distinguish Complete, Implemented with incomplete verification, Partially complete and Blocked. |

## [Execution](../global/standards/workflow/implementation.md)

| ID | Approved outcome |
|---|---|
| IMPL-001 | Surface significant findings, avoid speculation and continue independent authorised work during consultation. |
| IMPL-002 | Use verified checkpoints and scoped corrections. Protect prior work and avoid unrelated churn. |

## [Investigation](../global/standards/workflow/debugging.md)

| ID | Approved outcome |
|---|---|
| BUG-001 | Confirm non-trivial root causes, establish regression protection and distinguish containment. |
| BUG-002 | Reassess after three failed corrections. Persist complex, unresolved or multi-session investigations. |

## [Documentation](../global/standards/workflow/documentation.md)

| ID | Approved outcome |
|---|---|
| DOC-001 | Use explanatory comments and tracked TODOs. Document public and shared internal interfaces proportionately. |
| DOC-002 | Scale local documents to complexity. Use Git for history, no separate changelog. Maintain a single authority per fact. |
| DOC-003 | Assess impact on every change. Audit at milestones, releases, major architecture changes and substantial discrepancies. |
| DOC-004 | Maintain plans and conditional status summaries. Follow issue tracker and local backlog boundaries. |
| DOC-005 | Require architecture overview diagrams, record supersession and prefer testable text diagrams. |

## [Git](../global/standards/workflow/git.md)

| ID | Approved outcome |
|---|---|
| GIT-001 | Preserve initial index and worktree. Use separate worktrees for independent concurrent AI edits. |
| GIT-002 | Allow verified coherent incremental commits. Preserve unfinished work uncommitted unless approved. |
| GIT-003 | Use scoped Conventional Commits, meaningful bodies and direct record references. Follow repository exceptions. |
| GIT-004 | Use main/develop and task branches with approved squash integration. Isolate standalone fixes. |
| GIT-005 | Require authorised remote scope or per-push approval. Protect permissions, published history and destructive actions. |

## [Pull requests](../global/standards/workflow/pull-requests.md)

| ID | Approved outcome |
|---|---|
| PR-001 | Create PRs following authorised pushes. Provide verification, risk, scope and focused review guidance. |
| PR-002 | Require fresh user approval after implementation changes. Squash into develop only after approval and checks. |

## [Releases](../global/standards/workflow/releases.md)

| ID | Approved outcome |
|---|---|
| REL-001 | Require SemVer, authoritative versions and annotated stable tags. Prepare releases only when authorised. |
| REL-002 | Preserve ancestry into main. Approval covers merge and tag, publication requires separate authorisation. |

## [Platform](../global/standards/platforms/linux.md)

| ID | Approved outcome |
|---|---|
| LIN-001 | Use idiomatic Linux paths, reproducible user-local setup and explicit platform validation. |

## [Library governance](../docs/GOVERNANCE.md)

| ID | Approved outcome |
|---|---|
| LIB-001 | Keep deployable instructions separate from repository guidance. Maintain global templates and defer technology profiles. |
| LIB-002 | Verify structural requirements and behavioural scenarios. Version installs, support rollback and optional development links. |
| LIB-003 | Require separate approval before global deployment and preserve unrelated configuration. |
