# Ownership and resource lifetime

## Lifecycle

Name the owner, borrowers, transfers and release point for significant resources including files, connections, locks, memory, GPU handles, tasks, timers and subscriptions. Acquire late and release promptly after the last user, including asynchronous consumers. Prefer native scope-bound cleanup, context managers or explicit disposal. Handle partial initialisation, re-entry, interruption, cancellation and shutdown. Preserve the primary failure and report consequential cleanup failures.

Prefer exclusive ownership, borrowing or immutable sharing. Synchronise shared mutation. Avoid cycles and accidental retention through references, closures, subscriptions or background tasks. Use narrow inputs, snapshots, read-only views and structural sharing. Check nested aliases. Copy when isolation requires it. Keep existing valid resources until replacements are acquired and initialised.

## Bound growth

Set workload-specific limits for growing collections, queues, caches, logs, histories, workers and requests. Use backpressure, timeouts, cancellation, rotation and scoped cleanup. Obtain approval for performance budgets. Check consequential resource needs before committing where practical. Stream, chunk or process incrementally when useful. Require demonstrated benefit for pooling, preallocation or complex reuse.

## Resource pressure

Protect correctness, integrity and retention guarantees throughout. Adapt this order to the constrained resource. Restore temporarily degraded functionality when safe and capacity returns.

| Order | Action | Conditions |
|---|---|---|
| 1–2 | Release unused temporary buffers and completed task resources, then evict caches, thumbnails and intermediates | Release after last use. Evict only reconstructible contents. Pending work follows its cancellation contract. |
| 3–5 | Defer optional work, reduce concurrency or batch size, then switch algorithms | Automatic where safe with equivalent results. |
| 6 | Reduce interactive preview quality temporarily | Follow documented policy and disclose consequential changes. |
| 7 | Trim undo or redo history and recovery snapshots | Only within approved retention guarantees. |
| 8–9 | Reject unsafe new work with actionable guidance, then offer alternatives | Require informed consent for consequential compromises. Never reduce authoritative output quality, resolution, accuracy or completeness without explicit user consent. |
| 10 | Shut down under control | Last resort when continuation is unsafe. |

Never automatically discard unsaved edits, authoritative data or recovery originals, regardless of where stored.

## Verify

Test acquisition, partial initialisation, repeated use and release, replacement failure, cancellation, exhaustion, restoration, cleanup failure, leaks and shutdown. Measure sustained representative workloads where relevant. Distinguish intentional caching and retained capacity from leaks. Treat uncontrolled growth as a defect and disclose missing platform checks.

## Related guidance

[Concurrency](concurrency.md) · [Performance](performance.md) · [Failure and recovery](error-handling.md) · [Approval gates](../../AGENTS.md)
