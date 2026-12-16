# Verification and coverage

Apply while implementing, before committing, at phase completion and before release. Substantial projects require one documented standard verification entry point and useful exit status. Automate reliable checks in development and CI.

## Stages

| Stage | Evidence |
|---|---|
| Before substantial edits | Record relevant working state, existing failures and warnings. |
| During work | Test first and run targeted diagnostics. |
| Increment | Check build, relevant tests, lint, formatting, staged scope, secrets and docs. |
| Phase or completion | Run broader integration and regression checks, applicable standard suite, static typing, contracts, architecture and affected documentation. |
| Integration or release | Confirm full applicable CI, compatibility, security, licences and performance. Separate remote from local results. |
| Maintenance | Use approved periodic scans, mutation testing and expensive combinations where appropriate. |

Apply zero warnings to new projects and no new warnings to existing ones. Investigate actual baselines. Resolve related failures. Support unrelated classifications with evidence. Diagnose flakes, environment failures and missing checks, seek alternative evidence and disclose remaining limits.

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

Require verification of every identified critical behaviour, invariant and meaningful failure scenario. Verify persistent data, recovery, destructive paths, migrations, sensitive boundaries and consequential compatibility first. Use relevant alternatives for hardware or unmeasurable behaviour. Obtain prior approval and track debt before leaving critical gaps. Measure individual critical components, not just totals. Keep legacy baselines from declining without justification. Deleting obsolete covered code may change percentages.

## Controls

Enforce approved profile thresholds, visibility, cycles, SLOC and complexity checks where reliable. Never manipulate denominators, split files arbitrarily, hide tests, expose private details, inflate assertions or bypass hooks. Disclose narrow justified ordinary exceptions. Weakening controls, broad suppression, security exceptions or changing mandatory thresholds needs approval. Record commands, environment, counts, comparisons and unverified scope in the plan.

## Related guidance

[Testing](testing.md) · [Self-review and completion](code-review.md) · [Security and privacy](../engineering/security.md) · [Approval gates](../../AGENTS.md)
