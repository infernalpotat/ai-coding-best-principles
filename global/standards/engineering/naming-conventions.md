# Naming and vocabulary

## Precedence

1. Preserve language semantics such as visibility.
2. Honour framework requirements and external contracts including serialised names.
3. Respect deliberate project conventions. Document departures locally. Investigate incidental patterns. Preserve consistent legacy usage and propose worthwhile migration. For inconsistency identify intent and consult if unclear.
4. Follow verified language idioms including files, packages, namespaces, acronyms and enum members.
5. Use global fallbacks below.

Require approval before widespread migration. Check persistence, configuration keys, reflection, registration, scripts and downstream consumers. Use references and contract tests. Automate formatting and linting where supported. Avoid unrelated renames.

## Global fallbacks

| Meaning | Form |
|---|---|
| Classes, structs, abstractions, interfaces, traits, enums, type aliases | PascalCase |
| Generics | Conventional letters or descriptive types such as TResult |
| Functions and methods | camelCase verbs |
| Variables and parameters | camelCase nouns. Prefer singular for individuals, plural for collections. |
| Booleans | Affirmative predicates using is, has, can, should, supports or requires. Allow meaningful states such as isExpired. |
| True named constants | SCREAMING_SNAKE_CASE. Ordinary immutable runtime bindings differ. |

## Meaning

Use ubiquitous language across code, tests, interfaces and documentation. Check the local [glossary](../../templates/GLOSSARY.md) before introducing terms. Maintain it for substantial projects. Record consequential, ambiguous, specialised or misunderstood terms, scoped meanings, distinctions and external mappings. Consult before ambiguous consequential additions or redefinitions. Keep legitimate differences between domains explicit.

Scale specificity with scope, lifetime and impact. Prefer clear units, conventional abbreviations and short local counters. Avoid vague Manager, Helper, Handler, Processor or Utils names, redundant context, Hungarian notation and I prefixes unless conventional or required.

| Verbs | Default contract unless local semantics differ |
|---|---|
| get / find | Expected retrieval / search allowing absence |
| create / build | Construct new / assemble from parts |
| load / save | Read from external storage / persist |
| add / remove / delete | Associate / detach / destroy |
| clear / reset | Empty / restore initial state |
| update / replace | Modify / substitute |
| validate / parse / convert | Check / interpret a representation / transform |
| calculate / ensure | Derive by computation / establish a condition, possibly acting |

Never conceal consequential mutation, cost, external access, loss or destructive effects behind misleading names. Keep equivalent units, argument order, ownership, errors and cancellation predictable.

## Related guidance

[Code organisation](coding-principles.md) · [Documentation](../workflow/documentation.md) · [Approval gates](../../AGENTS.md)
