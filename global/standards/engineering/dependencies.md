# Dependency evaluation and maintenance

Evaluate direct and consequential transitive dependencies for production, development, builds and tests. A library's significance depends on what the project will rely on.

## Before adoption

| Criterion | Evidence to collect |
|---|---|
| Need | Compare standard library, existing components, small local implementation and qualified packages. Avoid trivial additions and rebuilding specialised safety-critical primitives. |
| Authenticity and security | Verify publisher, source, version, integrity, advisories, install behaviour, permissions and indirect risks using authoritative sources. |
| Sustainability | Assess maintenance, releases, security response, adoption, maturity, API stability, documentation and tests. Popularity and release dates alone are insufficient. |
| Terms and compatibility | Check relevant licences, notices, platforms, language and framework versions, CI, build and distribution constraints. |
| Cost | Assess build time, binary size, memory, runtime, optional features, added packages, data flows, telemetry and service costs. |
| Design | Check competing approaches, coupling, exposed types, portability and replacement effort. |

## Mandatory decisions

- Significant if any material influence on architecture, difficult replacement, persistent formats, security or privacy responsibility, platform requirements, resource usage, long-term obligations or consequential trade-off. Always obtain prior approval and a local ADR. Include alternatives and compatibility evidence.
- For local, readily replaceable additions with all checks satisfied, install project-locally and disclose package, version, purpose, alternatives, licensing, applicable findings, footprint and verification. Preserve moderate decisions in ADRs when rationale has lasting value.
- Seek safer options for deprecated, abandoned or vulnerable candidates. Consult on material unknowns, unclear terms, significant footprint, exceptions, sensitive transmission, financial obligations or added system requirements. Documenting a risk alone grants no permission.

## Maintenance and checks

Use established registries and package managers, integrity controls and committed application lockfiles where supported. Respect library ecosystem practice. Pin Git sources to immutable revisions. Avoid manual vendor edits. Verify indirect changes and keep development tools out of production payloads where practical.

Isolate unrelated updates. During authorised maintenance review release notes, ownership and licence changes and verify compatible routine patch or minor changes. Consult on consequential, major or breaking updates. Consider a stability delay for routine releases without delaying urgent fixes. Scan direct and indirect dependencies where supported and retest relevant environments. Generate a release SBOM for substantial distributed applications where tooling supports it. Use [OpenSSF evaluation guidance](https://best.openssf.org/Concise-Guide-for-Evaluating-Open-Source-Software.html).

## Related guidance

[Security and privacy](security.md) · [Technology selection](technology-selection.md) · [Releases](../workflow/releases.md) · [Approval gates](../../AGENTS.md)
