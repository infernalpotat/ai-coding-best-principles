# Verification strategy

Run from the repository root. Nonzero exit means investigate the reported failure. No command here activates global instructions.

| Mode | Command | Evidence |
|---|---|---|
| Quick | `python3 -B scripts/verify.py --quick` | Syntax, common credential markers, inventory, table columns, Markdown conventions, links to approval rules, context bytes, rule classes, approval phrases, trace IDs and decision anchors |
| Standard | `python3 -B scripts/verify.py` | Quick checks plus isolated unit and integration tests with warnings treated as errors |
| Full | `python3 -B scripts/verify.py --full` | Standard checks with coverage.py, branch measurement and independent gates for deployment modules |

For full mode use a separate interpreter with coverage.py (verified with 7.18.0). The optional tool is test-only and absent from the payload. Use an authorised disposable environment. If unavailable the full command fails. Standard checks still run independently. Outputs go to terminal and temporary coverage files. No live home is read as a test fixture.

Standard and Full require Git for the deployment exercises. The separate repository hygiene check reports a skip if Git is missing. That skip cannot establish readiness. In a disposable repository, confirm that release outputs under `/dist/` are ignored while nested source directories and archive fixtures stay visible.

## From commands to decisions

| Obligation | Method and responsibility | Evidence |
|---|---|---|
| Focused · changed rule or helper | Author runs selected unit tests or checks affected situations against the rule | Failing case, correction and result |
| Quick · checkpoint | Use the structural command alone for prose. For executable changes add relevant fast tests or run Standard. | Record both structural checks and applicable test outcomes. |
| Standard · commit | Author uses the single Standard entry above and reviews the staged diff, tests, documentation and sensitive content | Counts, warnings, skips, scope and review findings |
| Full · phase or readiness | Author runs Full and reviews applicable contracts, architecture, security and decision cases. Independent reviewer assesses substantial changes and PRs where supported and authorised. | Per-module results, reading deltas, findings, gaps and candidate revision |
| Extended · release or critical changes | Author adds applicable isolated recovery, interruption, contention and platform checks | Environment, procedure and observed outcomes in the plan or release record |

For example, after a change to the verification runner, pair the structural check with `python3 -B -W error -m unittest tests.unit.test_verification`. Use Standard for wider changes and before every commit.

The local runner names check groups, reports skipped test identities for review and rejects empty test discovery. Full enforces measured floors. It cannot judge decisions or grant readiness. Check test counts and skips even on exit zero. Investigate missing Git coverage when applicable. No remote result is assumed. Reconcile methods with the [verification standard](../global/standards/quality/verification.md) when tooling changes. Record fresh, reused or alternative evidence, unresolved obligations and any scoped approvals separately. Human integration approval remains independent.

## Risk and evidence

| Requirement | Evidence to inspect |
|---|---|
| Deployment integrity | At least 95% lines and 90% branches individually for bundle, preview, inspection, recovery, deploy, install, update and rollback. All eight contain both statements and branches. Reject empty, inconsistent or missing counts and investigate changed eligibility before revising expectations. Test real commands in disposable homes, including spaces, tamper, existing files, broken links, interrupted activation, reactivation and rejection of invalid versions. |
| Release records | Check distinct destinations for user notes and local verification. Compare the installed verification template byte for byte with the approved source in a disposable home. |
| Register fidelity | Independently count IDs, check owners and decision gates. Inspect each scenario's intended response against its owner and central instructions. |
| Credential hygiene | Offline marker check for common keys and assignments, plus manual staged review. Use an approved dedicated scanner where available. Markers are limited. |
| Review and deployment | Compare complete diff, assess context footprint, review consent and document limitations. Verify discovery after a separately authorised installation. |

## Deployment exercises

Run Standard with Git available. The deployment suite requires Git for synthetic checkout and revision tests. Use Full for the independent module gates. The R17 cases in the decision register have the following executable counterparts in `tests/integration/test_deploy.py`.

| R17 scenarios | Expected observations |
|---|---|
| 1–4 | Changing source bytes at the same version, destination, selected installation or mode invalidates the preview. Include staging drift, competing processes and a switch away and back. |
| 5–8 | Missing, shared or corrupt retained content cannot protect a switch. Explicit rollback can recover a damaged active selection or an unavailable linked source. |
| 9–11 | Changed or dirty revisions hold. Equivalent content is reported separately from isolation. A separate checkout leaves the active tree unchanged. |
| 12–13 | Preserve a competing entry and other settings. A failed replacement leaves the old pointer intact. |
| 14–15 | Inject a deterministic post-switch check failure. Verify one approved recovery, stop on interruption and reject replay from a new process. |
| 16 | Confirm matching files alongside an override or wrong entry. The host's real discovery and routing remain unconfirmed. |
| 17–19 | Change the fallback after activation, interrupt an isolated two-file transition and exercise first-install deactivation with an injected integrity failure. A real Linux installed path-length failure exercises the approved snapshot fallback. Reject broken staged routes before activation. Retain unrelated files and evidence. |

Check the actual link, selected bytes, retained versions, preserved user files and attempt evidence after each injected interruption. The lock is advisory. No claim is made about hostile writers or power failure.

## Behavioural review

The file `tests/scenarios/decisions.json` contains situations, expected decisions, requirement IDs and short evidence anchors. During review, reason from the situation and available instructions before comparing against the expected decision. Check authorisation, scope, preservation and escalation. Explain mismatches and correct authoritative guidance under approval. Future runtime evaluations should use isolated, authorised sessions with synthetic data and no external effects.

Automated checks verify presence and linkage. They cannot establish agent compliance, external link availability, working tree precedence or diagram rendering. Coverage measures executed paths, not the quality of decisions. Keep expected outcomes independent of implementation. No user data or network required.
