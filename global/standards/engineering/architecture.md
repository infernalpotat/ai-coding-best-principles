# Architecture and contracts

Consult local architecture and accepted ADRs first. Keep existing structure unless change is justified and approved. Prefer the simplest structure for current and approved needs.

## Boundaries

Prefer flat utilities, cohesive features for small apps and feature-first modules with justified internal layers for substantial apps. Use domains for complex business rules, public capabilities for libraries, subsystems for engines, stages for pipelines and framework conventions where appropriate. Avoid empty layers and catch-all directories. Name each shared capability and owner.

Expose narrow contracts between modules. Keep dependencies inward and acyclic. Core policy owns invariants independently of presentation, storage and external services. Restrict visibility, avoid other modules’ internals and prefer read-only access. Separate pure calculations from effects with a thin coordinating shell where useful.

| Principle | Decision and review trigger |
|---|---|
| SRP | Group cohesive responsibilities. Investigate unrelated reasons for change and fragments always changing together. |
| OCP | Extend through established contracts. Otherwise prefer explicit dispatch for closed sets. Introduce extension points for demonstrated variation, recurring changes or approved plans. |
| LSP | Substitutes, including representative doubles, must preserve invariants without stronger prerequisites or weaker guarantees. Review repeated type checks, silent no-ops and unsupported required methods. |
| ISP | Expose cohesive consumer capabilities. Split unrelated responsibilities. Prefer native restrictions to single-method proliferation. |
| DIP | At architectural boundaries keep policy independent of concrete infrastructure. Prefer consumer-defined contracts and explicit parameters or constructors. |

## Composition and injection

Prefer composition. Inherit for genuine substitutability or framework requirements. Avoid deep inheritance for reuse. Follow least knowledge and Tell, Don’t Ask. Delegate state changes to owners. Allow queries, fluent chains and immutable navigation without forwarding layers.

| Need | Default |
|---|---|
| Persistence, network, external services, consequential filesystem, shared resources | Inject at meaningful boundaries. Make ownership, lifetime, initialisation and disposal explicit. |
| Configuration, consequential time, reproducible randomness | Supply explicitly. Construct simple values and deterministic private helpers directly. |
| Substitution or real boundary | Prefer narrow consumer-owned contracts, including for a single adapter. Otherwise use concrete types. Avoid mock-only and speculative interfaces. |
| Required lifetime / operation / controlled creation / focused behaviour | Constructor / parameter / factory / callable respectively. Reserve setter injection for exceptions. |

Assemble manually at a composition root where useful. Avoid service locators, mutable globals and hidden dependencies. Review responsibilities when constructors grow. Never hide excess dependencies inside context objects or containers.

## Communication

| Intent | Mechanism |
|---|---|
| Command · `SaveDocument` | Invoke directly by default. Specify completion and failure. Orchestrate required steps explicitly, including ordering and transactions. |
| Query · `FindDocument` | Retrieve without observable state change. |
| Event · `DocumentSaved` | Publish a domain-specific past occurrence after valid commit for independent reactions. Prefer immutable snapshots or appropriate IDs. Never hide required steps in optional listeners. |
| UI observation / continuous data | Idiomatic reactive state / streams or pipelines |
| Long-running work | Justify async execution. Define cancellation, lifecycle and failure. |
| Across processes | Explicit messaging or IPC contracts with durable delivery when required. |

Prefer ordinary functions and scoped communication. Document significant flows, ownership, delivery, ordering, failures, duplicates and subscription disposal. Prevent cycles and uncontrolled feedback. Avoid long event chains. Discuss alternatives, obtain approval and record an ADR before DI frameworks, application-wide buses, brokers, materially event-driven designs, significant extension frameworks or architectural CQRS.

## Compatibility and verification

Preserve supported contracts including invariants, errors, ownership, effects, concurrency and performance promises. Visibility alone does not designate a supported API. Change internals within scope when all consumers are known and safely updated. Consult before breaking external or designated APIs, formats, CLI, plugins, settings or guarantees even before 1.0. Present migration, recovery and verification for user data before approval.

Exercise invariants through all relevant entry points. Compare API changes and run shared contract tests for consequential substitutes including realistic doubles. Enforce dependency boundaries, cycles, visibility and API compatibility through automated checks where practical.

## Records and drift

For substantial production projects maintain a local architecture ADR, [overview](../../templates/ARCHITECTURE.md) and diagram. Follow [documentation](../workflow/documentation.md) for proportional views. Check drift at significant milestones, before production release and after major changes. Investigate unclear or conflicting evidence. Correct proved stale documentation or in-scope violations. Otherwise consult. Never legitimise drift by rewriting decisions. Preserve and cross-link superseded rationale.

## Related guidance

[Code organisation](coding-principles.md) · [Failure and recovery](error-handling.md) · [Documentation](../workflow/documentation.md) · [Approval gates](../../AGENTS.md)
