# Ownership and resource lifetime

Apply to buffers, files, connections, GPU handles, queues, tasks, subscriptions, locks, timers, temporary storage and caches.

## Mandatory lifecycle

Identify who acquires, owns, borrows, transfers and releases each significant resource. Account for initialisation failure, interruption, cancellation, asynchronous consumers, shutdown and re-entry. Prefer scope-bound native cleanup, context managers or explicit disposal. Garbage collection alone does not define all external resource lifetimes.

Prefer local/exclusive ownership, then borrowing or immutable sharing. Synchronise shared mutation explicitly. Avoid hidden ownership, cycles and extending lifetimes inadvertently. Prefer narrow inputs. Copy when independent state, isolation or safety requires it. Consider structural sharing, snapshots, read-only views and owned working buffers. Check nested mutable references.

## Bound growth

| Resource | Strategy |
|---|---|
| Caches, logs and temporary artifacts | Evict reconstructible data, rotate and clean up scoped resources. |
| Queues, workers and network requests | Apply capacity, backpressure, time limits and cancellation. |
| History and recovery | Agree retention and budgets. Never silently discard unsaved data. |
| GPU and shared buffers | Track pending users, release only after last use and preserve valid resources on allocation failure. |
| Large input | Assess streaming, validation and incremental processing. |

Choose project-specific limits for potentially unbounded growth. Obtain approval for performance budgets. Reclaim unused resources and suspend optional work safely. Follow established policy for preview changes and history retention. Never silently lower output quality. Reject unsafe work gracefully.

## Verify

Test significant acquisition, repeated use, release, cancellation, partial initialisation, exhaustion, leaks and shutdown with supported diagnostics. Measure representative sustained workloads where relevant. Distinguish retained capacity from actual leaks. Investigate uncontrolled growth as a defect and disclose missing platform verification.

## Related guidance

[Concurrency](concurrency.md) · [Performance](performance.md) · [Failure and recovery](error-handling.md) · [Approval gates](../../AGENTS.md)
