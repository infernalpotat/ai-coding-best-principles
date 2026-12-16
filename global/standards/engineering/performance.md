# Performance, measurement and caching

Apply during architecture, tuning and efficiency-sensitive changes. Protect correctness, safety and user data throughout.

## Default choices

| Context | Decision |
|---|---|
| Ordinary work | Prefer the simpler efficient approach. Remove obvious duplicate computation, copies, allocations and unnecessary I/O. |
| Potential scaling issue | Consider time and space complexity, data locality, collection size and execution frequency. Compare iteration, indexing, ordering and memory needs. |
| Repeated searches, nested loops or repeated queries | Evaluate indexing, precomputation or batching. Small data may favour a simple scan. |
| Hot path | Define workloads early. Measure practical effects of changes on all relevant metrics. |
| Unrelated opportunity | Record a useful proposal. Theoretical inefficiency alone does not establish debt. |

Review redundant sorting, cloning, unbounded recursion, growing strings, excessive intermediates and full processing after local edits. Prefer hoisting invariants, reuse, batching and incremental updates when sufficient. Require evidence for substantial complexity such as specialised layouts, pooling, unsafe optimisations or parallel execution.

## Budgets and evidence

For performance-sensitive projects and critical operations obtain approval before creating, relaxing or removing budgets. Use [local performance documentation](../../templates/PERFORMANCE.md) for approved targets, hardware, representative workloads and commands.

Baseline, profile, identify the bottleneck, compare alternatives, verify correctness, repeat measurements and disclose all consequential trade-offs. Use equivalent optimised builds, stable environments, sufficient repetitions, appropriate warm-up and percentiles. Investigate noise. Never equate theoretical improvement with measured gains. Reconsider isolated unsuccessful optimisations.

Block completion for reproducible budget violations until fixed or explicitly accepted. Consult on significant regressions even inside budget. Disclose unavailable measurements and evaluate accepted compromises as debt.

## Caches and verification

Cache when expensive reuse is demonstrated or clearly identifiable and correctness is manageable. Define owner, authoritative source, key inputs, invalidation, freshness, capacity, eviction, release, concurrency, fallbacks and test plan. Seek approval and an ADR for consequential shared, architectural or resource commitments. Rebuilds must preserve authoritative data. Undo, unsaved edits and pending transactions require explicit state management.

Test cached versus uncached behaviour, input changes, invalidation and stale completion, limits, eviction and failures for behaviourally significant caches. Measure benefit and retention where consequential.

## Related guidance

[Resource lifecycle](resource-management.md) · [Concurrency](concurrency.md) · [Verification](../quality/verification.md) · [Approval gates](../../AGENTS.md)
