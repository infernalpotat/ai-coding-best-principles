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

Use appropriate Unicode support. Preserve original user data. Specify stable locale-independent numeric, time, identifier, protocol and persistence representations. Convert at display boundaries. Accommodate local calendars, time zones, plural rules, decimal conventions, unit preferences, text expansion and direction. Compose complete messages with placeholders. Equal text in different contexts may require separate translations.

Prefer framework-native centralised resources for substantial applications where suitable. Include accessibility labels and user-facing errors. Keep machine keys and diagnostic identifiers stable. Avoid speculative infrastructure. Adding language support requires approval.

## Verify

Combine available automated checks with relevant keyboard, focus, scaling, non-colour and assistive interaction tests. Do not claim conformance on automation alone. Exercise locale changes around persistence and data exchange. Disclose limitations, obtain approval for avoidable regressions as debt and identify any missing manual verification.

## Related guidance

[Failure and recovery](error-handling.md) · [Configuration](configuration.md) · [Testing](../quality/testing.md) · [Approval gates](../../AGENTS.md)
