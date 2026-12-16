# Naming and vocabulary

Apply when introducing or renaming symbols, messages, configuration and domain concepts. Choose names a reviewer could predict from the product vocabulary.

## Mandatory order

1. Preserve language semantics and functional constraints, including visibility expressed through casing.
2. Honour required framework names, serialisation and external contracts.
3. Follow explicitly established project conventions.
4. Use idiomatic language conventions from approved profiles or verified documentation.
5. Apply the global fallback below.

Consult before widespread migrations. Check reflection, registration, stored identifiers, scripts and downstream callers first. Never change visibility or an external field solely to enforce style.

## Fallbacks

| Meaning | Form | Example |
|---|---|---|
| Class, struct, abstraction, interface, trait, enum or alias | PascalCase | DocumentStore |
| Operation or method | camelCase, concrete verb | loadDocument |
| Variable or parameter | camelCase, meaningful noun | documentCount |
| Boolean | affirmative predicate | isVisible |
| True named constant | SCREAMING_SNAKE_CASE | MAX_LAYER_COUNT |

A runtime binding declared immutable need not be a named constant. Match ecosystem acronym rules. Prefer established abbreviations, scoped short counters, clear collection names and units or typed durations. Avoid redundant context, ambiguous abbreviations and mixed-purpose helper modules.

## Consistency checks

- Use the local glossary for substantial projects. Maintain distinct names for document, canvas and viewport if those concepts differ.
- Prefer get for retrieval, find for search with possible absence, create for new entities, remove for detachment, delete for deletion. Keep the project's documented meanings when they differ.
- Distinguish mutating and non-mutating operations. Keep equivalent units, argument order, errors, ownership and cancellation predictable.
- Check idiomatic naming with linters where supported and use reference search and contract tests for renames. Avoid renaming unrelated code for style.

## Related guidance

[Code organisation](coding-principles.md) · [Documentation](../workflow/documentation.md) · [Approval gates](../../AGENTS.md)
