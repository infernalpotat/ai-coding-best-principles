# Dependency evaluation and maintenance

Apply the same significance criteria to direct and transitive dependencies. Include development, build and test tools proportionately, especially for security and reproducibility.

## Before adoption

| Criterion | Evidence to collect |
|---|---|
| Need | Prefer an adequate standard library or existing component. Compare simple local solutions and qualified packages. Avoid trivial additions and complex rewrites solely to remove dependencies. |
| Authenticity and security | Verify publisher, source, version, integrity, advisories, install behaviour, permissions and indirect risks using authoritative sources. |
| Sustainability | Assess maintenance, releases, security response, adoption, maturity, API stability, documentation and tests. Popularity and release dates alone are insufficient. |
| Terms and compatibility | Check relevant licences, notices, platforms, language and framework versions, CI, build and distribution constraints. |
| Cost | Assess build time, binary size, memory, runtime, optional features, added packages, data flows, telemetry and service costs. |
| Design | Check competing approaches, coupling, exposed types, portability and replacement effort. |

## Mandatory decisions

- Significant if any material influence on architecture, difficult replacement, persistent formats, security or privacy responsibility, platform requirements, resource usage, long-term obligations or consequential trade-off. Adoption requires prior approval and a local ADR. Obtain approval before removing or replacing a significant dependency and update or supersede its ADR. Create one if absent. Include alternatives and compatibility evidence.
- For local, readily replaceable additions with all checks satisfied, install project-locally and disclose package, version, purpose, alternatives, licensing, applicable findings, footprint and verification. Preserve moderate decisions in ADRs when rationale has lasting value.
- Seek safer options for deprecated, abandoned or vulnerable candidates. Consult on material unknowns, unclear terms, significant footprint, exceptions, sensitive transmission, financial obligations or added system requirements. Documenting a risk alone grants no permission.

## Maintenance and checks

Review necessity during substantial maintenance, major upgrades and release preparation. Isolate unrelated updates from feature work. Check actual compatibility, ownership, licensing and release notes regardless of version labels.

| Finding | Decision |
|---|---|
| Apparently unused direct package | Check builds, plugin registration, reflection, generated code and runtime loading. Remove verified unused packages autonomously only within low-risk authorised scope and applicable approval gates. |
| Overlap or new standard alternative | Report consolidation options. Assess behavioural equivalence, compatibility, cost and migration before replacing anything. |
| Compatible routine patch or minor update | During authorised maintenance proceed and verify. Consider a stability delay without delaying urgent fixes. |
| Major, breaking or consequential change | Obtain prior approval. Reassess new permissions, services or installation behaviour even for indirect patches. |
| Abandonment or vulnerability | Assess applicability, exposure, alternatives and migration urgency. Report and prioritise by risk under the security policy. |

Use established registries, package managers and integrity controls. Pin Git sources to immutable revisions. Avoid manual vendor edits. Update applicable manifests, lockfiles, documentation and tests together. Commit application locks where supported and respect library conventions. Check the resolved graph and retest relevant environments. Keep development tools out of production where practical.

Automate checks for unused, outdated, conflicting and vulnerable packages where feasible. Generate a release SBOM for substantial distributed applications where supported. Use [OpenSSF evaluation guidance](https://best.openssf.org/Concise-Guide-for-Evaluating-Open-Source-Software.html).

## Related guidance

[Security and privacy](security.md) · [Technology selection](technology-selection.md) · [Releases](../workflow/releases.md) · [Approval gates](../../AGENTS.md)
