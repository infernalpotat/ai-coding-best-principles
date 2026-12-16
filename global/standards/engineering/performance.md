# Performance, measurement and caching

Apply during architecture, tuning and efficiency-sensitive changes. Protect correctness, safety and user data throughout.

## Match evidence to the work

Design for credible workloads and execution frequency without speculative scale. Consider time and space complexity, locality, collection sizes, ordering and access patterns. Reject changes that compromise correctness or data integrity. Record unrelated opportunities separately. Theoretical inefficiency alone is insufficient evidence of debt.

| Class | Decision and evidence |
|---|---|
| Fundamental efficiency | Use judgment. Prefer equally clear, more efficient algorithms and structures. Remove obvious repeated calculations, sorting, copies, allocations or I/O safely. Verify behaviour. No benchmark required for simple low-risk improvements. |
| Structural optimisation | Justify indexing, batching, streaming or incremental updates against workload and memory needs. Check repeated queries, nested scans, unbounded recursion, growing strings and redundant full reprocessing. Small inputs may favour simple scans. |
| Targeted optimisation | Profile suspected bottlenecks first. Compare alternatives and produce reproducible before-and-after measurements for confirmed hot paths. |
| Specialised optimisation | Require representative measurements, alternatives and risk analysis for substantial complexity such as pooling, custom memory layouts, SIMD, unsafe code or parallelisation. Obtain approval and an ADR for material architecture changes. |

## Budgets and regressions

Obtain approval before setting, changing or removing budgets. In [local performance records](../../templates/PERFORMANCE.md) specify targets, hardware, representative workloads and commands for critical or performance-sensitive work. Document consequential choices, trade-offs, assumptions and when to reconsider.

Verify correctness. Compare equivalent optimised builds, stable environments and comparable cache states. Use appropriate warm-up, repetitions and percentiles. Disclose variability and missing measurements. Distinguish predictions from measured gains. Require meaningful demonstrated benefit for extra complexity or reduced clarity. Prefer reverting isolated optimisations whose gains are within noise or immaterial.

Assess absolute, relative and cumulative change, frequency, user impact, budget, variation and competing resource costs. Automate critical workload regression checks when reliable. Consult on significant regressions even within budget. Block completion for reproducible violations pending correction or explicit acceptance. Evaluate accepted compromises as debt.

## Caches and verification

Cache when expensive reuse is demonstrated or clearly identifiable and correctness is manageable. Define owner, authoritative source, key inputs, invalidation, freshness, capacity, eviction, release, concurrency, fallbacks and test plan. Seek approval and an ADR for consequential shared, architectural or resource commitments. Rebuilds must preserve authoritative data. Undo, unsaved edits and pending transactions require explicit state management.

Test cached versus uncached behaviour, input changes, invalidation and stale completion, limits, eviction and failures for behaviourally significant caches. Measure benefit and retention where consequential.

## Related guidance

[Resource lifecycle](resource-management.md) · [Concurrency](concurrency.md) · [Verification](../quality/verification.md) · [Approval gates](../../AGENTS.md)
