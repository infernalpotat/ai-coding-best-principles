# Standards library architecture

The project maintains approved Markdown instructions in a versioned repository and publishes only the reviewed payload into a user-selected Codex home. [ADR-0001](adr/0001-bundle.md) explains the design. The owner decides when edits, integration and live deployment are authorised.

## Components

Arrows indicate a read or call dependency. The dashed arrow represents the sole installation boundary.

```mermaid
flowchart LR
    Check[Verification CLI] --> Policy[Register and scenario checks]
    Check --> Checks[Source and coverage checks]
    Policy --> Bundle[Bundle validator]
    Policy --> Docs[Requirements and scenarios]
    Deploy[Install, update, rollback] --> Switch[Deployment logic]
    Switch --> Bundle
    Bundle --> Sources[Markdown and inventory]
    Switch -. explicit apply .-> Store[Managed home]
    Entry[Global AGENTS.md link] --> Store
```

| Owner | Responsibility | Boundary |
|---|---|---|
| Repository AGENTS and docs | Project governance, decisions and review | Remain local |
| global | Central guide, subjects and template forms | Cannot include live private project data or repo tooling |
| bundle.json and VERSION | Sorted file allowlist and current release number | Reviewed with payload |
| scripts/bundle.py | Read and validate in-memory byte map and compute stable digest | No file writes |
| scripts/policy.py and checks.py | Register, source and threshold checks | No approval or publication rights |
| scripts/deploy.py | Lock, stage and select a validated version | No remote writes or edits to competing configuration |
| scripts/verify.py and tests | Local checks and temporary environments | Never install into live configuration |

## State and failure boundaries

Serialize cooperating operations using a nonblocking advisory lock on the owned home directory. A preview acquires the lock and validates without installing. For initial activation prepare a new private store and use a non-overwriting entry link. For updates verify the selected snapshot, validate inventory, stage and check a new copy on the same filesystem, then atomically replace the active pointer. A failure before switching leaves the existing pointer intact. Reusing version numbers for changed content fails. Rollback rehashes the retained copy. The optional live development pointer is explicitly tied to the original checkout.

Local trust assumes an owner-controlled, stable directory without hostile concurrent changes. Fingerprints check bytes and paths, not publisher identity. Linux path and advisory lock behaviour require native validation before any other target. See [installation](INSTALLATION.md) for interruption limits and [tests](TESTING.md) for enforcement.

## Extension points

New profiles must be independently approved, source-backed, indexed, allowlisted and discoverable. Extend decision cases for materially different consent rules. Keep templates generic. [Governance](GOVERNANCE.md) owns approval and version policy.
