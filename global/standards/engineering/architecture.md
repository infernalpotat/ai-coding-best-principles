# Architecture and contracts

Apply when selecting structure, exposing an interface, changing responsibilities or reviewing a significant design. The primary navigation should reveal the project's purpose. Prefer feature modules and clearly named shared capabilities. Respect language and framework conventions.

## Mandatory boundaries

For substantial projects establish a local architecture ADR, current architecture overview and at least one diagram. Identify ownership, directions of permitted dependencies, communication patterns and important invariants. Document related contracts. Enforce with visibility, package boundaries and automated checks where practical. Prevent dependency cycles. Consult before departing from accepted decisions.

Core policies should own their rules independently of UI, persistence and external systems. Keep dependencies inward across established boundaries. Use the narrowest meaningful visibility. Protect state at its owner even if UI validation also gives feedback. Prefer read-only access. Enforce behavioural contracts including errors, ownership, side effects, concurrency and any performance promises.

| Principle | Decision and review trigger |
|---|---|
| SRP | Group cohesive responsibilities. Investigate unrelated reasons for change and fragments always changing together. |
| OCP | Extend through established contracts. Otherwise prefer explicit dispatch for closed sets. Introduce extension points for demonstrated variation, recurring changes or approved plans. |
| LSP | Substitutes, including representative doubles, must preserve invariants without stronger prerequisites or weaker guarantees. Review repeated type checks, silent no-ops and unsupported required methods. |
| ISP | Expose cohesive consumer capabilities. Split unrelated responsibilities. Prefer native restrictions to single-method proliferation. |
| DIP | At architectural boundaries keep policy independent of concrete infrastructure. Prefer consumer-defined contracts and explicit parameters or constructors. |

## Defaults and exceptions

Prefer composition for independent behaviours. Permit inheritance for genuine substitutable types or framework requirements. Avoid deep hierarchies for reuse alone. Follow least knowledge and Tell, Don't Ask. Delegate state changes to owners. Fluent chains, immutable navigation and ordinary queries are appropriate. Avoid pointless forwarding layers and interfaces solely for mock convenience.

| Interaction | Design |
|---|---|
| Execute a specific operation | Explicit command with completion and failure semantics. |
| Independent observers react | Notify after committing valid state. Document ordering and ownership. |
| Pure computation with external effects | Consider a functional core with a thin coordinating shell. |
| Runtime substitution | Inject capabilities at assembly. Avoid hidden service locators. |
| Significant extension framework, DI container or architectural CQRS | Discuss alternatives, obtain approval and record an ADR. |

## Compatibility and verification

Distinguish supported contracts from visibility. Internal changes can proceed when all consumers are known, safely updated and within scope. Consult on breaking designated or external APIs, file formats, CLI, plugins, settings or guarantees, including before 1.0. For existing user data provide migration, recovery and verification before approval. Respect established behaviour while proposing improvements.

For a layer deletion, test the invariant through menu, shortcut and direct domain entry points. Verify dependencies, review API diffs and run shared contract tests for consequential interchangeable implementations. Test doubles must reflect relevant production semantics.

## Related guidance

[Code organisation](coding-principles.md) · [Failure and recovery](error-handling.md) · [Documentation](../workflow/documentation.md) · [Approval gates](../../AGENTS.md)
