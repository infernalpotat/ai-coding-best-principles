# Verification and coverage

Document one automated Standard entry point for substantial projects. Require reproducibility, production isolation, meaningful exit status and actionable errors. Automate reliable checks locally and in CI. Require a human-readable summary for substantial projects. When coordinating checks, identify each check and its outcome. Always show skips. Prefer concise, non-interactive runs and machine-readable results where practical.

## Minimum levels

Levels define outcomes. Combine all applicable milestone and specialist obligations. Commands can span levels.

| Level | Checks | When |
|---|---|---|
| Focused | Affected tests, compilation and analysis | Individual changes, test first |
| Quick | Fast tests, formatting, lint and structure | Development checkpoints, or Standard for broader changes |
| Standard | Quick plus build, unit, integration, regression and documentation checks | Coherent local commits and ordinary code completion. Broaden at substantial phases. |
| Full | Standard plus coverage, typing, contracts, architecture, security and broader integration or end-to-end checks | Substantial feature completion. Require Full or equivalent verified CI for the candidate before review readiness. Draft PRs may open after applicable checkpoint and commit checks. |
| Extended | Relevant stress, fuzz, mutation, benchmarks or compatibility matrices | Add to Full for production releases. Critical security or integrity changes require relevant Full and Extended checks. |

For prose-only edits, check affected documentation and structure. For executable changes, structural checks alone cannot satisfy Quick. Include relevant fast tests or run Standard. Verify behavioural inputs and executable guidance as applicable. Benchmark targeted [optimisations](../engineering/performance.md). Inspect staged scope and secrets before commit. Maintain approved periodic scans. Verify applicable CI, compatibility, security, licences and performance before integration or release.

## Establish readiness

Map obligations to actual checks, prerequisites, reviewers and evidence in the local [verification strategy](../../templates/TESTING.md). Inspect and reuse suitable checks. Expand beyond affected work for substantial development. Recheck at milestones and releases, on discrepancies and after changes to checks, architecture, critical components, dependencies, platforms, tools or workflows. Prefer concise summaries with accessible diagnostics.

- Separate method (local, remote, specialised, AI, independent, human) and provenance from result (passed, failed, pending, blocked, unavailable, inconclusive). Evidence must justify non-applicability.
- Distinguish planned exclusions from unexpected skips. Investigate skips and resolve conflicting reports. Command success alone cannot establish readiness. Meet candidate obligations including required independent review. Human integration approval remains separate.
- Seek equivalent evidence for missing checks. Otherwise report incomplete or blocked verification. Show approved exceptions beside the original result with authority, scope, conditions and expiry. Never pass unperformed checks.

## Evidence reuse

Cite successful runs. Verify provenance and materially equivalent source revisions, tests, fixtures, commands, flags, tools, workflows, dependencies, configuration, build inputs and environment. Rerun affected checks on uncertainty, change or contrary evidence. Identify fresh, reused, local and CI results and disclose all gaps.

Record baselines before substantial edits. Keep new projects warning-free and introduce no warnings elsewhere. Investigate intermittent and environmental failures. Fix related issues and substantiate unrelated findings.

## Coverage policy

| Scope | Lines | Branches | Decision |
|---|---|---|---|
| Critical | 95% | 90% | Mandatory floor where applicable |
| Domain | 90–100% | 85–100% | Recommended |
| General | 80–90% | 75–85% | Recommended |
| Infrastructure | 70–85% | 65–80% | Recommended |
| Overall | ≥80% | ≥75% | Recommended |
| Changed code | ≥90% | ≥85% | Recommended |
| Presentation | Contextual | Contextual | Demonstrate behaviour and appearance |

Measure each critical component. Verify critical behaviours, invariants and failures, prioritising persistence, recovery, destructive paths, migrations, sensitive boundaries and compatibility. Use alternative evidence for hardware or unmeasurable behaviour. Obtain approval and track debt before leaving critical gaps. Automate reliable measurement, comparison and enforcement. Only verified empty eligible scope is inapplicable. Never score it as 100%. Investigate unexpected emptiness. Missing or unavailable measurements remain unverified.

## Coverage baselines

- Establish verified references on adoption where practical. Compare each metric separately by component and overall. Assess changed code against targets. Compare only equivalent scopes. Obtain approval before changing mandatory thresholds or weakening controls, including exclusions.
- Keep experiments separate and feature results provisional. Advance improved references autonomously at verified comparable integrations. Retain release measurements. Reject incomplete, failed, manipulated or unexplained inputs.
- Investigate individual and cumulative declines despite other gains. Check behaviour even at unchanged coverage. Verify authority and retained protection for obsolete code removal. Restore losses or seek permitted exceptions.
- Verify comparability after refactoring or tool changes. Start a distinct series if needed. Preserve history, explain declines and corrections and consult before adopting a consequential or uncertain lower reference.

## Controls

Enforce approved profile thresholds, visibility, cycles, SLOC and complexity checks where reliable. Never manipulate denominators, split files arbitrarily, hide tests, expose private details, inflate assertions or bypass hooks. Disclose narrow justified ordinary exceptions. Obtain approval for broad suppression and security exceptions. Verify [security mitigations](../engineering/security.md) and any exception’s continued validity. Record commands, environment, counts, comparisons and unverified scope in the plan.

## Related guidance

[Testing](testing.md) · [Self-review and completion](code-review.md) · [Security and privacy](../engineering/security.md) · [Approval gates](../../AGENTS.md)
