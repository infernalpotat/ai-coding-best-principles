# Concurrency and asynchronous operations

Prefer simple ordered execution for short work. Justify overlap by responsiveness, throughput or isolation. Use existing models where safe and prefer native structured concurrency. Consult before adding pools, runtimes, complex lock-free algorithms or changing guarantees. Require approval and a local ADR for new project-wide models and significant runtimes.

## Choose semantics before scheduling

Define duplicate, overlap, ordering and conflict policies per operation.

| Operation | Default |
|---|---|
| Interactive preview or search | Latest valid request wins. Debounce searches. Discard obsolete results. |
| Equivalent reads | Coalesce where callers, inputs and freshness requirements permit. |
| Independent I/O or calculations | Bound concurrency, timeouts and queues. Apply backpressure. Benchmark CPU parallelism against coordination cost and budgets. |
| Ordered or explicit commands | Sequence or queue as required. Honour each accepted command under its completion and cancellation contract. |
| Saves to one destination | Serialise or coordinate writes to prevent stale overwrites. Coalesce redundant autosaves only while preserving the latest unsaved state. |
| Concurrent edits | Synchronise, assign exclusive ownership or detect version conflicts explicitly. |
| Blocking UI or long-running work | Use a managed worker or asynchronous path. Avoid monopolising interactive execution or shared resources. Expose progress and cancellation where practical. |
| Background maintenance | Bound and prioritise work. Support cancellation. |

Where results can race, check the current generation or state version and publish in one atomic step. Cancellation does not prove completion. Preserve accepted commands and committed state. Respect commit boundaries and report actual outcomes.

## Ownership and shutdown

Give consequential tasks an owner responsible for completion, errors, cancellation and shutdown. Avoid untracked work. Detachment requires explicit ownership transfer to a longer-lived supervisor. Stop accepting work on shutdown, finish or cancel safely, observe failures and wait for last use before releasing resources.

Prefer independent tasks, then immutable sharing, ownership transfer, messaging, established synchronisation and finally justified lock-free designs. Keep locks short and consistently ordered. Avoid external callbacks under locks. Explicitly justify blocking or awaiting while locked.

## Verify

Document substantial operations’ lifecycle, ordering, progress, cancellation, shared data, synchronisation and failure contracts. Review re-entrancy, priority inversion, contention, starvation and deadlocks. Test out-of-order completion, races, lost updates, duplicates, cancellation around commit, disposal and shutdown. Prefer deterministic schedulers, barriers and controlled clocks. Supplement with stress and race tools where supported. Keep reproducible traces free of user data.

## Related guidance

[Resource lifecycle](resource-management.md) · [Failure and recovery](error-handling.md) · [Performance](performance.md) · [Approval gates](../../AGENTS.md)
