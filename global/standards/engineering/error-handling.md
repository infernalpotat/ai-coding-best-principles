# Failure handling, integrity and diagnostics

Use for error paths, persisted or in-memory transitions, logging and recovery.

## Mandatory guarantees

Detect broken assumptions close to their source and stop the affected operation. Propagate unexpected failures with structured causes and context until a component can recover or report. Catch narrowly. Avoid parsing messages, logging the same failure at every layer, hiding defects with defaults, using assertions as input checks, or claiming success after partial failure.

Validate untrusted data structurally and semantically at entry. Enforce invariants at the owner on construction and mutation. Prefer types that prevent invalid combinations. Rely on validated immutable values inside a trusted boundary. Correct only predictable, harmless inputs as an explicit contract. A slider may clamp. A public operation may reject the same out-of-range value.

## Decide by risk

| Situation | Action |
|---|---|
| Invalid internal state | Fail fast, contain damage and expose the defect. |
| Missing optional resource | Use the documented fallback and disclose meaningful degradation. |
| Expected absence versus corruption | Initialise defaults only for expected absence. Preserve originals during every recovery. |
| Consequential or ambiguous recovery | Obtain informed user direction before changing the affected data. |
| Transient failure | Bound retries, wait appropriately and permit cancellation. Confirm outcome before repeating non-idempotent effects. |
| Independent batch items | Define partial success explicitly and retain per-item results. |
| Irreversible external operation | Specify reconciliation or compensation and required authority before starting. |

Prefer atomic operations. Validate, prepare, commit, then notify. Define cancellation and interruption behaviour. Prepare history entries alongside state. For file saves write a sibling temporary file, validate success and required durability, then use platform-appropriate replacement. Mark clean only after success. Preserve edits, cancellation and rollback paths. Exercise allocation, write, interruption and cleanup failures using synthetic data.

## Diagnostics

For substantial standalone apps default to bounded rotating local warnings, failures and important events. Supplement with development detail. Use structured events where supported. Choose trace for fine flow, debug for development, info for meaningful milestones, warn for recoverable anomalies, error for failed operations and fatal only for unsafe continuation. Limit overhead and isolate logging failures.

Redact secrets and unnecessary personal content. Give the user verified consequences, plain-language recovery steps and a useful reference. Record detailed diagnostics only in appropriate channels. Remove temporary instrumentation. Document location, rotation, troubleshooting and enablement locally. External reporting requires opt-in and approval. Verify redaction, retention and behaviour when logging itself fails.

## Related guidance

[Configuration](configuration.md) · [Security and privacy](security.md) · [Resource lifecycle](resource-management.md) · [Approval gates](../../AGENTS.md)
