# Writing and organising code

Prefer KISS and locality of behaviour. Keep related changes easy to find and trace. Respect approved roadmap needs without speculative extension points, features or dependencies (YAGNI).

## Responsibilities and knowledge

Group code that changes together. Keep functions focused at one abstraction level (SLAP), separate workflows from calculations and protect invariants at their owner. Evaluate function and class length, parameter counts, number of files or abstractions and delegation depth by purpose, without quotas.

Extract only when cohesion, clarity, reuse, testing, isolation, encapsulation or a real module boundary outweighs navigation and indirection. Keep transparent one-use expressions inline. Extract a meaningful concept even once. Reassess forwarding layers, long chains and helpers exposing state or many parameters. Group related types where idiomatic. Consolidate pointless abstractions within approved scope.

Apply strict DRY to shared knowledge. Give each rule, schema, default, contract and state value one authoritative source (SSOT). Investigate existing owners. Explain consequential retained repetition.

| Observation | Decision |
|---|---|
| Same rule, even expressed differently | Reconcile requirements, centralise and verify all consumers. |
| Equal values with independent meaning | Keep separate. Avoid coupling unrelated domains. |
| Same algorithm across types | Prefer idiomatic generics, traits or protocols when simpler. |
| Shared behaviour in unrelated classes | Prefer composition and inject meaningful dependencies. |
| Legacy duplication | Prevent expansion, clean safe related cases and track consequential debt locally. |

## Size and complexity

Count proposed physical code lines excluding blanks and comment-only lines. Separate production and tests even inline. Justify separate treatment of generated assets, static datasets and specialised fixtures. Disclose tool limits and inspect ambiguous counts. Only approved profiles change thresholds in production mode.

| Production SLOC | Action for new files or growth |
|---|---|
| 1–100 / 101–150 | Preferred when cohesive / acceptable soft limit |
| 151–250 / 251–400 | Review responsibilities / actively investigate decomposition |
| 401–599 | Justify retaining structure and further growth |
| 600–999 | Consult before creation, crossing or substantial expansion |
| 1,000+ | Architectural review and approval for creation, crossing or substantial expansion |

Apply the same rules independently from 1,200 and 2,000 test SLOC with organisational review. Any crossing counts. For oversized files first consider separate components. Consult before retaining a new responsibility, significant behaviour or cumulative growth of **10% or 100 SLOC, whichever comes first** since last approved review. Compare projected totals to the recorded baseline across tasks. Record approved path, date, rationale and counts locally. Never reset through routine edits. If missing, recover the last approved baseline or consult before assuming growth is authorised. Automate detection and reports where practical.

Allow minor repairs and safe reductions within scope below triggers. Size alone implies neither debt nor rewrite. Review unrelated responsibilities, excessive imports and disguised modules at any size. Never compress code, strip comments or fragment files for metrics.

Prefer 0–2 control-flow levels. Three may be clear. At four review simplification. At five or more strongly favour restructuring and justify retention. Prefer guards, named predicates and explicit state over nested branches, ternaries and flags. Use language-specific checks.

## Values and state

- Prefer narrow domain types and named options over repeated primitive groups, opaque context bags and ambiguous booleans. Represent mutually exclusive states by construction.
- Name meaningful literals even once. Keep policies, limits, algorithms, defaults, format identifiers, protocol fields and file extensions with their narrowest owner. Prefer enums, schema definitions, standard constants and typed units. Derive dependent values. Configure genuinely variable inputs only. Keep secrets out of literals and follow localisation rules for user text.
- Permit obvious arithmetic, indexing, counting, initialisers, syntax, formatting, descriptive text, independent test expectations and generated values. Meaning overrides numeric exemptions. Avoid catch-all constants and names like TWO. Automate checks with idiomatic exceptions.
- Prefer deep immutability and native immutable collections, then encapsulated internals, read-only views without mutable aliases, temporary local mutation and lastly justified shared mutation. A fixed binding or shallow copy can retain writable aliases. Verify earlier snapshots survive later edits.
- Prefer pure deterministic calculations, immutable domain, settings and UI snapshots, and copy-based transformations. Use structural sharing where useful. Avoid costly copies or dependencies just for purity. Never mutate caller inputs outside an explicit contract. Allow local accumulators, builders and buffers. Control ownership, synchronisation and lifetime of mutable caches, resources and performance-critical state. Justify shared mutation, especially global state.
- Expose significant conversions, costs and effects. Prefer explicit shared and public types, infer obvious locals. Justify hidden registration, reflection or metaprogramming. Queries preserve observable state including with caching. Commands may return results or errors. Verify invariants and actual diff.

## Related guidance

[Architecture](architecture.md) · [Vocabulary](naming-conventions.md) · [Testing](../quality/testing.md) · [Approval gates](../../AGENTS.md)
