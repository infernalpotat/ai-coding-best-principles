# Concurrency and asynchronous operations

Use when work can overlap, block an interactive operation or execute in parallel.

## Decisions

| Work | Default |
|---|---|
| Short or inherently ordered | Synchronous execution with explicit order. |
| Blocking UI work | Move to an established asynchronous path or managed worker. |
| Independent I/O | Bound concurrency. Respect timeouts, backpressure and resource limits. |
| CPU-intensive work | Benchmark parallelism against coordination cost and approved budgets. |
| Background work | Prefer owner-scoped tasks with observable completion and cancellation. |

Use existing models where safe. Consult before adding pools, runtimes, complex lock-free algorithms or changing guarantees. Approve and document new project-wide models and significant runtimes in an ADR.

## Mandatory contracts

Document ownership, lifetime, ordering, shared data, synchronisation, error propagation, cancellation boundaries, progress and shutdown for substantial operations. Require observation of failures. Prefer independent tasks, immutable data, transfer and messaging before shared mutation. Use established primitives, short lock scopes, consistent ordering and explicit exceptions for blocking or awaiting under a lock. Avoid external callbacks while holding locks.

Check generation, request or state versions before publishing. A delayed first preview must never overwrite the latest selection. Cancellation alone may race completion. Stop obsolete tasks safely, preserve atomic transitions after commit begins and coordinate release during shutdown.

## Verify

Exercise out-of-order completion, simultaneous changes, lost updates, duplicates, starvation, deadlocks, contention, cancellation before and during commit, owner disposal and shutdown. Prefer deterministic scheduling, barriers and controlled clocks. Supplement with stress and race tools where supported. Preserve reproducible traces without user data.

## Related guidance

[Resource lifecycle](resource-management.md) · [Failure and recovery](error-handling.md) · [Performance](performance.md) · [Approval gates](../../AGENTS.md)
