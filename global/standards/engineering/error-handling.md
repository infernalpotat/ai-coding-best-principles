# Failures, integrity and diagnostics

## Containment and recovery

Stop at the smallest safe boundary. Prevent invalid states, then consider safe retry, restoration, disclosed degradation, isolation or safe termination in that order where relevant. Always retain originals during recovery. Define recovery failure and partial completion. Never hide a defect or claim success after partial failure.

| Condition | Action |
|---|---|
| Invalid input / expected operational failure | Explain correction or available recovery. Preserve edits. |
| Expected absence / optional resource | Initialise only when absence is expected. Use documented defaults, placeholders, offline or alternate backends. Flag degradation and acceptable staleness. |
| Resource exhaustion | Stop affected work and protect recoverable state. Rebuild disposable caches or temporary resources safely. |
| Incompatibility or corruption | Isolate affected data. Explain incompatibility. Permit verified equivalent memory restoration or opening a distinct recovered copy with notice of limitations. Never discard unknown persistent fields. |
| Ambiguous repair, backup replacement, preference reset or irreversible action | Preserve evidence and originals. Require informed user approval before changes. |
| Invariant violation | Fail fast at source. Contain and expose the defect. Never continue in unsafe state. |
| Unexpected failure | Preserve cause and context, disable affected capability or shut down safely if integrity is compromised. |
| Cancellation | Cancellation is a distinct outcome. Stop retries and release resources. Ordinary cancellation is neither failure nor an error log. |

Continue independent batch items only where safe. Record per-item results. Fallbacks must preserve essential correctness, integrity and security. Stop when required resources or guarantees are unavailable.

## Retry and error contracts

Retry only eligible transient network, service or contention failures. Respect rate limits. Require changed conditions for invalid input, credentials, permissions, unsupported formats, corruption or defects. For uncertain consequential writes reconcile outcomes first. Require idempotency or equivalent protection before repetition.

Bound attempts, total elapsed time and individual attempts. Coordinate one budget across nested retries. Define exhaustion, cancellation during waits, backoff and jitter as appropriate. Avoid unnecessary frameworks. Test exhaustion, cancellation, uncertainty and fallbacks deterministically.

Use idiomatic structured categories for distinguishable errors, stable codes where callers or support rely on them and safe operation context. Preserve causes across translations. Include recovery guidance, retry eligibility and correlation where useful. Never parse messages when structured alternatives exist. Catch narrowly where recovery or reporting is meaningful. Avoid unexplained empty catches, broad suppression, non-idiomatic exception control flow and duplicate logging. Separate plain-language consequences, next steps and references from internal detail.

## Valid states and commitment

Parse untrusted input into validated values. Check structure, semantics and permissions at UI, CLI, file, configuration, network, persistence and plugin boundaries. Revalidate when trust changes. Enforce invariants at construction and transitions. Avoid redundant checks for trusted immutable values. Assertions cannot replace input validation.

Prefer tagged states, constrained values, distinct IDs and units, optional and result types, sets for uniqueness, validated relationships and explicit complex state machines. Reserve booleans for independent properties. Reject invalid input by default. Permit only documented, predictable harmless normalisation such as insignificant whitespace or slider bounds. Never silently change intent, consequential numbers or corrupt input.

Define atomicity, consistency and durability separately. Validate, prepare, verify, commit, then publish. Define cancellation before, during and after commitment. Preserve prior state before commit, reconcile uncertain outcomes, report post-commit notification failures separately. Never replay a successful write for a failed listener.

| Operation | Strategy |
|---|---|
| Save | Write a sibling temporary file, validate and ensure required durability, use platform-appropriate atomic replacement. Mark clean only after success. |
| Database, configuration, import or memory | Transact or validate staged replacement before publishing. Preserve originals and verify migration paths. |
| Bulk, multi-file or external effects | Coordinate commits or define partial results, recovery, compensation, reconciliation and authority up front. |
| Undoable action | Commit state and history together. Preserve independent snapshots. Failed operations and failed undo leave both intact. Invalidate incompatible redo only after a committed edit. |

Inject failures into critical persistence, transitions and recovery including allocation, write, interruption and cleanup faults with synthetic data. Require property tests where suitable for invariants, round trips and reversibility.

## Diagnostics

Inspect authorised evidence before adding probes or proposing fixes. Require actionable errors at all sizes. Development diagnostics are as needed for Small, recommended for Standard and required for Substantial. Persist local logs as warranted for Standard and by default for substantial standalone apps. Prefer structured records for Standard and above. Use metrics for consequential performance, trace complex flows, profile bottlenecks, assert internal assumptions, assess safe crash capture and audit by risk.

| Level | Use |
|---|---|
| Trace / Debug | Fine execution flow / troubleshooting. Make debug available in development and disable by default in production. Enable trace deliberately and only temporarily with authority in production. |
| Info / Warn | Meaningful milestone / recoverable anomaly or degradation |
| Error / Fatal | Failed operation / unsafe continuation |

Keep production traces and stack details restricted. Never depend on debug settings for integrity checks. Record timestamp for persistent logs, severity, event ID or meaningful message and session or report version. Include component, correlation, error code, safe cause, timing, resources and recovery outcome where relevant. Use stable events for recurring analysis.

Allowlist and sanitise before recording, including nested exceptions, dumps and exports. Exclude credentials, tokens, keys, session IDs, private content, unnecessary identifiers and paths, raw environments and unfiltered traffic. Bound storage, rotate, restrict access, aggregate repetition, skip disabled work and manage shutdown. Isolate ordinary logging failures while upholding required audits. Test redaction, retention and storage failure.

Document [diagnostics](../../templates/DIAGNOSTICS.md) locally. Remove temporary probes, restore verbosity and handle artifacts safely. Keep verified relevant improvements. External telemetry, analytics and crash reporting default off and require approval and informed opt-in. Consider approved, inspectable local diagnostic exports for substantial standalone apps. Never send exports automatically.

## Related guidance

[Configuration](configuration.md) · [Security and privacy](security.md) · [Resource lifecycle](resource-management.md) · [Approval gates](../../AGENTS.md)
