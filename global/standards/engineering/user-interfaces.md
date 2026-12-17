# Accessible and localisable experiences

Apply to user-facing behaviour, libraries affecting accessibility and user-facing documentation. Establish targets and supported environments before selecting custom controls.

## Mandatory fundamentals

Make important actions discoverable, preserve predictable focus and keyboard access, label controls with accessible names, roles and states, and provide actionable errors. Support readable contrast, text scaling, appropriate interaction targets, input alternatives and reduced motion. Avoid colour-only status and unnecessary timeouts. Preserve platform and application conventions across toolbar, menu and keyboard entry points.

| Situation | Decision |
|---|---|
| Web | Target [WCAG 2.2 AA](https://www.w3.org/TR/WCAG22/) by default. Establish formal requirements for the project. |
| Native or mobile | Use platform guidance and applicable [WCAG2ICT](https://www.w3.org/TR/wcag2ict/) guidance. Prefer accessible native controls. |
| Custom or graphics-heavy UI | Investigate assistive support early. Provide accessible surrounding controls and alternatives where feasible. |
| CLI | Provide readable output, predictable exits, optional colour and machine-readable formats where warranted. |

## Language and locale

Use Unicode throughout and preserve original data. Keep persisted numbers, times, identifiers, protocols, machine keys and diagnostic codes locale-independent. Format for locale, calendar, time zone, decimals and units at presentation boundaries.

| Scope | String strategy |
|---|---|
| Disposable prototype or small personal tool | Permit maintainable inline strings. |
| Standard standalone app | Prefer framework-native resources where practical. |
| Substantial standalone app | Centralise user-facing strings by default, including errors, validation and accessible labels. Prefer native resources. Group by feature or domain where supported. |
| Intended for distribution | Prefer localisation-ready resources from the outset, even for one language. |
| Approved multilingual support | Require appropriate localisation infrastructure and verification. |

Use complete messages with placeholders, plural rules and grammatical variants. Avoid concatenating translatable fragments. Identical text can need different translations by context. Avoid essential text embedded in graphics. Allow for text expansion, glyph widths and writing direction where applicable.

Avoid speculative infrastructure and third-party dependencies without demonstrated need. Obtain approval before adding supported languages or language selection settings.

## Verify

Combine available automated checks with relevant keyboard, focus, scaling, non-colour and assistive interaction tests. Do not claim conformance on automation alone. Exercise locale changes around persistence and data exchange. Consider pseudo-localisation for substantial distributable apps to expose clipping, layout and direction issues. Disclose limitations, obtain approval for avoidable regressions as debt and identify any missing manual verification.

## Related guidance

[Failure and recovery](error-handling.md) · [Configuration](configuration.md) · [Testing](../quality/testing.md) · [Approval gates](../../AGENTS.md)
