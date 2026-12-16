# Configuration and migration

Use for runtime settings, development environments, persistent schemas and migrations. Keep a clear reason for every setting. Only introduce user-facing options explicitly requested or approved.

## Ownership and precedence

Prefer a central coordinator for resolution, storage, migration and cross-setting validation. Let each component own its schema, defaults, constraints and application of changes. Separate preferences, operational configuration, temporary session state, persistent documents and derived data. Prohibit mutable global configuration by default. Document justified architectural exceptions.

Default priority for overridable values, highest first, is explicit CLI arguments, runtime overrides, environment variables, environment-specific files, user configuration, project configuration, then application defaults. Document adaptations. Restrictive policies and domain invariants always apply. Multiple sources require safe inspection of effective settings and origins with secrets redacted. Never persist a transient override without instruction.

## Validate throughout the lifecycle

| Finding | Behaviour |
|---|---|
| Required value missing or constraints conflict | Report the actionable error, retain valid state and seek direction on consequential conflicts. |
| Optional value absent | Resolve the documented default. |
| Harmless invalid preference | Apply intentional documented correction, disclose and retain the original. |
| Unknown key or deprecated field | Warn, preserve where safe and migrate through known transformations. |
| Unsupported newer schema | Avoid destructive writes. Do not assume compatibility. |
| Critical or corrupt data | Preserve original and invoke approved recovery. |

Version evolving persistent schemas independently from product releases. Test incremental, deterministic, validated transformations from representative historical fixtures. Within an explicitly approved migration contract, run lossless compatible migrations automatically when originals are retained and results validated. Obtain approval before breaking changes, irreversible conversions, changed meaning or retiring historical support. Test interrupted migration and verify unknown fields survive.

## Environment and verification

Resolve dependencies and settings at boundaries. Isolate development, CI, testing, performance and production resources. Never silently fall back to production. Version shared defaults and sanitised templates, exclude local overrides and credentials. Avoid hot reload without requirements. Validate changes before application and indicate restart requirements.

Document reproducible setup for substantial projects and automate where practical. Test clean setup, conflicting precedence, invalid combinations, reload failure, historical migration and non-persistence of overrides.

## Related guidance

[Failure and recovery](error-handling.md) · [Security and privacy](security.md) · [Approval gates](../../AGENTS.md)
