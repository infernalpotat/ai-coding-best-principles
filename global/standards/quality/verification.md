# Verification and coverage

Document one automated Standard entry point for substantial projects. Require reproducibility, production isolation, meaningful exit status and actionable errors. Automate reliable checks locally and in CI. Prefer non-interactive runs with human and machine-readable results.

## Minimum levels

Levels define outcomes. Combine all applicable milestone and specialist obligations. Commands can span levels.

| Level | Checks | When |
|---|---|---|
| Focused | Affected tests, compilation and analysis | Individual changes, test first |
| Quick | Fast tests, formatting, lint and structure | Development checkpoints, or Standard for broader changes |
| Standard | Quick plus build, unit, integration, regression and documentation checks | Coherent local commits and ordinary code completion. Broaden at substantial phases. |
| Full | Standard plus coverage, typing, contracts, architecture, security and broader integration or end-to-end checks | Substantial feature completion. Require Full or equivalent verified CI for the candidate before review readiness. Draft PRs may open after applicable checkpoint and commit checks. |
| Extended | Relevant stress, fuzz, mutation, benchmarks or compatibility matrices | Add to Full for production releases. Critical security or integrity changes require relevant Full and Extended checks. |

For prose-only edits, check affected documentation and structure. Verify behavioural inputs and executable guidance as applicable. Benchmark targeted [optimisations](../engineering/performance.md). Inspect staged scope and secrets before commit. Maintain approved periodic scans. Verify applicable CI, compatibility, security, licences and performance before integration or release.

## Establish readiness

Map each obligation to actual checks, prerequisites, responsible reviewer and evidence in the local [verification strategy](../../templates/TESTING.md). Inspect and reuse existing mechanisms. Map affected work first, expand for substantial development and update with tool, platform or workflow changes. Prefer concise summaries with accessible diagnostics.

- Separate local, remote, specialised, AI, independent and human methods from status and provenance. Record passed, failed, pending, blocked, unavailable or inconclusive. Justify non-applicability with evidence.
- Distinguish deliberate scope limits from unexpected skips. Investigate discrepancies, conflicting reports and unreliable automation. A successful command covers only demonstrated outcomes.
- Seek equivalent evidence for missing checks. Otherwise report incomplete or blocked verification. Show each permitted approved exception separately with original result, authority, scope, conditions and expiry. Never mark unperformed checks passed.
- Before readiness verify all required outcomes for the candidate, including required independent review. Require fresh human integration approval separately.

## Evidence reuse

Cite reused evidence by successful run and verified inputs. Require materially equivalent source, tests, fixtures, commands, flags, tools, CI workflows, dependencies, configuration, build inputs and environment. Reject unknown provenance. On relevant changes or contrary evidence invalidate and rerun affected checks. Distinguish reuse from reruns and local from CI results. Disclose skipped, incomplete and unavailable checks and seek alternatives.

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

- Establish verified references on adoption where practical. Compare each metric separately across components, existing and changed code, and overall. Recommended targets guide improvement. Mandatory floors bind independently. Obtain approval before changing any mandatory threshold or weakening exclusions or controls.
- Keep experimental results separate and feature gains provisional. At verified integration milestones autonomously advance comparable improved references. Retain release measurements. Never reset from failed, incomplete, manipulated or unexplained results.
- Investigate individual and cumulative declines, even with aggregate gains. Check newly exposed paths and verify behaviour even when percentages hold. Restore lost protection or seek permitted exceptions. For obsolete code removal verify authority and retained regressions. Document reasons for declines.
- After refactoring or tool changes verify comparability. Preserve history and explain corrections. Start a distinct series if necessary. Never lower a reference merely to pass.

## Controls

Enforce approved profile thresholds, visibility, cycles, SLOC and complexity checks where reliable. Never manipulate denominators, split files arbitrarily, hide tests, expose private details, inflate assertions or bypass hooks. Disclose narrow justified ordinary exceptions. Obtain approval for broad suppression and security exceptions. Verify [security mitigations](../engineering/security.md) and any exception’s continued validity. Record commands, environment, counts, comparisons and unverified scope in the plan.

## Related guidance

[Testing](testing.md) · [Self-review and completion](code-review.md) · [Security and privacy](../engineering/security.md) · [Approval gates](../../AGENTS.md)
