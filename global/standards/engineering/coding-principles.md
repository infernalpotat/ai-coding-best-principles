# Writing and organising code

Use when creating, expanding or reviewing code. Prefer simple explicit designs (KISS). Use the approved roadmap to avoid costly barriers. YAGNI applies to unused extension points, hypothetical settings, dependencies and features. Tentative future needs confer no implementation authority.

## Mandatory · responsibilities and knowledge

Group code that changes for the same reason. Keep functions focused at one level of abstraction (SLAP). Separate workflows from calculations, and protect invariants where state is owned. Evaluate cohesion, dependencies and independent change before extracting functions. Each extraction should improve meaning, reuse, testing or isolation. No numerical limits on functions, classes or parameter counts.

Use a single source of truth (SSOT) for each rule, schema, default, contract and state value. Investigate before implementing. Apply strict DRY to knowledge, including equivalent rules expressed differently. Explain consequential retained repetition. Consult on debt.

| Observation | Decision |
|---|---|
| Same rule, differing implementations | Reconcile requirements, then centralise and verify all consumers. |
| Independent constraints with equal values | Name independently. Share only truly common operations. |
| Same algorithm across types | Prefer idiomatic generics, traits, protocols or composition if simpler. |
| Unrelated components share behaviour | Prefer composition. Inject dependencies where meaningful. |
| Shared helper would couple unrelated domains | Keep local. Revisit if the underlying requirements converge. |
| Legacy duplication | Prevent expansion, clean up related safe cases and track consequential debt locally. |

## Mandatory · review signals

Count physical source lines containing code, excluding blank and comment-only lines. Separate production and tests, including inline tests. Declare tool limitations and use inspection for ambiguous counts. Treat generated artifacts, static datasets and specialised fixtures separately with justification. Only approved profile exceptions change thresholds.

| Production SLOC | Action before growth, including new files |
|---|---|
| 1–100 | Preferred when cohesive. |
| 101–150 | Acceptable. Keep the soft limit in view. |
| 151–250 | Review responsibilities before adding behaviour. |
| 251–400 | Actively look for meaningful decomposition. |
| 401–599 | Justify retaining structure and further growth. |
| 600–999 | Consult before creation or substantial expansion. |
| 1,000+ | Require architectural review and approval before creation or substantial expansion. |

Count proposed totals. A small repair in an oversized file need not become a rewrite. Review at any size for unrelated changes, section banners hiding separate modules, excess imports or unhelpful names. Never compress code, strip comments or split into numbered parts to meet targets.

Prefer 0–2 control-flow nesting levels. Three is acceptable for clear logic. At four review simplification. From five strongly favour restructuring and justify retention. Prefer guard clauses, named predicates and explicit states over nested conditions, ternaries and flags. Use language-specific complexity checks.

## Defaults · clarity and state

- Keep inputs narrow. Replace repeated primitive groups and ambiguous switches with domain values, named options or enums. Avoid opaque context bags.
- Name literals representing policy, units, algorithms, protocol fields, limits, identifiers and defaults, even when used once. Exceptions include intrinsic arithmetic, indexing, neutral initialisers, counting, idiomatic syntax, simple formatting, descriptive text, independent test values and generated code. Meaning overrides any numeric exemption. Use standard constants and derive dependent values. Avoid generic constants files and names like TWO.
- Require a reason for mutable shared state, public values, configuration and domain objects. Prefer native immutable bindings, immutable nested data and copy-based updates. Check shallow sharing. Use read-only views, ownership or defensive copies as needed. Allow controlled local buffers and accumulators for clarity, safety or performance.
- Prefer pure computation with effects at boundaries. Expose significant mutations, cost and lossy conversions. Queries preserve observable application state. Commands may return results or errors. Transparent caching must preserve contracts. Use explicit public and shared types, infer obvious locals where idiomatic. Justify custom reflection, metaprogramming or hidden registration.

## Verify

Inspect the actual diff against sizes and decision tables. Exercise invariants and boundary values. Check that snapshots survive later edits and queries preserve observable state.

## Related guidance

[Architecture](architecture.md) · [Vocabulary](naming-conventions.md) · [Testing](../quality/testing.md) · [Approval gates](../../AGENTS.md)
