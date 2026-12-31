# Configuration and migration

## Ownership and precedence

Keep internal details private unless a setting serves a demonstrated need. Obtain approval for new user-facing options. Prefer central resolution, storage and migration. Each component owns its schema, defaults, constraints and application. Separate preferences, operational settings, session state, documents and derived data. Prohibit mutable global configuration by default. Document justified architectural exceptions.

Default priority, highest first, is explicit CLI arguments, runtime overrides, environment variables, environment-specific files, user configuration, project configuration, then application defaults. Document deviations. Restrictive policies and domain invariants always apply. Expose effective values and origins safely with secrets redacted. Persist temporary overrides only on explicit instruction.

## Resolve before applying

| Finding | Decision |
|---|---|
| Optional value absent | Try the next source or default. Respect explicitly disabled values allowed by the schema. |
| Required value unresolved | Explain what is missing and block affected operations. |
| Conflicting valid sources | Use documented precedence. Report consequential conflicts. |
| Invalid CLI argument | Reject with corrective feedback, even for cosmetic options. |
| Invalid consequential override | Reject and explain. Fail securely on invalid security settings. For invalid storage settings never substitute a destination. |
| Invalid non-CLI preferences for appearance or performance | Permit only documented, harmless fallbacks. Disclose it and preserve the original. |
| Unknown key, deprecated field or unsupported version | Warn, preserve unknowns where safe and avoid destructive writes. Migrate only through known transformations. |
| Corrupt configuration | Preserve the original and use approved recovery. |

Prefer an immutable candidate snapshot. Validate values and cross-setting constraints before activation. Apply atomically and retain the last valid state on failure. Block incompatible work and seek direction on consequential unresolved conflicts. Explain restart requirements. Introduce hot reload only for a requirement, with approval for material architectural effects.

## Storage decisions

Across platforms distinguish default discovery from explicit choices, including caches and logs. Mandatory privacy, security, integrity and recovery guarantees come first. Respect the selection and any explicitly authorised alternatives before considering recoverability or platform defaults. Never redirect an explicit path merely because its contents are disposable.

Before consequential writes verify the intended device, location, identity, availability, permissions and capacity. A writable directory can hide a disconnected volume. Distinguish legitimate first use from missing storage. Create directories only when safe and authorised. Protect autosave and recovery paths like other persistent destinations. Never silently initialise a replacement database. Preserve originals and configuration.

| Unavailable destination | Safe response |
|---|---|
| Documents, resources or database | Suspend affected writes. Explain consequences and confirm a new choice unless an approved recovery or migration applies. Verify storage continuity before switching. Offer safe read-only work where possible. |
| Preferences or state | Use documented defaults or session state only without consequential loss or ambiguity. Warn about unsaved changes. |
| Logs | Follow authorised diagnostic recovery within privacy and resource limits. Block dependent operations if required audit records cannot be secured. |
| Cache or temporary work | Disable where safe or use an authorised secure, isolated alternative with equivalent guarantees. |

Continue unaffected work. Report consequential fallback, unavailable persistent storage and degraded recovery clearly. Use proportionate diagnostics for harmless fallback. Test invalid paths, disconnected devices, interrupted writes, insufficient space and recovery failures.

## Migration and verification

Version persistent schemas independently of releases. Migrate incrementally and deterministically. Automate compatible lossless transformations only under an approved contract with originals retained and results verified. Obtain approval before breaking changes, irreversible conversions, changed meaning or retiring historical support.

Isolate development, CI, testing, performance, staging and production resources. Never fall back silently to production. Version shared defaults and sanitised templates. Exclude credentials and local overrides. For substantial projects document reproducible setup and automate where practical. Test clean setup, precedence, invalid combinations, transient overrides, failed reload, historical fixtures, interruptions and unknown-field preservation.

## Related guidance

[Failure and recovery](error-handling.md) · [Security and privacy](security.md) · [Approval gates](../../AGENTS.md)
